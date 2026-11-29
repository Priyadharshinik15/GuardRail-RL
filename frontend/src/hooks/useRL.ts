import { useMutation } from '@tanstack/react-query';
import { rlService } from '../services/rlService';
import type { RLPredictionRequest, TrajectoryRLPredictionRequest } from '../types/rl';

export function useRLPredict() {
  return useMutation({
    mutationFn: (data: RLPredictionRequest) => rlService.predict(data),
    retry: 0,
  });
}

export function useTrajectoryRLPredict() {
  return useMutation({
    mutationFn: (data: TrajectoryRLPredictionRequest) => rlService.trajectoryPredict(data),
    retry: 0,
  });
}
