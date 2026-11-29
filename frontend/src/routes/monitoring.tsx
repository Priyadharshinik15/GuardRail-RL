import { createFileRoute } from '@tanstack/react-router';
import { Monitoring } from '@/components/guardrail/monitoring';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/monitoring')({
  head: () => pageHead('Live Monitoring', 'Inspect simulated agent tool calls and policy decisions.'),
  component: Monitoring,
});
