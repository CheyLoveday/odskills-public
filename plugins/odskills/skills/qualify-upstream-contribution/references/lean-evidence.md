# Qualify Lean contribution evidence

Use this guide when a receiving repository needs proof, semantic,
performance or integration assurance. The consumer defines its commands,
required stage, permitted execution, dependency pins and axiom policy.

- **Bind the claim.** Read the authoritative statement and the actual
  elaborated declaration where available. Check domains, quantifiers,
  hypotheses and import/dependency closure. Use
  `audit-lean-correspondence` for the semantic bridge. A bridge from a
  published result can still need existence, equivalence or transport
  in one or both directions. Record the status of any retained premise.
- **Bind the execution.** Record the precise check scope, verification
  base, patch or added-file digest, toolchain and dependency state.
  Separate module build, axiom, proof replay, downstream caller and
  hosted discharge results. A project may give a discharge check to
  hosted CI after submission. For a remote-only policy, use the
  designated runner under the current authorization. Missing availability
  or permission leaves execution blocked or unrun. Local builds, editor
  elaboration, containers or delegated runs still count as local when
  they execute on that machine.
- **Reconcile with the candidate.** On a rebase, compare the checked
  diff and affected input closure. A matching proof file can retain
  exact file evidence without establishing whole-candidate verification.
  For a refactor or optimisation, check required declaration interfaces,
  axioms and consumers. Use `profile-lean-kernel` when measurements
  are needed. Keep the measured target, importer and end-to-end scopes
  distinct, even when an output object matches.
- **Report integration.** Identify which named caller uses the result
  and whether a proof supplies a premise, replaces it with an equivalent
  premise, or removes it from the agreed downstream interface. A green
  discharge-job status can leave project-specific theorem-match or
  fold output unknown. Preserve known missing tests and substantive
  review gaps.

[Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
