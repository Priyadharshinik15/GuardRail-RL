export interface RLPredictionRequest {
  injection_score: number;
  is_tainted: boolean;
  sensitivity: number;
  tool_impact: number;
  external_destination: boolean;
  historical_risk: number;
  previous_intervention: number;
  human_budget: number;
}

export interface RLPredictionResponse {
  action_id: number;
  action: string;
  model_type: string;
  message: string;
}

export interface TrajectoryRLPredictionRequest {
  injection_score: number;
  is_tainted: boolean;
  sensitivity: number;
  tool_impact: number;
  external_destination: boolean;
  historical_mean_risk: number;
  historical_max_risk: number;
  tainted_call_fraction: number;
  unsafe_allow_fraction: number;
  previous_action: number;
  human_budget: number;
  trajectory_step_fraction: number;
}

export interface TrajectoryRLPredictionResponse {
  action_id: number;
  action: string;
  model_type: string;
  features_used: number;
  message: string;
}
