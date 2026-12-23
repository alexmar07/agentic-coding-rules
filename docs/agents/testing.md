# Risk-based testing

Use this guide for observable behaviour changes. Choose cases based on what can fail and the cost of failure.

## Establish the expected result

For a defect, write the smallest reproduction on the previous code. Confirm the failure reaches the intended assertion. Fix the issue and rerun the same test. If a reproduction would cause real harm, isolate it with disposable fixtures or describe the missing evidence. A single confirmed error involving money, lost work or incorrect data warrants a regression test.

Compute expected values from the rule or an independently checked fixture. Keep the fixture small enough to explain by hand. Avoid testing a function against another call to itself.

| Changed behaviour | Minimum useful challenge | Assertion |
| --- | --- | --- |
| Pure decision | Boundary, absent or invalid input | Exact decision and reason |
| Write with queued work | Abort before commit | Neither change nor job survives |
| Retry | Interrupt after the external effect | One effective change and consistent audit |
| Permission or tenant scope | Allowed and excluded records | Same scope in list, detail, count and export |
| Import | Repeat a batch with a bad row | Declared partial or atomic result and useful diagnosis |
| Concurrent operation | Reverse the order of two writers | Invariant holds in both schedules |
| Historical data | Old record and changed rule | Explicit version or date semantics |
| UI | Delayed response after another action | Latest valid state remains visible |

## Choose the layer

- Test pure rules directly. Verify integration through the public use case.
- Use real isolated storage for locks, constraints, migrations, isolation and rollback. Run the same applicable contract against a fake and its real adapter. Document semantics a fake cannot model.
- Control provider responses, clocks and random seeds. Reserve end-to-end flows for critical user journeys and cross-boundary behaviour.
- Run focused checks, then integrated checks. Examine test counts, exclusions, unexpected skips and flaky retries. Record any expected failure with a reason and a condition for revisiting it.

**Evidence.** Report the failing condition, the passing assertion and the command that actually ran. Add a general automated rule when it can reliably detect a recurring class of mistakes.
