import { createFileRoute } from '@tanstack/react-router';
import { Overview } from '@/components/guardrail/overview';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/overview')({
  head: () => pageHead('Security Command Center', 'Simulated security metrics, incidents, and agent activity.'),
  component: Overview,
});
