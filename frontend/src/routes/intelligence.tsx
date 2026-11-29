import { createFileRoute } from '@tanstack/react-router';
import { Intelligence } from '@/components/guardrail/intelligence';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/intelligence')({
  head: () => pageHead('RL Intelligence Center', 'Inspect simulated constrained reinforcement learning and safety costs.'),
  component: Intelligence,
});
