import api from './api';
import type { DashboardOverview, AnalyticsOverview } from '../types/dashboard';

export const dashboardService = {
  getOverview: () => api.get<DashboardOverview>('/dashboard/overview'),
  getAnalytics: () => api.get<AnalyticsOverview>('/analytics/overview'),
};
