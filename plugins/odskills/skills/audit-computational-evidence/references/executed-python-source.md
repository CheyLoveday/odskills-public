# Bind a Python replay to the executed source

Use this check when a replay receipt claims that specific Python source
bytes produced the reported result. A source digest and exit status alone
leave that link open.

1. Identify the real entrypoint, interpreter mode, import and dispatch
   paths, selected inputs and the independently expected result. Determine
   whether the caller actually reached the selected module or installed
   distribution. Check for shadowing by a checkout, editable install,
   prebuilt module, generated input or alternate entrypoint.
2. Match the executed payload to the claimed identity. For a source-import
   replay, stage the reviewed bytes and required selected dependencies in
   a fresh cache-free directory and use a subprocess with controlled import
   resolution. Confirm where the module resolved and bind the exact staged
   bytes to the receipt. An installed release or a generated/native artifact
   requires evidence for that actual execution path. Preserve the original
   record and identify any path that remains unverified.
3. Use a known positive and an independently specified adverse result.
   Where timestamp bytecode caching applies, warm a cache for a tiny
   synthetic module and use a same-size source change with the original
   recorded modification time held fixed. Check the real replay path, then
   repeat on a fresh source-only import tree. The adverse run must fail
   without a successful receipt. Record the first actual disagreement and
   bind the command, executed module, source hashes and output or exit status.
4. Scope the conclusion to the exercised entrypoint and environment.
   If the executed artifact cannot be established, mark source identity
   incomplete even when the result agrees with an independent calculation.

Python's `-B` controls writes of import bytecode. The
`--check-hash-based-pycs` setting controls hash-based cache validation and
leaves timestamp-based caches governed by their own rules. Inspect the
actual cache and import mode. [Python 3.12 command-line options](https://docs.python.org/3.12/using/cmdline.html)
· [Cached bytecode invalidation](https://docs.python.org/3.12/reference/import.html#cached-bytecode-invalidation)
