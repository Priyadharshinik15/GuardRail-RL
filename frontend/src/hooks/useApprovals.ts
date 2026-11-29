import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { approvalService } from '../services/approvalService';
import type { ApprovalCreate, ApprovalDecision } from '../types/approval';

export function useApprovals(status?: string) {
  return useQuery({
    queryKey: ['approvals', status],
    queryFn: () => approvalService.list(status),
    refetchInterval: 15_000,
    retry: false,
  });
}

export function useAllApprovals() {
  return useQuery({
    queryKey: ['approvals'],
    queryFn: () => approvalService.list(),
    refetchInterval: 15_000,
    retry: false,
  });
}

export function useCreateApproval() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: ApprovalCreate) => approvalService.create(data),
    onSuccess: () => { void qc.invalidateQueries({ queryKey: ['approvals'] }); },
  });
}

export function useDecideApproval() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: ApprovalDecision }) =>
      approvalService.decide(id, data),
    onSuccess: () => {
      void qc.invalidateQueries({ queryKey: ['approvals'] });
      void qc.invalidateQueries({ queryKey: ['dashboard', 'overview'] });
    },
  });
}
