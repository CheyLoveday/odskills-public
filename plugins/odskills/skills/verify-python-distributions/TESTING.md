# verify-python-distributions testing

## Fresh Codex replay

On 2 December 2026, a fresh local Codex chat selected and read this skill from `odskills@odskills-public` at `0.1.0-experimental.hfeb1e14b8202`. The synthetic case used `rill-receipts` 0.4.2 on macOS arm64. The input fixture Git revision was `e4b917049ea6e1f023adc44aa0d40b709bd87091`.

The chat read both verification runbooks. It checked metadata, wheel RECORD and the packaged resource. Each exact file installed in a separate CPython 3.12.3 venv, passed pip check, imported from its environment, returned 7 through the API and printed 13 through the CLI. A separate observer replayed those installs and checked that an invalid group exited 2.

The observed cell is macOS arm64 with a pure-Python wheel and a dependency-free fixture. Other interpreters, platforms and dependency cases remain outside this replay.

The portable fixture and full cross-skill record live in the canonical repository under `tests/fixtures/python-packaging/` and `docs/python-packaging-codex-pilot.md`.
