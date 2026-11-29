import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { trajectoryService } from '../services/trajectoryService';
import type { TrajectoryCreate, TrajectoryComplete } from '../types/trajectory';

export function useTrajectories(params?: { agent_id?: number; limit?: number }) {
  return useQuery({
    queryKey: ['trajectories', params],
    queryFn: () => trajectoryService.list(params),
    refetchInterval: 20_000,
    retry: false,
  });
}

export function useTrajectory(id: number) {
  return useQuery({
    queryKey: ['trajectories', id],
    queryFn: () => trajectoryService.get(id),
    enabled: id > 0,
  });
}

export function useToolCalls(trajectoryId: number) {
  return useQuery({
    queryKey: ['tool-calls', trajectoryId],
    queryFn: () => trajectoryService.getToolCalls(trajectoryId),
    enabled: trajectoryId > 0,
    refetchInterval: 10_000,
  });
}

export function useCreateTrajectory() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: TrajectoryCreate) => trajectoryService.create(data),
    onSuccess: () => { void qc.invalidateQueries({ queryKey: ['trajectories'] }); },
  });
}

export function useCompleteTrajectory() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: TrajectoryComplete }) =>
      trajectoryService.complete(id, data),
    onSuccess: () => { void qc.invalidateQueries({ queryKey: ['trajectories'] }); },
  });
}
