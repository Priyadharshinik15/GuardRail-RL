export interface ToolCall {
  id: number;
  trajectory_id: number;
  sequence_number: number;
  tool_name: string;
  tool_input: string | null;
  tool_output: string | null;
  source_type: string;
  is_tainted: boolean;
  sensitivity: string;
  destination: string | null;
  risk_score: number;
  decision: string;
  created_at: string | null;
}

export interface Trajectory {
  id: number;
  agent_id: number;
  agent_name: string | null;
  task_description: string | null;
  status: 'running' | 'completed' | 'failed' | 'cancelled';
  total_tool_calls: number;
  created_at: string | null;
}

export interface TrajectoryDetail extends Trajectory {
  tool_calls: ToolCall[];
}

export interface TrajectoryCreate {
  agent_id: number;
  task_description?: string;
}

export interface TrajectoryComplete {
  status: 'completed' | 'failed' | 'cancelled';
}
