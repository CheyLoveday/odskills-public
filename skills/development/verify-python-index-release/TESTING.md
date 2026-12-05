# verify-python-index-release testing

## Fresh Codex replay

On 2 December 2026, a fresh local Codex chat selected and read this skill from `odskills@odskills-public` at `0.1.0-experimental.hfeb1e14b8202`. The synthetic case used `rill-receipts` 0.4.2 on macOS arm64. The input fixture Git revision was `e4b917049ea6e1f023adc44aa0d40b709bd87091`.

The chat read the exact-version readback runbook. It matched the listing and recomputed both served file identities against the inventory recorded before upload. With the same listing in a disposable copy and the sdist absent, the reader exited 1 and recorded the release as unverified.

The fixture used local files. Live index, HTTP, redirect and timeout handling remain outside this case.

The portable fixture and full cross-skill record live in the canonical repository under `tests/fixtures/python-packaging/` and `docs/python-packaging-codex-pilot.md`.
