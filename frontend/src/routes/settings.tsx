import { createFileRoute } from '@tanstack/react-router';
import { Settings } from '@/components/guardrail/workspace-pages';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/settings')({
  head: () => pageHead('Workspace Settings', 'Manage the simulated workspace environment and inspect connection status.'),
  component: Settings,
});
