# Testing

On 27 November 2026 fresh Codex evaluators applied the selected guidance to
synthetic GitHub snapshots. The cases covered stale approval, a dependency
landing via squash merge, a green head check that applies before queue entry,
and a missing merge-group check. The composed submission brief stayed local
and withheld readiness after the head changed.

Replay with `tests/upstream-contributions/lifecycle.md`,
`tests/upstream-contributions/check-revisions.md` or the composition case from
the source repository. Supply the selected source package and case. The
source test record retains the hashes and decisions.

## Mathlib replay

A fresh mathlib #43877 replay verified Bors’s landing on `master` despite
GitHub’s unmerged flag. The restricted case kept the dependent contribution
pending when destination evidence was unavailable. The response supplied
internal facts under mathlib’s comment policy. See
`tests/upstream-contributions/mathlib/README.md` in the source repository.
Live writes and native discovery remain unverified.

## 5 December 2026

The guided review accepted the exact simulated opening, blocked mismatched
authority and evidence, and kept the Milne wiring outcome separate from
the additive merge.

The recheck used read-only historical and synthetic records. The
comparison did not establish improvement over an unguided evaluator.
See the source repository's upstream contribution recheck.
