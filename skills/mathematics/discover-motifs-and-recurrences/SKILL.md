---
name: discover-motifs-and-recurrences
description: Discover local motifs, missing words, periods or recurrence candidates in ordered mathematical records and validate them on legal windows or exact transitions. Use for sequences, tracks, modular phase orbits and occupancy masks. For certifying a supplied periodic exclusion, use computational evidence auditing.
---

# Discover motifs and recurrences

## When to use

Use this workflow when the order of observations matters and the motifs or
recurrence are still to be found.

## Inputs

Source indices, valid adjacency or an exact successor law, the alphabet,
the available range and the selected window lengths or recurrence orders.
Mark missing values, gaps and track ends that prevent eligible windows.

## Procedure

1. Enumerate eligible windows within each track. Store representative source
   starts, counts and the number of eligible starts at each requested length.
   Keep unknown symbols and unvisited phases distinct from observed zeros.
   Quotient by reversal, translation, relabelling or cyclic shift only when
   the source or question permits it. If counting orbit representatives,
   report their weights and the original count.
2. Compare observed and expected words under a defined baseline, such as
   overlapping prefix/suffix extensions, phase classes or a competing
   short recurrence. Report the smallest disagreements and retain supporting
   windows. For an absent word, test shorter admissible subwords if claiming
   minimal absence. Keep absence in the observed roster distinct from exclusion
   in the generating system.
3. To infer a recurrence, test a bounded space of orders and coefficients with
   exact arithmetic in the declared domain. Keep initial conditions, preperiod
   and period separate. Freeze the candidate and test another track, future
   block or size range. Split at source or time boundaries so overlapping
   windows cannot carry fitted symbols into the test.
4. For an infinite or all-starts claim, derive an exact recurrence or close the
   reachable phase system under legal transitions. Match the scope of the
   claim to the covered seeds and prove transitions or path constraints in the
   original model. Check that a claimed least period rules out smaller shifts.
   A repeated emission can occur before its underlying state repeats.

## Outputs

Return the window definition and eligible count, retained motifs with source
starts, the proposed or proved recurrence with initial data, and the
smallest falsifier or remaining coverage obligation. The
[two-track example](references/two-tracks.md) shows why retaining source
boundaries matters.

## Verification

Compare eligible starts and their words against a direct source scan. Reject
boundary-spliced windows and test a held-out block or a reachable phase that
the proposed recurrence did not use.

## Stop

Stop after answering the selected window or recurrence question and reporting the evidence level.
