# Issues and coordinated work

Use for multi-step changes and shared work. Follow the repository's existing tracker and conventions. For small changes a short plan in the current conversation is sufficient.

## Choose one tracker

This convention follows [Matt Pocock’s setup workflow](matt-pocock.md). Keep the project's existing tracker. For GitHub or GitLab, record the repository, parent issue, blockers and closure convention in this file. For a local tracker use one feature directory, for example:

- `.scratch/receipt-retries/spec.md` for the acceptance criteria
- `.scratch/receipt-retries/issues/01-capture-timeout.md` for the first ticket
- `.scratch/receipt-retries/issues/02-reconcile.md` for a dependent ticket

Start a local ticket with its title and a `Status:` line. Link any prerequisite under `Blocked by:` and preserve the decision history under `## Comments`. Confirm whether the directory belongs in version control before publishing it. Avoid duplicating work across two trackers.

## Keep the requirement traceable

Record the outcome, acceptance examples, scope exclusions, affected contracts, source decisions and verification plan. Resolve ambiguity from current requirements and recorded decisions. Check current code and tests for compatibility. Separate established behaviour from planned work.

For a reversible local choice, record the assumption and continue. Surface unresolved business rules, incompatible contracts and irreversible decisions to the decision owner. Group questions that genuinely require a response. Avoid blocking independent work.

## Integrate deliberately

When parallel work has been authorized, identify dependencies and assign ownership of shared interfaces, migration ordering and generated files. Integrate changes against the same base. Recheck wiring, merge resolutions and the end-to-end outcome on the merged revision.

Before closure, account for every acceptance criterion, missing test, open decision and known limitation. Link deferred work to an owner when one exists. Clearly identify incomplete work.

**Evidence.** Link the relevant decision and the check that proves each material outcome. Use the [issue template](../templates/issue.md) and [triage vocabulary](triage-labels.md) if the project lacks equivalents.
