import api from './api';
import type {
  Trajectory,
  TrajectoryDetail,
  TrajectoryCreate,
  TrajectoryComplete,
  ToolCall,
} from '../types/trajectory';

export const trajectoryService = {
  list: (params?: { agent_id?: number; skip?: number; limit?: number }) => {
    const qs = new URLSearchParams();
    if (params?.agent_id !== undefined) qs.set('agent_id', String(params.agent_id));
    if (params?.skip !== undefined) qs.set('skip', String(params.skip));
    if (params?.limit !== undefined) qs.set('limit', String(params.limit));
    const q = qs.toString();
    return api.get<Trajectory[]>(`/trajectories/${q ? '?' + q : ''}`);
  },
  get: (id: number) => api.get<TrajectoryDetail>(`/trajectories/${id}`),
  create: (data: TrajectoryCreate) => api.post<Trajectory>('/trajectories/', data),
  complete: (id: number, data: TrajectoryComplete) =>
    api.patch<Trajectory>(`/trajectories/${id}/complete`, data),
  getToolCalls: (id: number) => api.get<ToolCall[]>(`/trajectories/${id}/tool-calls`),
};
