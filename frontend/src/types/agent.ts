export interface Agent {
  id: number;
  name: string;
  description: string | null;
  status: 'active' | 'inactive' | 'suspended';
  created_at: string | null;
}

export interface AgentCreate {
  name: string;
  description?: string;
}

export interface AgentUpdate {
  name?: string;
  description?: string;
}

export interface AgentStatusUpdate {
  status: 'active' | 'inactive' | 'suspended';
}
