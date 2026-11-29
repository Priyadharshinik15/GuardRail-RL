export type ApprovalStatus = 'pending' | 'approved' | 'rejected';

export interface ApprovalRequest {
  id: number;
  trajectory_id: number | null;
  agent_name: string;
  operation: string;
  tool_name: string;
  resource: string | null;
  sensitivity: string;
  risk_level: string;
  reason: string | null;
  context: string | null;
  policy: string | null;
  status: ApprovalStatus;
  reviewer_note: string | null;
  reviewer: string | null;
  decided_at: string | null;
  created_at: string | null;
}

export interface ApprovalCreate {
  trajectory_id?: number;
  agent_name: string;
  operation: string;
  tool_name: string;
  resource?: string;
  sensitivity?: string;
  risk_level?: string;
  reason?: string;
  context?: string;
  policy?: string;
}

export interface ApprovalDecision {
  status: 'approved' | 'rejected';
  reviewer: string;
  reviewer_note?: string;
}
