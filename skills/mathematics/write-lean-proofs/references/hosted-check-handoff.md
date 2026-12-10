# Prepare a hosted Lean check

Use for a source owner who needs someone else to run an exact Lean check.
Fill the request from the reviewed source and carry unresolved fields as
open. The operator checks runner support and authorisation under the
receiving project's policy.

## Copyable request

| Field | What to supply |
| --- | --- |
| Target and action | Project, purpose, named declaration and module, requested build/comparator/export/replay stages and expected output |
| Reviewed source | Full commit, patch and reviewed archive hashes as applicable, allowed transfer paths, archive root and manifest |
| Environment and inputs | Lean and Lake pins, dependency locks, import closure, path and auxiliary inputs, selected facets, required cache prerequisites and runner/platform restrictions |
| Exact acceptance | Receiving import and typed use, expected declaration type, allowed axiom names, comparator policy and downstream or independent checks required |
| Assumptions and omissions | Remaining mathematical premises; unavailable inputs; modules, consumers and assurance stages outside this request |
| Prior evidence | Existing request and run IDs, source/evidence identity, last observed state and first failing diagnostic, retained artifact/log locations and hashes |
| Authority and next step | Authorised operator and transfer, execution or readback scope, profile, applicable spending or retry permission, and first unresolved decision |

On completion, retain the completed request, actual commands and
environment, artifact and receipt identities, and an outcome for every
requested stage. When a run went quiet, reconcile its last known ID and
request before replacing it. A retry needs its own applicable authority
and confirmation that the runner and selected effect can safely repeat.

## Worked request

The owner of a synthetic scoring project wants `ScoreReport` to import
`ScoreCore` and check this exact type in its own file.

```lean
#check (ScoreReport.report : Nat → Nat)
```

- Select `ScoreCore.lean`, `ScoreReport.lean`, the Lake configuration,
  `lean-toolchain` and dependency lock when applicable. Add the selected
  source digest and actual commit from the owner's checkout before transfer.
- Require the scoped build, the typed use above and a named axiom check
  with an empty allowlist if that is the owner's policy. Record the
  result of each. Whole-project verification and independent replay sit
  outside this example's request.
- A first receipt for another selected target reports failure with a
  diagnostic and a request ID. Preserve both, and mark that failure's
  own dependents unrun. A quiet independent run with an ID calls for
  readback on that ID. Proceed with a fresh attempt only when the
  terminal state, retained inputs, repeat safety and applicable authority
  are established.

The example supplies the form of a request. The operator must bind real
source and toolchain pins before using it. Record a missing profile or
permission as open and return the request for the owner's decision.
