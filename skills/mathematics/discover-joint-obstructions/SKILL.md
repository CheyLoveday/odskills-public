---
name: discover-joint-obstructions
description: Discover higher-order obstructions among conditions on the same mathematical source. Enumerate jointly absent patterns, prove exclusions on a complete domain and retain deletion witnesses for inclusion minimality. Use when marginal or pairwise tests miss a possible contradiction. For auditing a supplied certificate alone, use the corresponding audit skill.
---

# Discover joint obstructions

## When to use

Use this workflow to find jointly impossible conditions on one source.

## Inputs

A source domain, an exact roster or a scoped solver, source identifiers and
a finite predicate family. Specify the conditions that must hold together,
the observation coverage and eligibility, and the completeness evidence.
State the requested form of minimality. Across rosters, record the common
source and verified lifts or join keys.

## Procedure

1. For a complete finite roster, build a support set for each condition using
   original source IDs. Compute joint support by intersecting these sets. For
   symbolic sources, conjoin predicates under one source quantifier and seek
   a witness or derivation of impossibility. A join on a projected field
   needs a reconstruction proof to act as a join on source IDs.
2. For one candidate obstruction, delete redundant conditions while emptiness
   is certified. For a bounded census, extend compatible subsets in increasing
   size and prune supersets of already certified obstructions. State the
   searched predicates, order bound and any pruning rationale. With partial
   search, unresolved branches remain unknown.
3. For a certified inclusion-minimal obstruction, retain one legal source
   witness satisfying all remaining conditions after each single deletion.
   These witnesses suffice for all proper subsets by monotonicity. A
   minimum-cardinality claim additionally needs coverage of every smaller
   candidate in the requested search space.
4. Check the source scope independently. Missing rows, an unknown predicate
   value or a solver timeout can hide a witness. An exact necessary
   projection with no possible target can exclude its preimages. A
   compatible tuple in that projection needs a lift before it supplies an
   original-source witness. See the [four-condition example](references/deletion-witnesses.md).

## Outputs

Return the forbidden combination, emptiness evidence, deletion witnesses,
coverage boundary and live residual candidates. When evidence supports only
observed absence, report it with the missing coverage.

## Verification

Recompute the intersection or verify the symbolic obstruction. Re-evaluate
each deletion witness against its source and all retained predicates. Check
whether a row omitted by the coverage could still satisfy every condition.

## Stop

Stop at the selected
predicate family and order bound.
