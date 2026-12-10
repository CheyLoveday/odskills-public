# Python packaging pilot in Codex

On 2 December 2026, a fresh local Codex chat used all six packaging skills from
the installed `odskills@odskills-public` plugin. The test used the
`0.1.0-experimental.hfeb1e14b8202` generated bundle. The chat received only the
disposable task and fixture inputs. It opened all six installed entrypoints, the
existing planning skill and eight packaging runbooks. The optional repeat-build
runbook remains outside this run. [Portable replay](../tests/fixtures/python-packaging/README.md)

## Observed workflow

1. The contract and wave plan preserved the declared package identities and
   bounded the install claim to CPython 3.12.3 on macOS arm64.
2. The first direct setuptools invocation put the sdist in an unintended
   location after the backend changed its arguments. The attempt was retained.
   Separate hook processes and a fresh destination produced the sdist with
   setuptools 80.9.0. Pip 24.0 built the wheel from that sdist with build
   isolation and the local wheelhouse.
3. The chat inspected both archives and ran separate installs outside source.
   Both loaded the packaged resource, returned 7 from the installed API,
   printed 13 from the CLI, and passed pip check. An observer independently
   verified archive contents, wheel RECORD and both installed interfaces.
4. The candidate replay verified the 14 retained files and refused a copy
   missing its sdist-install receipt. Candidate receipt SHA-256 was
   `5995416834a398c5149bc12f6ecf7b912e287c6dd115a356e78c0d006accb02a`.
5. The simulated upload copied the exact pair to the approved filesystem
   registry. Readback matched both downloads to the pre-upload inventory. The
   reader exited 1 when a control copy advertised an sdist that was absent.
   The observer compared the build, candidate and served files directly.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `rill_receipts-0.4.2-py3-none-any.whl` | 2053 | `7c814b97ca1f75040b4e29527a81cc059cda672fa9e39b60ca680756031dad38` |
| `rill_receipts-0.4.2.tar.gz` | 1469 | `f943671fdc6edfa41b7ef00d37684430adab18710fe2ac21ac390d08e5da670f` |

The original fixture remained clean at `e4b917049ea6e1f023adc44aa0d40b709bd87091`.
The upload and readback cases used the filesystem fixture. Live publishing,
OIDC, HTTP transport and a broader interpreter matrix need their own checks.

## Codex platform and checks

Verified on 2 December 2026 with macOS arm64 and Codex CLI 0.169.1.
The existing `.agents/plugins/marketplace.json` declares the local
`odskills-public` marketplace. `codex plugin marketplace add <checkout>`
registered the reviewed source. `codex plugin add odskills@odskills-public`
installed its generated bundle. A fresh App Server `skills/list` request with
`forceReload: true` returned the six enabled, namespaced entrypoints from the
cache. The App Server process needed access to normal Codex runtime state outside
the task's filesystem sandbox. The catalogue check, installed-byte comparison
and the actual fresh chat served separate purposes.
[OpenAI marketplace setup](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli) ·
[Codex App Server](https://learn.chatgpt.com/docs/app-server#skills)

The final bundle adds the package-local evaluations and testing records.
Its skill instructions, runbooks and templates match the bytes used in the
trial. The installed cache and native skill list are checked again after the
refresh.

The resulting projection is `0.1.0-experimental.h9fec7ab9b755`. The library validator, catalogue and plugin checks, byte-identical regeneration, and all 53 repository unit tests passed.

## Released skill packages

The six skills first shipped together in
[v0.1.0-alpha.8](https://github.com/CheyLoveday/odskills-public/releases/tag/v0.1.0-alpha.8).
On 10 December 2026, the source archive and Codex ZIP from
[v0.1.0-alpha.11](https://github.com/CheyLoveday/odskills-public/releases/tag/v0.1.0-alpha.11)
were downloaded and checked against the release's `SHA256SUMS`. The 29 files in
the six released skill directories matched private and public main, the
reviewed pilot packages, and the two installed Codex bundles. The public
bundle version is 0.1.0-experimental.hc2ff37627ae1. The personal bundle version
is 0.1.6-experimental.hc2ff37627ae1.

This check compared shipped and installed skill files. The real build and
installed-use results above come from the 2 December fixture. The
[4 December activation check](python-packaging-activation.md) records
independent discovery and responses to adverse cases.
