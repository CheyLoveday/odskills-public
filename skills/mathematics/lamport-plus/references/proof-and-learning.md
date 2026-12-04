# Proof hierarchy and reader reconstruction

## From scratch work or Lean

Identify who will read the proof and what they can be expected to know. Use
the stated audience when available. Otherwise begin with the background the
argument requires. Introduce unfamiliar objects by saying what they let the
reader do. Keep the source handy while drafting, then read the exposition
once with the source covered.

**Recover the claim.** Read the notebook's target and the formal statement
independently if both exist. Unpack the definitions that affect their meaning.
Keep track of what ranges over what, which choices can depend on earlier
ones, and which hypotheses come from the application. When the two targets
differ, state the result the source establishes and the precise extra step
the notebook needs. If the stronger assertion is false under the given
hypotheses, show a counterexample and say what it refutes.

**Recover the reason.** In a scratch argument, find the move that makes
progress and work out why it is legal. Restore an omitted step if you can
derive it. When a choice seems unmotivated, show what the conclusion requires
and how that suggests the choice. If you supply a new argument for a gap,
identify that contribution when provenance matters. If a premise or derivation
is still missing, carry the gap to the conclusion that depends on it. Keep a
failed attempt only when seeing where it breaks clarifies the successful one.

In a Lean proof, group lines by the mathematical job they do. For a chosen
witness, say where it comes from and why it works. For an induction, say what
stays true when a step is added. For automation, recover enough of the
identity, inequality or invoked theorem for this reader to justify the move.
An alternative derivation can explain the same fact. Identify it as such if
the reader asks how the given proof works. If the declaration uses an opaque
lemma, state the lemma and check its hypotheses at the application. A premise,
an admission or an unseen proof body supplies no local derivation to narrate.
Report a build or axiom check only against the declaration actually checked.

**Write for the reader.** Give the claim, the idea that makes it work, and a
proof in the reader's ordinary notation. Spend the detail where a reader
would otherwise have to guess. Put source names or a short crosswalk after
the proof when someone needs to find the corresponding formal step. The
[two reversals example](../examples/two-reversals.md) shows a scratch claim,
a Lean proof and the mathematical explanation a student can read on its own.

## Write the argument

Begin with the exact theorem. Use `ASSUME` and `PROVE` when they clarify
scope. The top level should state the strategy, why the decisive intermediate
claim helps, and how the steps reach the goal. Use labels such as `⟨1⟩1`
and `⟨1⟩2` with deeper levels when the reader needs to navigate subproofs.
Use ordinary paragraphs for a short reader-facing proof. Cite the enclosing path when
local labels repeat, or give reusable facts stable names.

Use `TAKE` for an arbitrary object, `ASSUME` for a scoped premise,
`CHOOSE` for a witness, `CASE` for a branch, `SUFFICES` for a reduction,
and `QED` for closure. Give the object a type where it enters scope. Explain
why a witness exists, how it is constructed and why it has the required
properties. Discharge local assumptions, verify exhaustive cases, and keep
witnesses in scope. Check both directions of each equivalence. Split steps
that introduce independent obligations. Justify every substantive leaf with
a definition, identity, prior step or identified theorem and its applicable
hypotheses. Check for circular dependencies.

For `OPEN`, name the missing assertion under the assumptions available at
that leaf and identify the dependents. Keep supplied premises visible at
their point of use. An abstract conditional proof can be complete while an
application remains open. Review terminology and the exact statement against
the proof, claim registry and any formal target.

## Help a reader reconstruct it

Present the objective and governing idea before technical details. Explain
how backward and forward reasoning led to the useful intermediate lemma,
where the load-bearing hypotheses enter and which steps still work without
them. Show how choices of representatives and witnesses are justified.
Label intuition and follow it with the exact implication or equality it
suggests. Keep the same domains, hypotheses and conclusion at each level.

Show the top-level route first and put leaves where the reader can expand
them as needed. Ask the reader to recover the decisive reduction, justify
a witness and locate the first step lost if a hypothesis is removed. Offer
a new problem with a similar mechanism and an explicit change in assumptions.
When assessing transfer, give the new statement and necessary inputs first,
withhold the solution, and score the argument independently of fluency.
Treat a question set as a proposed assessment until a reader actually
attempts it.

To test an explanation, give a fresh reader just the handout and a question
whose answer requires the decisive step. Ask them to reproduce that step and
apply it to a changed case. Accept any mathematically sufficient reconstruction.
Specify whether the new case uses the same object or a different one. A
counterexample about the same system must preserve its other hypotheses and
recorded observations. Ask the reader to check their witness against those facts.
Record the answer and where the reader had to guess. Identify human and model
readers explicitly. If comparing drafts, give each reader one version and
withhold the source, answers and other version.
