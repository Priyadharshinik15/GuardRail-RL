
from sqlalchemy.orm import Session

from app.database.models import (
    Agent,
    Trajectory,
    SecurityEvent
)

from app.schemas.dashboard import DashboardOverview


def get_dashboard_overview(
    db: Session
) -> DashboardOverview:

    total_agents = db.query(Agent).count()

    total_trajectories = db.query(
        Trajectory
    ).count()

    total_tool_calls = db.query(
        Trajectory.total_tool_calls
    ).all()

    tool_call_count = sum(
        row[0] or 0 for row in total_tool_calls
    )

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

    return DashboardOverview(
        total_agents=total_agents,
        total_trajectories=total_trajectories,
        total_tool_calls=tool_call_count,
        total_security_events=total_security_events,
        attacks_detected=attacks_detected,
        blocked_actions=blocked_actions,
        system_status="operational"
    )
