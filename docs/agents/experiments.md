# Evaluation and experimental validity

Use for model evaluations, scoring rules, benchmarks and comparisons between configurations.

## Define the measurement before running it

Specify the question, unit of observation, eligible population, numerator, denominator and treatment of empty sets, blocked cases, retries and missing observations. Distinguish an intentional abstention from a case that never ran. Report the denominator alongside each rate.

Freeze dataset version, seed, expected outcomes, revision, configuration, model, budgets and repetition count. Keep the answer key isolated from the system being evaluated. Include a relevant baseline and negative controls. Label simulated approvals, scripted providers and human judgments separately.

## Check a counterexample by hand

A request expects a link from record A to B. The system proposes A to C. A simulated approver accepts it. The storage layer verifies A to C.

| Measure | Expected count for this fixture |
| --- | --- |
| Technically verified writes | 1 of 1 |
| Correct target | 0 of 1 |
| End-to-end success | 0 of 1 |

Test the trial and aggregate using the same fixture. If a target is required, a missing target cannot establish a correct match. Repeat with a blocked run and an unattempted case. State how each affects each denominator.

## Preserve the record

Keep all repetitions and failure reasons, including unfavorable results. Report spread, sample size, uncertainty, elapsed time and cost when relevant. Separate deterministic software checks from measured model behaviour. A single successful run establishes little about frequency.

**Evidence.** Version corrections to the oracle or metric. Explain the reason and rerun affected comparisons under a new identifier. Keep earlier results intact.
