# Critical review

Use after a substantial implementation or when reviewing someone else's work. Begin from the original requirement and the complete diff. Form an independent assessment before relying on the implementation summary.

## Challenge the design

1. Which assumption could be false, and what input would demonstrate it?
2. Can a duplicate, a late result or another writer change the outcome?
3. What remains if execution stops after the first durable side effect?
4. Which downstream view, report or event consumer could retain obsolete data?
5. Does every affected path respect the same scope and business rule?
6. What grows with volume, and how is work bounded?
7. Do expected values come from an independent source? Would the previous implementation fail the new test?
8. Could a simpler change preserve the same guarantees? Are migrations, dependencies, generated files and documentation intentional?

Use only questions relevant to the change. If independent review is available and authorized, provide the reviewer with the requirement, diff and test evidence. Integration still needs review of the merged state.

## Report actionable findings

Lead with observed impact. Cite the location, trigger, expected and actual result, evidence and a focused remedy. Distinguish a reproduced failure from a risk inferred by inspection. Prioritize data loss, incorrect decisions, broken contracts and unrecoverable work over style.

Correct in-scope findings, rerun affected checks and review the resulting diff. Track unrelated improvements separately. If no findings remain, mention important paths that were not exercised.

**Evidence.** Use the [review template](../templates/review.md) when a durable record helps. Avoid declaring production readiness from a local test run.
