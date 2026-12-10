# Diagnose Lean elaboration and receiving interfaces

Use this guide when the mathematical target and receiving interface are known
and a declaration, term or interface check fails for an uncertain reason.
Use proof construction for a missing argument or premise, project planning
for a missing import or stale build, and kernel profiling for measured cost.

1. Freeze the target and actual use, source and dirty bytes, toolchain,
   imports, options, local notation and instances, and the first failing
   diagnostic. Classify the action that produced it. A parser, elaborator,
   tactic, kernel, export, protected interface comparator and project build
   observe different things. If a declaration's type elaborated and its
   proof failed at a tactic, retain both observations.
2. Reduce to the smallest reproduction that still reaches the same failure
   with the same relevant inputs. Inspect the selected term or declaration
   against an explicit expected type. Change a single local choice for each
   probe. Use printing and trace options only in the diagnostic scope.
3. Repair the narrow boundary. Retain exact binders, types, axiom policy,
   visibility and consumer requirements. Try explicit arguments and local
   dictionaries, typed helper terms, oriented transport or a proved
   enclosing equality before unfolding a bundled projection. Leave an
   obligation open when the proposed cast or proof needs a missing premise.
4. Compare the exact revised declaration and consumer with the frozen
   expectation. If the project requires stored-expression identity, run
   its comparator on that specific declaration pair under the pinned
   configuration. Definitional equality, similar pretty printing and
   comparisons on neighbouring declarations give their own evidence.
   Retain the original failure, a known-good use and an adverse alternative
   that the intended check rejects. Report observations and unrun gates.

| Suspected cause | Discriminating probe |
| --- | --- |
| Inserted implicit binders, universes or coercions | Print `#check @name` or a typed scratch term with narrowly scoped `pp.explicit` and `pp.universes`. Compare each type and make the intended conversion explicit. |
| Unexpected instance, diamond or unresolved metavariable | Inspect the actual dictionary used at the mismatch. Run `#synth` for the exact class and indices, then explicitly supply each plausible instance to the same typed use. Use targeted `trace.Meta.synthInstance` when the pin supports it. |
| Dependent index or heterogeneous equality | Compare inferred and expected fibres; check the direction of the family equality before transport. For `h : i = j` and `x : F i`, `Eq.mp (congrArg F h) x` has type `F j`. A missing `h` or equivalent transport leaves a mathematical obligation. |
| Bundled maps or transparency | Compare head constants, structure projections and their instances. Test the enclosing map or a local unfolding separately from exact stored-type acceptance. Recheck an actual protected use before selecting a repair. |

Check the supported commands at the actual toolchain pin. The named probes
are documented for Lean 4.35 in the
[Lean 4.35 command and option source](https://github.com/leanprover/lean4/tree/eb6cafb7290e8bd5f2937522d8d804f58f02bafc/src/Lean)
and explained in the
[Lean reference](https://lean-lang.org/doc/reference/latest/Interacting-with-Lean/) and
[instance synthesis guide](https://lean-lang.org/doc/reference/latest/Type-Classes/Instance-Synthesis/).

When execution is outside scope, return the reproducer or proposed probe,
the precise comparison that remains unrun, and a handoff for the authorised
owner. Follow the project's execution policy, including hosted-only Lean
checks where required.
