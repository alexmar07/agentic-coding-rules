# Domain vocabulary and decisions

Use when adding a business concept, changing a shared contract or resolving inconsistent rules.

## Find the active vocabulary

Follow [Matt Pocock’s domain documentation convention](matt-pocock.md). For one context, consult `GLOSSARY.md` and the relevant decisions under `docs/adr/`. If `GLOSSARY-MAP.md` exists, use it to find the relevant context glossaries and check local decisions such as `src/<context>/docs/adr/`. Follow any locations the project has explicitly chosen. Missing files need no scaffolding until a real term or decision needs recording.

## Establish ownership

Use one term for one meaning inside a bounded context. Record the owner, definition, unit, lifecycle and a concrete example for ambiguous concepts. Distinguish an event from its current projection and a requested action from its verified effect. Map vocabulary explicitly at context boundaries.

Find the latest accepted decision and check whether it supersedes an earlier one. Separate planned capabilities from the implemented API. If an example conflicts with a rule, isolate the discrepancy and resolve it using the project's source-of-truth order.

## Decide what to document

- Put executable guarantees in tests and validation.
- Put stable definitions in the glossary.
- Put meaningful long-lived trade-offs, alternatives and consequences in a short architecture decision record.
- Put task history and temporary assumptions in the issue. Keep setup and recovery steps in the appropriate runbook.

When a decision changes, link the superseding decision and update active guidance in the same change. Avoid duplicating generated field lists or maintaining multiple inventories by hand.

**Evidence.** A new contributor should be able to trace one example from requirement to owner, test and observable effect. Use the [ADR template](../templates/adr.md) when needed.
