import { createFileRoute } from "@tanstack/react-router";
import { Landing } from '@/components/guardrail/public';
import { pageHead } from '@/lib/guardrail/page-head';
export const Route = createFileRoute("/")({
  head: () => pageHead('Trajectory-aware AI Security', 'GuardRail-RL demonstrates trajectory-aware protection for autonomous AI agents and safe tool use.'),
  component: Landing,
});
