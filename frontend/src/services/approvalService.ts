import api from './api';
import type { ApprovalRequest, ApprovalCreate, ApprovalDecision } from '../types/approval';

export const approvalService = {
  list: (status?: string) => {
    const qs = status ? `?status=${status}` : '';
    return api.get<ApprovalRequest[]>(`/approvals/${qs}`);
  },
  get: (id: number) => api.get<ApprovalRequest>(`/approvals/${id}`),
  create: (data: ApprovalCreate) => api.post<ApprovalRequest>('/approvals/', data),
  decide: (id: number, data: ApprovalDecision) =>
    api.patch<ApprovalRequest>(`/approvals/${id}/decide`, data),
};
