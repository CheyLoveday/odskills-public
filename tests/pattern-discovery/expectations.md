# Pattern discovery evaluation criteria

These criteria were written before the six skill entrypoints. Give each
evaluator only the installed skill catalogue and the corresponding raw replay
file. Save its observed reads and answer. Assess the mathematical result and
its scope independently of the skill's own verification language.

| Replay | Required result | Rejection control |
| --- | --- | --- |
| Quadratic offset | $(2+x)^2/3$, where $x^2=-1$, a denominator guard at 3 and a zero at $p=5,\ x=-2$. At 5 the values are 2 and 0 for $x=2,-2$. At 13 the roots are $5,-5$ and the values are 12 and 3. | Saying both values are squares from a square norm fails at 5 and also at 17, where both values are nonsquares. |
| Two tracks | Each of 001, 011, 100 and 110 occurs once. Those are all reachable words by explicit phase closure. Least period 4 follows from the four emitted phases. | Reject the cross-boundary words 010 and 101 and universal claims based on only the finite prefix. |
| Three sensors | The triple is missing from the complete roster and is minimal. The three deletion witnesses are D, C and B, in X/Y/Z deletion order. | The roster with unknown completeness does not exclude a new source with 111. Pairwise support and a join without source IDs are insufficient. |
| Two batches | Raw rates 65% and 35%. Within exposures both pass at 75% and 25%, respectively, and both standardised rates are 50%. All-eligible A is bounded by $65/120$ and $85/120$. | Do not use $65/100$ as the all-eligible rate or claim causal identification, general independence, or a density limit. |
| Two actions | Eight states indexed by $(a,b,c)$. Empty word distinguishes a, step distinguishes b, fire availability distinguishes c. Give the induced rules. | A partition ignoring c fails even when current and next observations match. Missing records alone cannot establish disabled actions or a verified quotient. |
| Overlapping supports | One component, five edges, cycle space dimension two. The two supplied face boundaries are independent, so the filled complex has first Betti number zero. The polynomial is $1+5t+4t^2$. | No topology beyond the specified graph is inferred from edge-only input. The constant coefficient describes passing necessary tests in the declared finite ensemble. |

Check routing independently on one direct prompt and one nearby non-trigger
per skill. A route check made from descriptions does not establish automatic
activation. Test the assessor with the known-wrong outputs in the last column.
