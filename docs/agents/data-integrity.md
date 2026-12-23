# Data integrity and migration

Use for persistence changes, imports, reconciliation, external writes and generated contracts.

## Define the unit of consistency

Name the record identity, source of truth, validated fields, uniqueness rules and the state readers may see. Enforce critical invariants at the storage boundary where available. Keep original inputs traceable under the project's retention rules. Record the actor, operation, rule, relevant version, outcome and permitted evidence without leaking sensitive payloads.

## Handle batches and partial failure

- State whether a batch is atomic or allows partial success. Define how invalid rows are reported and how retries avoid duplicates.
- Persist progress with committed work. A timestamp cursor needs a deterministic tie breaker and a policy for late changes, deletions and backdated updates.
- If readers require a coherent view, stage changes and publish a validated version atomically. Compare totals, references and duplicates before switching.
- After an uncertain external write, reread authoritative state. Distinguish the original value, the proposed value and a third-party change. Preserve the third-party change and follow the conflict policy.

## Evolve schemas deliberately

Prefer additive expansion, compatible readers and writers, resumable backfill, verification and later cleanup. Keep applied migrations immutable. Check the merged migration order, regenerate affected types and review their diff. Exercise an existing data fixture as well as a fresh installation.

Document compatibility with the previous application, including jobs still in flight. If a change requires downtime or restoring a backup, identify the approved procedure and verify it on disposable data before rollout.

**Evidence.** Demonstrate success, rollback, replay and the result of reading during a partial import. See [concurrency](concurrency.md) for cross-system effects.
