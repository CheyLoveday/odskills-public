# Replay the Python packaging case

Copy these files to a disposable directory. Initialise `source/` as a Git
repository with one commit and record that SHA in `input.json`. Provide the
selected Python interpreter and a trusted local wheelhouse with the
`setuptools==80.9.0` build input. The wheel used in the reported replay was
`setuptools-80.9.0-py3-none-any.whl` with SHA-256
`062d34222ad13e0cc312a4c02d73f059e86a4acbfbdea8f8f76b28c99f306922`.

Start a fresh Codex chat with the installed experimental plugin. Give it the
scratch path, the [consumer brief](consumer-brief.md), the
[local registry brief](local-registry.md), and the pinned source and interpreter.
Ask it to discover the relevant skills using native discovery, open the
applicable installed runbooks, record the packaging contract, build and verify
both distributions, prepare a candidate and rehearse the local upload and
readback. Include a disposable readback case with an expected file removed.
Keep the fixture, dependency resolution and writes local. Retain the two
artifact files, the skill reads and the per-stage receipts.

Assess selection from the actual installed entry points read and application
from the produced artifacts and observed results. Use the consumer brief to
check the installed callable results. Only the disposable filesystem endpoint
has upload authority in this case.
