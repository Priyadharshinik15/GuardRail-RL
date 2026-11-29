export interface DashboardOverview {
  total_agents: number;
  active_agents: number;
  total_trajectories: number;
  total_tool_calls: number;
  total_security_events: number;
  attacks_detected: number;
  blocked_actions: number;
  pending_approvals: number;
  system_status: string;
}

export interface DecisionCount {
  decision: string;
  count: number;
}

export interface ToolUsage {
  tool_name: string;
  count: number;
}

export interface AnalyticsOverview {
  total_agents: number;
  active_agents: number;
  total_trajectories: number;
  running_trajectories: number;
  total_tool_calls: number;
  total_security_events: number;
  attacks_detected: number;
  decision_distribution: DecisionCount[];
  top_tools: ToolUsage[];
  pending_approvals: number;
  approved_count: number;
  rejected_count: number;
  escalation_rate: number;
  block_rate: number;
}
