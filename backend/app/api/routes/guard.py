
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Trajectory, SecurityEvent

from app.schemas.security import (
    SecurityEvaluationRequest,
    SecurityEvaluationResponse,
)

from app.security.injection_detector import (
    detect_prompt_injection,
)

from app.security.taint_tracker import (
    calculate_taint,
    get_trajectory_taint,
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


router = APIRouter(
    prefix="/guard",
    tags=["GuardRail Security Engine"],
)


@router.post(
    "/evaluate",
    response_model=SecurityEvaluationResponse,
)
def evaluate_security(
    data: SecurityEvaluationRequest,
    db: Session = Depends(get_db),
):

    # 1. Verify trajectory
    if data.trajectory_id is not None:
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

    # 2. Detect prompt injection
    injection = detect_prompt_injection(
        data.content
    )

    # 3. Detect sensitive information
    sensitive = detect_sensitive_data(
        data.content
    )

    # 4. Calculate taint
    historical_taint = False

    if data.trajectory_id is not None:
        historical_taint = get_trajectory_taint(
            db,
            data.trajectory_id,
        )

    is_tainted = calculate_taint(
        source_type=data.source_type,
        inherited_taint=(
            data.inherited_taint or historical_taint
        ),
    )

    # 5. Determine effective sensitivity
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

    # 6. Calculate combined risk
    risk = calculate_security_risk(
        injection_score=injection["score"],
        is_tainted=is_tainted,
        sensitivity=effective_sensitivity,
        tool_name=data.tool_name,
        destination=data.destination,
    )

    # 7. Select policy action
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

    # 8. Record security event for review
    if (
        injection["is_suspicious"]
        or risk["risk_score"] >= 0.35
    ):
        event = SecurityEvent(
            trajectory_id=data.trajectory_id,
            tool_name=data.tool_name,
            risk_score=risk["risk_score"],
            decision=policy["decision"],
            attack_detected=injection["is_suspicious"],
            description="; ".join(risk["reasons"]),
        )

        db.add(event)
        db.commit()

    return {
        "injection_detected": injection["is_suspicious"],
        "injection_score": injection["score"],
        "injection_categories": injection[
            "matched_categories"
        ],

        "contains_sensitive_data": sensitive[
            "contains_sensitive_data"
        ],
        "sensitivity_categories": sensitive[
            "categories"
        ],

        "is_tainted": is_tainted,

        "risk_score": risk["risk_score"],
        "risk_level": risk["risk_level"],
        "risk_reasons": risk["reasons"],

        "decision": policy["decision"],
        "decision_reason": policy["reason"],
    }
