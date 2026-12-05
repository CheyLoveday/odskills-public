---
name: analyse-density-and-dependence
description: Analyse frequencies, selection effects, density candidates and dependence in mathematical censuses or sampled arithmetic populations. Use to define eligible denominators, compare conditioned counts, test mechanism-based explanations and specify an asymptotic obligation. For an exact count or bound already proposed, use the appropriate proof or evidence audit.
---

# Analyse density and dependence

## When to use

Use this workflow to explain a finite frequency or dependence pattern, or to
identify a precise conjecture about a limiting density.

## Inputs

A specific contrast, the source unit, eligible population, size parameter,
exposure and selection stages. Specify outcome and weight before counting.
Record tested, passed, failed, skipped and unknown units. Track repeated
windows, duplicate witnesses and common ancestors.

## Procedure

1. Write each numerator and denominator as counts or weighted masses over
   explicit sets. Reconcile totals at every conditioning stage. For a
   survivor-only sample, estimate the conditional quantity it actually
   observes and bound the full-population result where the missing mass
   is known. Leave zero-denominator strata undefined.
2. Compare pooled and within-stratum counts on common support. If combining
   strata, use declared target weights and show the weight shift as well as
   the rate shift. For joint tests, count intersections on one source
   before comparing with a product-of-marginals or other declared baseline.
   A pairwise comparison addresses only the pairs measured.
3. Turn the proposed explanation into a discriminating prediction. Before
   seeing validation outcomes, specify a new source family, scale block or
   arithmetic phase, the matched baseline, numerator, denominator and failure
   condition. Keep dependent records on the same side of the split.
   Report finite, exact frequencies for a complete census. For sampled
   populations, justify any uncertainty calculation from the actual sampling
   or dependence model.
4. For a limiting density, state the ordering or height function, the
   reference family and the proposed ratio of counting functions. Give
   the theorem, transfer and error term that would control that ratio,
   or state what remains open. A stable table supplies a candidate for
   that theorem.

## Outputs

Return counts and weights, conditional and pooled comparisons, a selection or
missing-data account, and the validated scope or next test. The
[stratified example](references/conditioning.md) gives a short calculation.

## Verification

Reconcile totals across all eligible and unobserved cases, then reproduce the
contrast on the same source units and target weights. Report what a prospective
check actually covered and which assumptions a proposed limit still needs.

## Stop

Stop at the requested contrast, validation range or proof obligation.
