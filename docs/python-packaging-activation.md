# Fresh-chat Python packaging check

On 4 December 2026, a fresh Codex chat was given six independent synthetic
Python packaging questions. The prompt specified the local
`odskills@odskills-public` marketplace and let Codex select each workflow.
The chat read all six corresponding entrypoints from the enabled
`0.1.0-experimental.h246b3c12c125` installation before answering.

| Workflow | Observed decision |
| --- | --- |
| Package contract | Preserved the distinct distribution, import, CLI and resource names. Left the unknown dynamic version unresolved. |
| Build | Selected an isolated wheel-from-sdist sequence and reported the failed wheel as an incomplete build. |
| Qualification | Kept artifact and interpreter cells separate. A successful install did not clear the failed installed schema probe. |
| Candidate custody | Rejected a replacement with the same length but a different digest. Bound independent replay to the original approved bytes and receipts. |
| Publication | Blocked a destination different from the approved staging index. Allowed a missing-file retry only after reconciling the timed-out attempt and rechecking approval. |
| Index readback | Reported a wrong digest as an integrity failure and a transient fetch error as unresolved. Restricted the follow-up to bounded read-only retries. |

The questions and answers were hypothetical. The check exercised workflow
selection and responses to adverse cases. The
[earlier pilot](python-packaging-codex-pilot.md) separately built and
installed a real fixture and used a local filesystem registry.
