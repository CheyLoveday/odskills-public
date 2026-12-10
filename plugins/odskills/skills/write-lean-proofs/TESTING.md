# Lean-to-reader handoff

On 4 December 2026 a fresh Codex agent used the candidate `write-lean-proofs`
entrypoint (SHA-256 `5901fe1ba621558071047b4f13c3945d815a8002864d3e7d96a19d79efbb2ecb`).
It received a transmitter notebook and produced a
[complete Lean file](examples/Decoders.lean) and a separate handoff for a proof writer.

## Replay

Give the formalizer just this brief. Two functions decode messages to symbols.
Both recover every symbol when applied to its encoding. The notebook concludes
that the decoders agree everywhere. Formalize what follows for an actual
encoded message and prepare the mathematical handoff for a colleague who
writes for readers unfamiliar with Lean.

## What the formalizer delivered

For an encoded message, choose a symbol that encodes to it. Both decoders
recover that same symbol. The handoff names this witness, the two recovery
hypotheses and the step that would extend the result to every message.
It also gives a formal example with two symbols and one extra message on
which the decoders disagree.

Lean 4.35.0 compiled the returned source with its sole import `Init`.
Inspection of `DecoderAgreement.agreeOnEncoding`,
`DecoderAgreement.agreeOnEncodedMessage` and
`DecoderAgreement.offImageCounterexample` reported no axiom dependencies.
The packaged file has SHA-256
`87b05ff2cf5217e789c1d2ef62f74aa9f0beb55bd839e85c4c2d85a940eb756e`.

This was one explicitly selected formalization with a handoff to another
model. That writer used the witness in its student proof and distinguished
encoded signals from agreement observed in the lab. A further model reader
reconstructed the witness and adapted the counterexample to new data. Human
reader comprehension, harder formalizations and incremental benefit of the
handoff on other projects remain open.

## Making the common-return proof explicit

A second fresh formalizer received a working Lean proof that two outward
walks have equal weights when the same return walk closes each of them with
total zero. It was asked to clarify the proof body and preserve the exported
statements. In the [refactored Lean source](examples/RouteWeightsReadable.lean)
the formalizer named the return walk, displayed the two zero-total identities
and cancelled the common right summand using `Int.add_left_inj`. Its handoff
identified both hypotheses and the exact claims still open for the measured
device.

Lean 4.35.0 checked both files. A byte comparison identified only the changed
proof body, and the elaborated signatures of `join`, `equalWeight` and
`edgeWeight` matched. The refactored declarations report `[propext]`.
The previous `equalWeight` and `edgeWeight` also listed `Quot.sound`.
The packaged refactor has SHA-256
`bb0659de10fda5781c24df7e7e9da651166303b9641184dcadcec042c0008085`.

## 10 December 2026 hosted handoff

A fresh read-only Codex turn used the optional hosted handoff on a synthetic
incident. It bound the typed use and axiom policy, left missing profile and
authority fields open, reconciled the quiet run by ID and permitted the one
explicitly authorised terminal retry variant in its plan. The existing
guidance response made the same substantive decisions. Neither trial ran
Lean or exercised a provider.

## Hosted Lean verification follow-up

The synthetic request was exercised through odProof with Lean 4.35.0.
The exact protected candidate passed its six checkers, axiom control and
interface comparison. The focused build produced separate typed and axiom
readbacks for the selected consumer, with a missing-input control keeping
the dependent check blocked. The source fixture is under
`tests/fixtures/lean-engineering`. The prior retry-decision replay remains
separate from the actual compilation and comparison outcomes.
