# Concurrency, retries and recovery

Use for any work that can overlap, be retried or survive a restart.

## Identify the guarantees

Write down the stable operation identity, the identity of this execution attempt, the owner of the state transition, the transaction boundary and the durable evidence of completion. Distinguish duplicate delivery of one intent from a legitimate second intent.

- Commit related local state and job creation together where possible. If publishing to an independent broker, consider a transactional outbox with replay-safe consumption.
- Keep transactions short. Avoid holding a database lock through an unbounded network call. Use version checks or conditional writes to prevent stale updates.
- Treat a lease as temporary. Renew long jobs or bound each claim to the work that can start in time. Include time spent waiting behind earlier items in a batch.
- Check attempt identity on completion, failure and protected progress updates. Stop work on loss of ownership where practical. Cancellation alone cannot undo a remote write.
- Send a stable idempotency key for each intended external effect when the destination supports it. Otherwise persist intent, reread the destination and reconcile ambiguous results before retrying. Surface unresolved conflicts for review.
- Classify transient and permanent failures. Bound retries, use backoff with jitter where appropriate and retain failed work with a documented recovery path.

## Test a stale worker

1. A claims a job. Pause it just before a protected write.
2. Advance the controlled clock. B reclaims the same job and records progress.
3. Resume A. Attempt a late completion and, in a separate run, a late failure.
4. Verify that B retains ownership, newer progress survives and the observable effect occurs once.

Run this with independent connections to the real store. Use explicit barriers instead of sleeps. Repeat after interruption between remote success and local acknowledgement. Verify that a later human edit survives recovery.

**Evidence.** Identify the durable state after each interruption, the action that resumes work and the signal an operator receives if recovery fails.
