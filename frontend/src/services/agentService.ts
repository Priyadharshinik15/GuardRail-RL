import api from './api';
import type { Agent, AgentCreate, AgentUpdate, AgentStatusUpdate } from '../types/agent';

export const agentService = {
  list: () => api.get<Agent[]>('/agents/'),
  get: (id: number) => api.get<Agent>(`/agents/${id}`),
  create: (data: AgentCreate) => api.post<Agent>('/agents/', data),
  update: (id: number, data: AgentUpdate) => api.patch<Agent>(`/agents/${id}`, data),
  updateStatus: (id: number, data: AgentStatusUpdate) =>
    api.patch<Agent>(`/agents/${id}/status`, data),
  delete: (id: number) => api.delete<void>(`/agents/${id}`),
};
