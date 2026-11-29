import api from './api';
import type {
  SecurityEvaluationRequest,
  SecurityEvaluationResponse,
  ToolExecutionRequest,
  ToolExecutionResponse,
} from '../types/security';

export const securityService = {
  evaluate: (data: SecurityEvaluationRequest) =>
    api.post<SecurityEvaluationResponse>('/guard/evaluate', data),
  executeTool: (data: ToolExecutionRequest) =>
    api.post<ToolExecutionResponse>('/tools/execute', data),
};
