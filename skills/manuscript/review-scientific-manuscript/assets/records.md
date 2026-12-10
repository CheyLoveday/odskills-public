# Manuscript review records v1

The [runbook](../runbooks/scientific-manuscript-review.md) defines scientific
workflow. [Example packet](example.packet.json) and
[example review](example.review.json) are copyable JSON records showing a
bounded, synthetic report. Use empty arrays when no items apply.

| Record | Fields and constraints |
| --- | --- |
| Packet | schema_version=1, id, revision, date, manuscript_locator and manuscript_sha256, venue, checklist, environment, budget, scope, permission, evidence and claims |
| Permission | context is author_side or confidential_peer_review. processing must be approved before checking the review record. Record approved_by, policy_basis, handling, disclosure and execution_authorized separately. The validator checks the recorded gate, and the review operator verifies its authority before opening material. |
| Evidence | Unique id, locator, visibility, and state supplied, absent, inaccessible or untested. Supplied items carry sha256. Other states carry a reason. |
| Claim | Unique id, exact wording, anchor, kind, evidence_ids, depends_on, interpretations and surviving_support |
| Consolidated review | schema_version=1, packet_sha256, summary, strengths, limitations, passes, observations and findings. Hash the JSON object with sorted keys, ordinary UTF-8, compact separators and no ASCII escaping. |
| Pass | One per R1, R2 and R3, with status completed, partial or not_run, scope and isolation separate, limited or not_run. Active passes record model and context. Distinct contexts cannot establish independence by themselves. |
| Observation | Unique id, role, anchor, observation, consequence, remedy, claim_ids, evidence_ids, visibility, verification, routes and checks |
| Canonical finding | Unique id and root, owner, kind, anchor, observation, consequence, remedy, recheck, claim_ids, evidence_ids, source_ids, assessment, severity, verification, visibility, checks, dissent and reassessment. One root per record and every finding names its source observations. |
| Check | gate, kind inspection or execution, status PASS, FAIL, NOT_RUN or NOT_APPLICABLE and reason. Completed execution includes receipt_sha256 and needs packet authority. |
| Revision | Freeze a new packet and bind its digest. Reuse canonical IDs for the same root, update anchor/claims/evidence, and set resolved, partially_resolved, open or not_reassessed. Keep the earlier ledger and per-revision mappings. |
| Disclosure | visibility author-facing or restricted. Restricted findings are never rendered. Supply author-facing summary, strengths and limitations with only approved text. A human must review free text for release. |

Assessment values are verified_within_scope, conditional, contradicted,
unsupported, ambiguous, not_verified and not_applicable. Severity is major,
minor or technical_note. Verification is observed_in_supplied_material,
evidence_backed_concern, formally_demonstrated or not_assessable. Finding
kinds are interpretation, inference, mathematical_defect, proof_gap,
reproducibility and reporting.

## Operator-verified Lean register

For formal status, R2 must provide scope_sha256 (the canonical JSON digest of
the corresponding claims sorted by claim ID) and witness_sha256. The
operator supplies a separate trusted register to the helper. It is not part
of a manuscript, first-pass return or synthesis record. Before supplying it,
the operator checks the execution and separate correspondence artifacts,
authenticates the run against its expected request, and confirms its match to
the frozen packet. A hash or a JSON claim of PASS alone is not a trust anchor.

The register contains schema_version=1 and entries indexed by finding_id.
Each entry binds packet_sha256, scope_sha256 and witness_sha256, with run_id,
command, lean_version, source_revision, operator, correspondence_assessor,
receipt_sha256 and correspondence_sha256. Record exit_code, fresh, checker,
axioms, replay and correspondence. For a formally demonstrated status the
three checks pass, the process succeeds, the witness is fresh for this scope,
and the separate assessor confirms correspondence. Replay either passes or
is not applicable under the recorded replay_policy_basis. Keep full receipts
and supporting logs with their approved evidence custodian.

If a form requires a proof gap, timeout or unverified counterexample to be
reported, leave its severity and critique in the record at the appropriate
evidence level. Keep the verify/inspect outputs and the source link separate
from the renderer. The script validates the trusted register's structure
and context binding. It does not run Lean, sign off evidence or make a remote
call. Never supply a register created by parsing an untrusted manuscript
or an unverified reviewer return.

## Validate or produce a local draft

From the skill directory:

    python scripts/review_records.py assets/example.packet.json assets/example.review.json
    python scripts/review_records.py assets/example.packet.json assets/example.review.json --render

Pass --trusted-lean PATH only from the independent operator lane.
The helper writes no input files, starts no reviews and performs no
submission. The human reviewer reads and signs off the single local draft.
