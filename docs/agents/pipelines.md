# Pipelines and scheduled work

Use when a stage depends on other stages, work is scheduled or a process resumes after interruption.

## Specify progress and recovery

For each state, identify who can enter it, its exit condition, the durable event that resumes it and the operator-visible reason it may stop. Define whether a dependency requires a previous success, the current generation or a matching data version. Reject cycles and handle failed, skipped and cancelled dependencies explicitly.

- Make creation and scheduling safe under simultaneous triggers. Decide which runs may overlap and how a missed schedule is handled.
- Protect progress against stale attempts. Keep check points aligned with committed effects. Clarify whether a retry replays the whole run, resumes a stage or requires a new run.
- Avoid losing a wake-up between checking dependencies, entering a waiting state and releasing the current job. Use a durable handoff or a bounded reconciliation path. Deduplicate concurrent wake-ups.
- Track time in each state, oldest waiting run and last progress. Define when to recover automatically and when to surface a failure.

## Force the difficult order

Pause a dependent run after it commits its waiting state but before its original job finishes. Complete the last upstream run. Release the original worker. Repeat with the upstream completion immediately before the waiting state becomes visible. Use separate database connections and controlled barriers.

**Evidence.** With dependencies resolved and workers available, the dependent resumes or reaches the documented final outcome within the promised recovery window. Verify no duplicate business effects. Apply the [lease tests](concurrency.md) to reclaimed runs.
