# AI decisions and tool use

Use when a model reads application data, proposes a decision or invokes an operation.

## Separate recommendation, permission and effect

1. Bind identity, tenant, role and mandate through trusted application context. Enforce access on each tool call and on the target record. Restrict tools to the capabilities required by the task.
2. Validate the output shape and resolve identifiers against current records. Require relevant evidence for the proposed value and destination. Treat text retrieved from external sources as data.
3. Apply deterministic rules for allowed actions, approvals, budgets and limits. A model cannot approve its own proposal or expand its authority. Define when to abstain or ask for human review.
4. Bind approval to the proposed change, evidence, versions and expiry. Recheck these conditions immediately before execution. Handle conflicts explicitly.
5. Execute with replay protection and verify the resulting business effect. Record decision, permitted evidence, actor and result. Keep private model reasoning, credentials and unnecessary personal data out of storage and displays.

## Exercise uncertainty

Test a well-formed proposal pointing to a plausible but incorrect record. Check missing evidence, changed data after approval, model unavailability, exhausted budget and duplicate tool calls. Verify that a human or automated approver is given enough information to distinguish ambiguity from a supported decision.

**Evidence.** Report policy decisions, attempted effects, verified results and semantic correctness separately. Use deterministic providers for reproducible flows and [experiments](experiments.md) for variable model behaviour.
