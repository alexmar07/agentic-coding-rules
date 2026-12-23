# Performance and scalability

Use for changes to data access, bulk processing, caching, network fan-out or high-frequency paths.

## Bound the workload

Estimate typical and worst-case cardinality. Identify the largest collection held in memory, the number of round trips per input and the longest transaction. Filter and project close to the data source while preserving scope. Prefer set-based reads, stable pagination and bounded batches. Cap parallel work and pending work separately.

Check query plans against representative distributions before adding indexes. Account for index maintenance and write cost. For a new cache, define the key, scope, invalidation event, acceptable staleness and behaviour on a miss.

## Measure before claiming an improvement

Use identical data generation, configuration and correctness checks on both revisions. Include at least two representative sizes, skewed inputs and the largest expected tenant when relevant. Separate cold and warm runs. Report variability and avoid percentiles from an inadequate sample.

| Revision | Rows and distribution | Repetitions | Elapsed time | Peak memory | Queries or calls | Result check |
| --- | --- | --- | --- | --- | --- | --- |
| Baseline | | | | | | |
| Candidate | | | | | | |

For incremental work, compare a changed record, its dependents, a deletion and a late correction with a complete recomputation. Exercise cross-batch rules. Keep partially built results out of views that promise a coherent snapshot.

**Evidence.** State the observed bottleneck, measurement conditions, result equivalence and remaining limit. Treat larger untested sizes as hypotheses.
