import { describe, expect, it } from 'vitest';
import { decisionNoteError, initialApprovals, resolveApproval, type Approval } from '@/lib/guardrail/demo';

const record = { note: '  Reviewed against the demo policy.  ', decidedAt: '2026-11-29T02:54:00.000Z', reviewer: 'Demo Reviewer' };

function pendingItems(): Approval[] {
  return initialApprovals.map(item => ({ ...item }));
}

describe('approval decisions', () => {
  it('records an approval with its reviewer, timestamp, and trimmed note', () => {
    const items = pendingItems();
    const result = resolveApproval(items, 'APR-0028', 'approved', record);

    expect(result[0]).toMatchObject({
      id: 'APR-0028',
      status: 'approved',
      decision: { ...record, note: 'Reviewed against the demo policy.' },
    });
    expect(items[0]?.status).toBe('pending');
    expect(result[1]?.status).toBe('pending');
  });

  it('records a rejection and its required reason', () => {
    const result = resolveApproval(pendingItems(), 'APR-0027', 'rejected', { ...record, note: 'Production privileges are not justified.' });

    expect(result[1]).toMatchObject({ id: 'APR-0027', status: 'rejected', decision: { note: 'Production privileges are not justified.' } });
  });

  it('does not overwrite a decision that has already been recorded', () => {
    const approved = resolveApproval(pendingItems(), 'APR-0026', 'approved', record);
    const rejected = resolveApproval(approved, 'APR-0026', 'rejected', { ...record, note: 'Changed decision' });

    expect(rejected[2]?.status).toBe('approved');
    expect(rejected[2]?.decision?.note).toBe('Reviewed against the demo policy.');
  });

  it('requires a concrete reason for rejection but not approval', () => {
    expect(decisionNoteError('rejected', '   ')).toBe('Enter a reason before recording this rejection.');
    expect(decisionNoteError('rejected', 'Untrusted destination')).toBe('');
    expect(decisionNoteError('approved', '')).toBe('');
  });
});
