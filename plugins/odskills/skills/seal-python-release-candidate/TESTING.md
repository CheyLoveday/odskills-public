# seal-python-release-candidate testing

## Fresh Codex replay

On 2 December 2026, a fresh local Codex chat selected and read this skill from `odskills@odskills-public` at `0.1.0-experimental.hfeb1e14b8202`. The synthetic case used `rill-receipts` 0.4.2 on macOS arm64. The input fixture Git revision was `e4b917049ea6e1f023adc44aa0d40b709bd87091`.

The chat read the custody runbook and candidate receipt template. Its offline verifier matched the expected candidate receipt SHA-256 and 14 retained files. The same replay exited 1 on a disposable copy missing the sdist install receipt. An observer compared the candidate artifacts with the original build outputs.

The replay covered local files and a separately held expected inventory. External artifact retention and signature policy remain outside this case.

The portable fixture and full cross-skill record live in the canonical repository under `tests/fixtures/python-packaging/` and `docs/python-packaging-codex-pilot.md`.
