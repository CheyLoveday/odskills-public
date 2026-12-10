---
name: analyse-finite-structures
description: Build graph, hypergraph, geometric, topological or finite-ensemble models from mathematical source data and calculate scoped invariants. Use for witnessed incidence, reachability, cycles, rank, homology or weighted violation profiles. For deriving one asymptotic count or density, use the corresponding counting or density workflow.
---

# Analyse finite structures

## When to use

Use this workflow when an incidence, topology or ensemble invariant would
resolve a question about a finite mathematical population.

## Inputs

A finite source roster, admissible witnesses, multiplicities and weights.
Specify the invariant and the map between computed and original objects.

## Procedure

1. For incidence, define vertices, edges or hyperedges by the actual
   witnessing relation. Retain witness IDs, direction, labels, and
   parallel edges when the conclusion uses them. State whether a simple
   graph, incidence graph or higher-order structure is intended. Before
   transferring a path or cycle back to the source, check that its steps
   can be realised consecutively on the same evolving source.
2. For geometry or topology, specify the coordinates or metric, any scale
   parameter and the actual rule for cells or simplices. State the
   coefficient ring for ranks or homology and check the boundary
   operators. Report the topological property of the specified object.
   Transfer to an underlying space requires a bridge. Edge data alone
   determine graph invariants and leave unspecified face data open.
3. For a finite ensemble, define the roster, its weights and a statistic
   such as the number of violated necessary tests. Count weighted masses
   by statistic before normalising. The constant coefficient of the
   violation generating polynomial gives the mass satisfying all declared
   tests. Interpreting it as a solution count requires sufficient tests,
   complete coverage and the appropriate weights.
4. Confirm a decisive invariant using a separate small calculation or
   identity, then perturb the modelling decision that matters. Try an
   explicit missing face, loss of a witness key or reweighting by distinct
   sources. See the [graph and ensemble example](references/incidence-and-weights.md).

## Outputs

Return the construction and enough witness or boundary data to reproduce the
invariant. Give the numerical result, sensitivity where relevant, and the
precise mathematical consequence licensed by the source map.

## Verification

Independently check the edge or boundary count, rank or total weight. Use
a control where the source does not provide the face, joint witness or weight
needed for the proposed interpretation.

## Stop

Stop at the
selected finite invariant and any open transfer.
