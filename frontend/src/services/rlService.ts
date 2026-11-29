import api from './api';
import type {
  RLPredictionRequest,
  RLPredictionResponse,
  TrajectoryRLPredictionRequest,
  TrajectoryRLPredictionResponse,
} from '../types/rl';

export const rlService = {
  predict: (data: RLPredictionRequest) =>
    api.post<RLPredictionResponse>('/rl/predict', data),
  trajectoryPredict: (data: TrajectoryRLPredictionRequest) =>
    api.post<TrajectoryRLPredictionResponse>('/rl/trajectory-predict', data),
};
