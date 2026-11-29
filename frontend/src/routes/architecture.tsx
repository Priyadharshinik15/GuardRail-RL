import { createFileRoute } from '@tanstack/react-router';
import { ArchitecturePage } from '@/components/guardrail/public';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/architecture')({
  head: () => pageHead('Architecture', 'Explore the GuardRail-RL trajectory-aware safety architecture.'),
  component: ArchitecturePage,
});
