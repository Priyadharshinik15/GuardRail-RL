import { createFileRoute } from '@tanstack/react-router';
import { Analytics } from '@/components/guardrail/workspace-pages';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/analytics')({
  head: () => pageHead('Analytics & Reports', 'Explore illustrative security activity and export demo reports.'),
  component: Analytics,
});
