import { useMutation } from '@tanstack/react-query';
import { securityService } from '../services/securityService';
import type { SecurityEvaluationRequest, ToolExecutionRequest } from '../types/security';

export function useSecurityEvaluate() {
  return useMutation({
    mutationFn: (data: SecurityEvaluationRequest) => securityService.evaluate(data),
  });
}

export function useToolExecute() {
  return useMutation({
    mutationFn: (data: ToolExecutionRequest) => securityService.executeTool(data),
  });
}
