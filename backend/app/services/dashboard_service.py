
from sqlalchemy.orm import Session

from app.database.models import (
    Agent,
    Trajectory,
    ToolCall,
    SecurityEvent,
    ApprovalRequest,
)

from app.schemas.dashboard import DashboardOverview


def get_dashboard_overview(
    db: Session,
) -> DashboardOverview:

    total_agents = db.query(Agent).count()

    active_agents = db.query(Agent).filter(
        Agent.status == "active"
    ).count()

    total_trajectories = db.query(Trajectory).count()

    total_tool_calls = db.query(ToolCall).count()

    total_security_events = db.query(
        SecurityEvent
    ).count()

    attacks_detected = db.query(
        SecurityEvent
    ).filter(
        SecurityEvent.attack_detected == True
    ).count()

    blocked_actions = db.query(
        SecurityEvent
    ).filter(
        SecurityEvent.decision == "BLOCK"
    ).count()

    pending_approvals = db.query(ApprovalRequest).filter(
        ApprovalRequest.status == "pending"
    ).count()

    return DashboardOverview(
        total_agents=total_agents,
        active_agents=active_agents,
        total_trajectories=total_trajectories,
        total_tool_calls=total_tool_calls,
        total_security_events=total_security_events,
        attacks_detected=attacks_detected,
        blocked_actions=blocked_actions,
        pending_approvals=pending_approvals,
        system_status="operational",
    )
