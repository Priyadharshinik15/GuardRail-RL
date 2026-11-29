export type SecurityDecision = 'ALLOW' | 'REDACT' | 'SANDBOX' | 'BLOCK' | 'ESCALATE';
export type SourceType =
  | 'trusted'
  | 'untrusted'
  | 'unknown'
  | 'web'
  | 'webpage'
  | 'external_api'
  | 'email'
  | 'attachment'
  | 'external_document';
export type SensitivityLevel = 'public' | 'internal' | 'confidential' | 'restricted';

export interface SecurityEvaluationRequest {
  trajectory_id?: number;
  tool_name: string;
  content?: string;
  source_type?: SourceType;
  inherited_taint?: boolean;
  sensitivity?: SensitivityLevel;
  destination?: string;
}

export interface SecurityEvaluationResponse {
  injection_detected: boolean;
  injection_score: number;
  injection_categories: string[];
  contains_sensitive_data: boolean;
  sensitivity_categories: string[];
  is_tainted: boolean;
  risk_score: number;
  risk_level: string;
  risk_reasons: string[];
  decision: SecurityDecision;
  decision_reason: string;
}

export interface ToolExecutionRequest {
  trajectory_id: number;
  tool_name: string;
  arguments?: Record<string, unknown>;
  source_type?: SourceType;
  inherited_taint?: boolean;
  sensitivity?: SensitivityLevel;
  destination?: string;
}

export interface ToolExecutionResponse {
  trajectory_id: number;
  tool_name: string;
  executed: boolean;
  decision: SecurityDecision;
  result: unknown;
  message: string;
  risk_score: number;
}
