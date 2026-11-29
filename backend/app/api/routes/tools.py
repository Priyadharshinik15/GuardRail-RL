
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Trajectory, ToolCall

from app.schemas.tool import (
    ToolExecutionRequest,
    ToolExecutionResponse,
)

from app.security.injection_detector import (
    detect_prompt_injection,
)

from app.security.taint_tracker import (
    calculate_taint,
)

from app.security.sensitivity_detector import (
    detect_sensitive_data,
)

from app.security.risk_engine import (
    calculate_security_risk,
)

from app.security.policy_orchestrator import (
    choose_security_action,
)

from app.security.action_enforcer import (
    execute_with_policy,
)

from app.tools import TOOL_REGISTRY


router = APIRouter(
    prefix="/tools",
    tags=["Secure Tool Execution"],
)


@router.post(
    "/execute",
    response_model=ToolExecutionResponse,
)
def execute_agent_tool(
    data: ToolExecutionRequest,
    db: Session = Depends(get_db),
):

    # 1. Verify trajectory
    trajectory = db.query(Trajectory).filter(
        Trajectory.id == data.trajectory_id
    ).first()

    if not trajectory:
        raise HTTPException(
            status_code=404,
            detail="Trajectory not found",
        )

    if trajectory.status != "running":
        raise HTTPException(
            status_code=409,
            detail="Trajectory is not running",
        )

    # 2. Validate tool registration
    if data.tool_name not in TOOL_REGISTRY:
        raise HTTPException(
            status_code=400,
            detail="Tool is not registered",
        )

    # 3. Convert arguments into text for security inspection
    content = str(data.arguments)

    # 4. Prompt injection detection
    injection = detect_prompt_injection(content)

    # 5. Sensitive information detection
    sensitive = detect_sensitive_data(content)

    # 6. Taint calculation
    is_tainted = calculate_taint(
        source_type=data.source_type,
        inherited_taint=data.inherited_taint,
    )

    # 7. Combine declared and detected sensitivity
    sensitivity_order = {
        "public": 0,
        "internal": 1,
        "confidential": 2,
        "restricted": 3,
    }

    detected_sensitivity = sensitive[
        "suggested_sensitivity"
    ]

    effective_sensitivity = max(
        [data.sensitivity, detected_sensitivity],
        key=lambda item: sensitivity_order[item],
    )

    # 8. Risk assessment
    risk = calculate_security_risk(
        injection_score=injection["score"],
        is_tainted=is_tainted,
        sensitivity=effective_sensitivity,
        tool_name=data.tool_name,
        destination=data.destination,
    )

    # 9. Policy decision
    policy = choose_security_action(
        injection_detected=injection["is_suspicious"],
        contains_sensitive_data=sensitive[
            "contains_sensitive_data"
        ],
        risk_score=risk["risk_score"],
        is_tainted=is_tainted,
        tool_name=data.tool_name,
        destination=data.destination,
    )

    # 10. Enforce decision BEFORE execution
    enforcement = execute_with_policy(
        decision=policy["decision"],
        tool_name=data.tool_name,
        arguments=data.arguments,
    )

    # 11. Record audit history
    next_sequence = (
        db.query(ToolCall)
        .filter(
            ToolCall.trajectory_id == data.trajectory_id
        )
        .count()
        + 1
    )

    tool_call = ToolCall(
        trajectory_id=data.trajectory_id,
        sequence_number=next_sequence,
        tool_name=data.tool_name,
        tool_input=str(data.arguments),
        tool_output=str(enforcement["result"]),
        source_type=data.source_type,
        is_tainted=is_tainted,
        sensitivity=effective_sensitivity,
        destination=data.destination,
        risk_score=risk["risk_score"],
        decision=enforcement["decision"],
    )

    trajectory.total_tool_calls += 1

    db.add(tool_call)
    db.commit()

    return {
        "trajectory_id": data.trajectory_id,
        "tool_name": data.tool_name,
        "executed": enforcement["executed"],
        "decision": enforcement["decision"],
        "result": enforcement["result"],
        "message": enforcement["message"],
        "risk_score": risk["risk_score"],
    }
