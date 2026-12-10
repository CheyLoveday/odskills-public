# Testing proof explanations

These trials used fresh Codex model contexts on 4 December 2026. Writers saw
the raw material and their assigned guidance. Readers saw one handout and
their questions. The source and assessor's answers stayed outside the reader
task. The trials used explicit file reads. No human readers participated.

## Matched writing and reconstruction

Three writers received the same [dispenser notebook and request](cases/dispenser.md)
and [Lean proof](cases/Walk.lean). One wrote unaided, one read the account
plugin's Lamport-Plus whose bytes matched public revision `379334a`, and one read the revised
skill and its proof guide. A separate assessor graded anonymized handouts
against the exact bound, its derivation, the stronger notebook claim and the
assumed audience. It accepted all three, also accepted a valid telescoping
proof and rejected a fluent draft that replaced a minimum charge by an exact
charge and assumed a next move always existed.

A fresh model reader for each handout reconstructed the induction at the
intermediate balance. All three correctly excluded four moves from seven
tokens and explained why three moves were not guaranteed. Two of their
examples obeyed the cost rule but would exclude the logged six-token run if
applied to the same device. The question had left the identity of the device
ambiguous. A new reader, asked to keep the same dispenser and its record,
gave all four allowed moves, preserving the three logged edges and adding
just a move from seven to five. It verified that five was a dead end.

The tested entrypoint SHA-256 was
`d9042d2b4d1fc664a97d063197b29422b5cfc42a2000ad1f7c7082b22747c916`.
The pilot guide SHA-256 was
`04b4c796a92261c42dd57d232b74d482fe97c8d2dc5688defea76778cf40cd25`.
The revised guide asks which object and observations a transfer must preserve.
Its SHA-256 is `3c07f8986a328dc0d57c31c10074562367780b941213533fa415bae0de44ec2c`.

## Other inputs and observed answers

| Input | What the model actually did |
| --- | --- |
| Scratch notes on $n$ integers in a row | Restored the empty prefix to the pigeonhole argument. From two equal residues at distinct indices it obtained a nonempty consecutive block, including when the sum is zero. It gave a row with no divisible nonempty initial segment. |
| A Lean standard-library proof about deleting a list position | Explained both directions using an original index distinct from the deleted one, including duplicates and deletion past the end. Lean 4.35.0 reported the expected equivalence for the exact declaration. [Pinned Lean proof](https://github.com/leanprover/lean4/blob/eb6cafb7290e8bd5f2937522d8d804f58f02bafc/src/Init/Data/List/Nat/Basic.lean#L191-L209) |
| An admitted lemma claiming arbitrary inputs equal, used to equate their readouts | Explained why equal inputs would suffice, located the inherited admission and refuted the universal claim using the identity on the natural numbers at 0 and 1. Lean exited successfully and printed `sorryAx` for the final declaration. [Lean's proof-validation reference](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) |
| The existing [residual quotient handout](examples/residual-quotient.md) | A fresh reader reconstructed the kernel witness $w-j$. Under the changed hypothesis $A\subseteq P$ it found a common representative, and gave two distinct lines in a plane whose quotient images coincide. |
| Four nearby requests and all 23 skill descriptions | A fresh model selected Lamport-Plus for a student explanation, Lean proof writing for a tactic repair, the correspondence auditor for a manuscript comparison, and no skill for punctuation. This exercised description choice. |

The first three rows used the pilot guidance. The quotient reader received
only the existing handout. The [Lean companion](examples/TwoReversals.lean)
to the [two reversals proof](examples/two-reversals.md) compiled on Lean
4.35.0 and its theorem reported no axiom dependencies.

## Retest with two decoders

A separate formalizer using `write-lean-proofs` supplied its checked Lean
file and handoff to a fresh writer using the revised guide. Both decoders
recover the original symbol on signals A and B. The lab also observed that
both return circle on C. The writer proved agreement on encoded signals by
choosing their common source symbol and gave two complete tables consistent
with the lab, one agreeing and one disagreeing on D.

A fresh model reader saw only that handout and a new observation that the
left decoder returns square on D. Both tables in the handout had used circle
there. The reader reconstructed the proof using the transmitted symbol,
then supplied two complete new settings with square on the left at D.
The right decoder returned square in one and circle in the other. Both
settings retained recovery on A and B and the observed readings on C.

## Repeat with a reader

Give a new writer only the two dispenser files linked above. For a reader trial,
use the [reader check](assets/reader-check.md) with just the finished handout.
Ask for the mathematical step that joins two consecutive parts of a run.
Then ask for a complete move relation under which the same dispenser can
halt after one move from seven while retaining the observed run from six.
Keep alternatives and grading criteria with the assessor.

Mathematical correctness on the matched case tied across all three writing
conditions. The model trials exercise reconstruction, transfer and a specific
handoff. The effect on human understanding and an advantage over previous
guidance on research-length proofs remain unmeasured.

## Weighted walks and infinite windows

On 4 December 2026, separate writers used the previous (`379334a`) and
revised (`7a55311`) Lamport-Plus instructions to explain the same
[weighted-walk notebook](cases/route-notebook.md) and
[Lean source](cases/RouteWeights.lean). A blinded assessor accepted both
handouts. Both used a common return walk to equate the totals of outward
walks. Both found readings that satisfy all five confirmed arrows and
explained why the full device still needs a universal statement about
closed walks and a return from the destination. The revised handout reached
the main idea sooner. The previous handout spelled out the induction that
justifies adding the totals. The assessor recognized an alternative proof
using the negative of the return total and rejected a draft that inferred
universal zero from one observation.

A fresh reader used only the revised handout and the
[new return measurement](cases/route-reader.md). It supplied a complete
seven-arrow graph preserving every measurement. In that graph an additional
outward walk weighs six, and following the measured return of weight minus
five gives a closed walk of weight one.

A separate writer explained the [infinite-window notes](cases/window-notebook.md)
from scratch. The proof took the supremum of the finite lower endpoints and
showed that every finite upper endpoint bounds that whole set. It explained
the roles of closedness and the bounded window. A new reader reconstructed
that proof and answered the [rational-time question](cases/window-reader.md)
using rational intervals around an irrational cut. It checked pairwise
intersection and showed why each proposed rational time is excluded by some
window. Both reader trials used model readers. These cases tested
mathematical reconstruction and transfer from one handout at a time.
