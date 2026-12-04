# publish-python-distributions testing

## Fresh Codex replay

On 2 December 2026, a fresh local Codex chat selected and read this skill from `odskills@odskills-public` at `0.1.0-experimental.hfeb1e14b8202`. The synthetic case used `rill-receipts` 0.4.2 on macOS arm64. The input fixture Git revision was `e4b917049ea6e1f023adc44aa0d40b709bd87091`.

The chat read the Trusted Publishing runbook and applied its artifact and target binding to the fixture's local upload mechanism. It copied exactly the two approved files and recorded the target, candidate identity and listing. A separate observer checked their byte lengths and hashes against the original build outputs.

The publisher was a local filesystem simulation. GitHub Actions, OIDC, live registry writes and partial-upload recovery remain outside this case.

The portable fixture and full cross-skill record live in the canonical repository under `tests/fixtures/python-packaging/` and `docs/python-packaging-codex-pilot.md`.
