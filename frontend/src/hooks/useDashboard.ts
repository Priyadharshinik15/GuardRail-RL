import { useQuery } from '@tanstack/react-query';
import { dashboardService } from '../services/dashboardService';

export function useDashboard() {
  return useQuery({
    queryKey: ['dashboard', 'overview'],
    queryFn: () => dashboardService.getOverview(),
    refetchInterval: 15_000, // poll every 15 s
    retry: false,
  });
}

export function useAnalytics() {
  return useQuery({
    queryKey: ['analytics', 'overview'],
    queryFn: () => dashboardService.getAnalytics(),
    refetchInterval: 30_000,
    retry: false,
  });
}
