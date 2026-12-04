# Fresh-chat Python packaging check

On 4 December 2026, a fresh Codex chat was given six independent synthetic
Python packaging questions. The prompt specified the local
`odskills@odskills-public` marketplace and let Codex select each workflow.
The chat read all six corresponding entrypoints from the enabled
`0.1.0-experimental.h246b3c12c125` installation before answering.

## Scenario audit

The links identify the skill and runbook files read from the installed bundle.
Letters such as `W` and `Z` stand for distinct full SHA-256 digests.

| Installed skill and runbook | Governing input | Decision | What can be handed off |
| --- | --- | --- | --- |
| 1. [define-python-package-contract][contract] · [package-setup.md][setup] | Users install `river-notes`, import `river_notes`, run `river-notes show` and load bundled `defaults.toml`. | Preserve all four interfaces. The dynamic version provider, resolved version and support targets remain open. | A draft contract with acceptance checks. For example, run the installed CLI outside the checkout and read `defaults.toml` through the package’s normal resource interface. |
| 2. [build-python-distributions][build] · [isolated-build.md][isolated] | Reviewed source, resolved version, approved isolated dependency source. One sdist and one pure-Python wheel are required. | Build the sdist, then build the wheel from the unpacked sdist. The simulated result is `sdist=complete, wheel=failed`. | The completed sdist and a failed-build receipt for diagnosis. Record source, commands, tool versions, dependency provenance, exit status, logs and each output’s filename, length and SHA-256, including partial files. |
| 3. [verify-python-distributions][qualify] · [archive-and-metadata.md][archives] · [clean-installs.md][installs] | Exact paths and trusted digests. Both formats must expose the CLI and schema on Python 3.11 and 3.12. | Static checks and both wheel installs pass. In a clean out-of-tree probe, the 3.12 wheel’s schema read fails. The release fails qualification. | A four-cell receipt with install, CLI and schema results. Both sdist cells pass. The wheel’s CLI results and its 3.11 schema result are unreported. |
| 4. [seal-python-release-candidate][seal] · [candidate-custody.md][custody] | The qualified wheel has digest `A`. A replacement at the same path and length has digest `B`. | Stop sealing. Recover and authenticate the original wheel, or qualify the replacement under a new candidate identity. | A mismatch record now. A clean handoff binds both files’ names, lengths and digests to source, build and qualification receipts. Recheck at sealing, then replay the retained files and receipt coverage against a separately trusted identity. |
| 5. [publish-python-distributions][publish] · [trusted-publishing.md][publisher] | Approval names TestPyPI, two exact files and one publisher. The configured workflow targets production PyPI. | Block the attempt. In the separate TestPyPI timeout case, readback confirms the exact wheel. | A blocked-attempt or reconciliation receipt. Only the sdist can be retried, after confirming its absence, its local identity, continuing TestPyPI authority for the named publisher and support for a single-file retry. |
| 6. [verify-python-index-release][readback] · [exact-version-readback.md][version] | The exact release lists both files. The trusted inventory expects a 100-byte wheel with digest `W` and a 140-byte sdist with digest `S`. | The downloaded wheel is 100 bytes with digest `Z`, an integrity failure. HTTP 503 leaves the sdist’s length and digest unknown. Release verification fails. | A per-file readback receipt with URLs, times, expected values and observed results. Retry the sdist read within a deadline. A later match still leaves the wheel conflict open. |

The questions and answers were hypothetical. The check exercised workflow
selection and responses to adverse cases. The
[earlier pilot][pilot] separately built and
installed a real fixture and used a local filesystem registry.

[contract]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/define-python-package-contract/SKILL.md
[setup]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/define-python-package-contract/runbooks/package-setup.md
[build]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/build-python-distributions/SKILL.md
[isolated]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/build-python-distributions/runbooks/isolated-build.md
[qualify]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/verify-python-distributions/SKILL.md
[archives]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/verify-python-distributions/runbooks/archive-and-metadata.md
[installs]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/verify-python-distributions/runbooks/clean-installs.md
[seal]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/seal-python-release-candidate/SKILL.md
[custody]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/seal-python-release-candidate/runbooks/candidate-custody.md
[publish]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/publish-python-distributions/SKILL.md
[publisher]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/publish-python-distributions/runbooks/trusted-publishing.md
[readback]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/verify-python-index-release/SKILL.md
[version]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/skills/development/verify-python-index-release/runbooks/exact-version-readback.md
[pilot]: https://github.com/CheyLoveday/odskills-public/blob/f7823aafe416a120c1127f276de8e47e9db3408c/docs/python-packaging-codex-pilot.md
