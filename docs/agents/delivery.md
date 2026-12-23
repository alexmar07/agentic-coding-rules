# Delivery, CI and operations

Use for integration, releases, deployment configuration or changes that affect recovery.

## Turn promises into checks

Use the project's supported commands locally and in CI. Start with formatting, lint, types and boundary checks. Run unit and isolated integration tests alongside them when independent. Check generated contracts and migration order, build the release artifact, then run critical end-to-end flows against that build. Repeat relevant checks on the integrated revision.

A fast check should catch a common mistake. Reserve costly load, recovery and real-provider runs for relevant changes or scheduled exercises. Track skipped and flaky tests with an owner and exit condition. Do not silently drop a failing gate.

## Plan the release

- Identify the revision, environment, compatible clients, in-flight jobs and data migrations. Use a staged rollout or a documented maintenance window where needed.
- Protect real data. Rehearse restore on an isolated copy for incompatible changes. Identify what a code rollback can undo and which data changes need a forward fix or backup.
- Define success signals and rollback criteria before release. Distinguish service liveness from ability to serve traffic. Check error rate, latency, throughput, backlog age, failed jobs and time since last progress as relevant.
- Correlate requests, jobs and effects through IDs. Record actionable errors without sensitive payloads. Give each actionable alert a diagnosis and recovery procedure.

**Evidence.** Report the exact revision and checks observed. Distinguish a prepared deployment from an executed and verified release. Publish only the files and destinations authorized by the user.
