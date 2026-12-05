# Compare conditional frequencies on common support

| Batch | High exposure passes / eligible | Low exposure passes / eligible | Pooled |
| --- | --- | --- | --- |
| A | 8 / 10 | 18 / 90 | 26 / 100 |
| B | 63 / 90 | 1 / 10 | 64 / 100 |

Within each exposure, A has a higher pass rate by one tenth. On a target
split equally between the two exposures the rates are $1/2$ for A and $2/5$
for B. The pooled difference uses different proportions of high exposure
in A and B. These are descriptive comparisons of a finite table, with no
assumption that exposure causes a change in the outcome.

When an additional eligible mass $U$ has unobserved binary outcomes, a
known passing mass $P$ out of observed mass $N$ gives the interval from
$P/(N+U)$ to $(P+U)/(N+U)$ with nonnegative weights and positive total mass.
The interval addresses pooled missingness. Exposure-specific bounds also
need the unobserved mass by exposure or constraints on that allocation.

For a proposed independence check, compare
$|A\cap B\cap S|/|S|$ with $|A\cap S||B\cap S|/|S|^2$
on the same nonempty eligible source set $S$. A stratified equality is
relative to that stratum. Pooling with different stage weights or replacing
a common source by a join of separate marginals changes the question.
