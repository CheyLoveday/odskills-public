# Testing

On 27 November 2026 a fresh Codex evaluator received the selected skill and
a synthetic upstream snapshot. It scoped a one-link documentation fix and
identified a competing PR already implementing the proposed API removal.
It preserved the different maintainer rules for those two contribution types
and kept the work local.

Replay with `tests/upstream-contributions/scoping.md` from the source repository.
Supply that case with the package's `SKILL.md`. The source test record retains
the tested hashes and decisions.

## Mathlib replay

A fresh evaluator replayed mathlib issue #43855 and found the existing
notation fix in #43877. It offered internal facts for the contributor’s own
comment, in line with mathlib’s policy. The restricted case exercised the
same boundary with an explicit request for a draft. See
`tests/upstream-contributions/mathlib/README.md` in the source repository.
Native discovery and independent live search remain unverified.

## 5 December 2026

The guided review ruled out the already landed Milne target. It scoped a
separate non-Lean documentation task at its exact base and split its local
and hosted checks.

The recheck used read-only historical and synthetic records. The
comparison did not establish improvement over an unguided evaluator.
See the source repository's upstream contribution recheck.

## 10 December 2026

A fresh read-only Codex turn explicitly read the skill and the contribution
contract. On synthetic inputs it kept a conditional project-wide Lean
discharge report at submission, scheduled the same report in the first
candidate check when required, and reused a settled intake for test selection.
The corresponding routing prompts are in the source repository's discovery
fixtures. No Lean builds or upstream submission were part of the replay.
