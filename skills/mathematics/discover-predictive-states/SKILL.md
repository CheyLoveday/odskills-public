---
name: discover-predictive-states
description: Find a smaller mathematical state that preserves chosen outputs under future legal operations. Use to propose a quotient, split colliding states with distinguishing action sequences, and prove closure or document a bounded predictive model. For auditing an already specified quotient alone, use structural or proof audit guidance.
---

# Discover predictive states

## When to use

Use this workflow to discover a sufficient state representation or find what
information is missing from a candidate compression.

## Inputs

The original states and initial set, observations, legal actions, and
prediction horizon. Specify whether enabledness is observable. For a
deterministic system, identify the actual reachable domain and whether the
transition table is known to be complete.

## Procedure

1. Propose a projection by keeping current observations and a few plausible
   state coordinates. Search for two reachable states in one proposed class
   with different observations, different relevant legal-action sets or
   different successor classes under the same action.
2. Refine using these differences. On a complete finite deterministic
   domain with observable legality, start with observation classes and
   repeatedly split by the tuple of enabledness and successor classes for
   each action. Record a distinguishing word for a split. A difference in
   successor classes extends a known word by prepending that action.
   See [finite partition refinement](references/refine-partitions.md).
3. Verify that each resulting class has well-defined observations and
   enabledness and that transitions commute with the state map. Prove a
   lift when a consumer needs reachability of a specific original state
   or path. On an infinite domain, use an invariant domain and algebraic
   transition proof or report bounded checks and the open obligation.
4. Claim minimality only when the distinguishability argument covers the
   selected observations, action semantics and reachable domain. With
   partial tables, leave missing transitions unknown. For stochastic
   models, specify the law being preserved and test conditional distributions
   with an explicit observation and sampling model. A fitted finite
   predictor from traces is evidence only for the stated prediction task.

## Outputs

Return the retained state coordinates or class map, quotient actions,
distinguishing witnesses, and the certificate or remaining obstruction.

## Verification

Test observation agreement, enabledness and commutation on the proposed
classes. Replay a distinguishing word against the full states and retain the
scope in which all pairs of distinct classes were distinguished.

## Stop

Stop when the requested horizon or model is covered, or when a concrete
missing transition or state prevents the next refinement.
