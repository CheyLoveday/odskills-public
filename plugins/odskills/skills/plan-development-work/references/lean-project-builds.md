# Plan a Lean build and qualify artifact reuse

Use for a selected project build, focused projection, or rebuild after a
dependency change. Start with the source owner's requested target and
consumer tests, allowed execution policy and supported runner configuration.
Route a declaration-level failure with established imports to elaboration
diagnosis.

1. Bind the source revision, dirty patches, `lean-toolchain`, Lake config,
   manifest and dependency identities, package/library roots, target facets,
   relevant flags and platform. Record generated inputs and owned auxiliaries,
   delivery boundaries and the expected assurance profile. An unsupported
   executable Lake configuration stays blocked on that runner. Preserve
   the submitted configuration and identify the supported path before
   changing it.
2. Derive the actual transitive imports of the selected targets. Order
   prerequisites before consumers. Include owned auxiliary inputs and pinned
   dependencies needed by the selected runner. Preserve namespaces and
   visibility. Record omitted root members and consumers explicitly. A
   complete selected projection can still leave the whole-project build or
   verifier profile unrun.
3. Match each reusable artifact to its module and facet, source, dependency
   closure and options, toolchain/Lake version, platform/ABI and digest or
   other provenance required by the selected runner. Apply the documented
   rules at the pin. One module's source hash or a matching output filename
   does not establish cache identity. When a relevant supplier changes,
   invalidate its dependent cone and evaluate independent branches against
   their own inputs. Keep editor and compiled outputs at their proper facets.
4. Build or plan only the authorised scope. Record the first failed target,
   its dependents unrun for that attempt, and independent results whose
   input identity still holds. Preserve logs, run and request IDs, custody
   and partial artifacts. On observation loss, ask the runner to reconcile
   the existing run before a new attempt. Keep terminal status, repeat
   safety and retry authority separate.
5. Hand off the selected closure, ordered targets, expected artifacts,
   retained or invalidated receipts, executed commands, unresolved checks
   and next permitted action. Distinguish selected compilation, downstream
   use, elaborated statements and axioms, and independent export/replay or
   protected comparison. A source manifest or a count-only receipt leaves
   artifact custody unverified.

| Target | Prerequisites and inputs | Artifact identity and provenance | State and evidence |
| --- | --- | --- | --- |
| Module and facet | Direct inputs, transitive pins, required auxiliary, options and platform | Expected identity, observed digest and matching receipt | Reused, built, failed, pending, unrun or blocked |
| Required consumer or profile | Actual imported declaration and receiving check | Exact revision and expected type/axioms | Observed or unrun build, axiom, replay and comparator gates |

Use the source owner's documentation for commands and supported runner
behavior. The [Lake reference](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/)
describes modules, facets and build semantics; select the version that
matches the project. A hosted handoff should include the protected request
identity and scope. Follow hosted-only policy where the project requires it,
and keep provider commands in the operator's versioned documentation.
