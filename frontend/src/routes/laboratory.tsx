import { createFileRoute } from '@tanstack/react-router';
import { Laboratory } from '@/components/guardrail/laboratory';
import { pageHead } from '@/lib/guardrail/page-head';

export const Route = createFileRoute('/laboratory')({
  head: () => pageHead('Threat Laboratory', 'Run safe mocked threat scenarios without external tool execution.'),
  component: Laboratory,
});
