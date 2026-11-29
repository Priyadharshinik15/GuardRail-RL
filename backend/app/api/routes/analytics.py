
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.database import get_db
from app.database.models import (
    Agent,
    Trajectory,
    ToolCall,
    SecurityEvent,
    ApprovalRequest,
)


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


class DecisionCount(BaseModel):
    decision: str
    count: int


class ToolUsage(BaseModel):
    tool_name: str
    count: int


class AnalyticsOverview(BaseModel):
    total_agents: int
    active_agents: int
    total_trajectories: int
    running_trajectories: int
    total_tool_calls: int
    total_security_events: int
    attacks_detected: int
    decision_distribution: list[DecisionCount]
    top_tools: list[ToolUsage]
    pending_approvals: int
    approved_count: int
    rejected_count: int
    escalation_rate: float
    block_rate: float


@router.get("/overview", response_model=AnalyticsOverview)
def analytics_overview(db: Session = Depends(get_db)):
    total_agents = db.query(Agent).count()
    active_agents = db.query(Agent).filter(Agent.status == "active").count()
    total_trajectories = db.query(Trajectory).count()
    running_trajectories = db.query(Trajectory).filter(
        Trajectory.status == "running"
    ).count()

    total_tool_calls = db.query(ToolCall).count()

    total_security_events = db.query(SecurityEvent).count()
    attacks_detected = db.query(SecurityEvent).filter(
        SecurityEvent.attack_detected == True
    ).count()

    # Decision distribution from ToolCall table
    decision_rows = (
        db.query(ToolCall.decision, func.count(ToolCall.id).label("count"))
        .group_by(ToolCall.decision)
        .all()
    )
    decision_distribution = [
        DecisionCount(decision=row.decision, count=row.count)
        for row in decision_rows
    ]

    # Also include security event decisions if no tool calls yet
    if not decision_distribution:
        decision_rows = (
            db.query(
                SecurityEvent.decision,
                func.count(SecurityEvent.id).label("count"),
            )
            .group_by(SecurityEvent.decision)
            .all()
        )
        decision_distribution = [
            DecisionCount(decision=row.decision, count=row.count)
            for row in decision_rows
        ]

    # Top tools
    tool_rows = (
        db.query(ToolCall.tool_name, func.count(ToolCall.id).label("count"))
        .group_by(ToolCall.tool_name)
        .order_by(func.count(ToolCall.id).desc())
        .limit(10)
        .all()
    )
    top_tools = [
        ToolUsage(tool_name=row.tool_name, count=row.count)
        for row in tool_rows
    ]

    # Approvals
    pending_approvals = db.query(ApprovalRequest).filter(
        ApprovalRequest.status == "pending"
    ).count()
    approved_count = db.query(ApprovalRequest).filter(
        ApprovalRequest.status == "approved"
    ).count()
    rejected_count = db.query(ApprovalRequest).filter(
        ApprovalRequest.status == "rejected"
    ).count()

    # Rates
    escalate_count = sum(
        d.count for d in decision_distribution if d.decision == "ESCALATE"
    )
    block_count = sum(
        d.count for d in decision_distribution if d.decision == "BLOCK"
    )
    total_decisions = sum(d.count for d in decision_distribution) or 1

    escalation_rate = round(escalate_count / total_decisions, 4)
    block_rate = round(block_count / total_decisions, 4)

    return AnalyticsOverview(
        total_agents=total_agents,
        active_agents=active_agents,
        total_trajectories=total_trajectories,
        running_trajectories=running_trajectories,
        total_tool_calls=total_tool_calls,
        total_security_events=total_security_events,
        attacks_detected=attacks_detected,
        decision_distribution=decision_distribution,
        top_tools=top_tools,
        pending_approvals=pending_approvals,
        approved_count=approved_count,
        rejected_count=rejected_count,
        escalation_rate=escalation_rate,
        block_rate=block_rate,
    )
