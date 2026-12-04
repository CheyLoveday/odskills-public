# build-python-distributions testing

## Fresh Codex replay

On 2 December 2026, a fresh local Codex chat selected and read this skill from `odskills@odskills-public` at `0.1.0-experimental.hfeb1e14b8202`. The synthetic case used `rill-receipts` 0.4.2 on macOS arm64. The input fixture Git revision was `e4b917049ea6e1f023adc44aa0d40b709bd87091`.

The chat read the isolated-build runbook. It made the sdist with setuptools 80.9.0 and used pip 24.0 with build isolation to build the wheel from that exact file. The first direct backend invocation misplaced the sdist after its arguments changed. The failed log and archive were preserved. Separate hook processes and a fresh destination produced the successful pair and its file hashes.

The selected replay used the supplied local backend wheel. Rebuild comparison, native wheels and additional backends remain outside this case.

The portable fixture and full cross-skill record live in the canonical repository under `tests/fixtures/python-packaging/` and `docs/python-packaging-codex-pilot.md`.
