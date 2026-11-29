import { createFileRoute } from '@tanstack/react-router';
import { Trajectories } from '@/components/guardrail/graph';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/trajectories')({
  head: () => pageHead('Trajectory Explorer', 'Explore simulated action lineage, trust boundaries, and blocked attacks.'),
  component: Trajectories,
});
