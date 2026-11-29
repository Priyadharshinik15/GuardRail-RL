
from pydantic import BaseModel


class DashboardOverview(BaseModel):

    total_agents: int
    active_agents: int
    total_trajectories: int
    total_tool_calls: int
    total_security_events: int
    attacks_detected: int
    blocked_actions: int
    pending_approvals: int
    system_status: str
