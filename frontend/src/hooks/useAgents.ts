import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { agentService } from '../services/agentService';
import type { AgentCreate, AgentUpdate, AgentStatusUpdate } from '../types/agent';

export function useAgents() {
  return useQuery({
    queryKey: ['agents'],
    queryFn: () => agentService.list(),
    refetchInterval: 20_000,
    retry: false,
  });
}

export function useAgent(id: number) {
  return useQuery({
    queryKey: ['agents', id],
    queryFn: () => agentService.get(id),
    enabled: id > 0,
  });
}

export function useCreateAgent() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: AgentCreate) => agentService.create(data),
    onSuccess: () => { void qc.invalidateQueries({ queryKey: ['agents'] }); },
  });
}

export function useUpdateAgent() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: AgentUpdate }) =>
      agentService.update(id, data),
    onSuccess: () => { void qc.invalidateQueries({ queryKey: ['agents'] }); },
  });
}

export function useUpdateAgentStatus() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: AgentStatusUpdate }) =>
      agentService.updateStatus(id, data),
    onSuccess: () => { void qc.invalidateQueries({ queryKey: ['agents'] }); },
  });
}

export function useDeleteAgent() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => agentService.delete(id),
    onSuccess: () => { void qc.invalidateQueries({ queryKey: ['agents'] }); },
  });
}
