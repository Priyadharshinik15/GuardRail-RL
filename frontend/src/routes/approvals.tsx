import { createFileRoute } from '@tanstack/react-router';
import { Approvals } from '@/components/guardrail/approvals';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/approvals')({
  head: () => pageHead('Human Approval Center', 'Review and resolve simulated escalated agent requests.'),
  component: Approvals,
});
