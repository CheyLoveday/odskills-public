# odskills

[![Zenodo DOI for odskills v0.1.0-alpha.6](https://zenodo.org/badge/DOI/10.5281/zenodo.24752987.svg)](https://doi.org/10.5281/zenodo.24752987)

Open, reusable agent skills for software development, mathematics, Lean and
scientific manuscript review, and skill engineering. Each skill is an experimental, portable `SKILL.md` package.
Browse the [catalogue](catalogue/skills.md) or open the
[released runbooks and templates](#released-runbooks-and-templates).
The [evaluation labels](CONTRIBUTING.md#evaluation-labels)
show which behavioral checks are recorded and where more testing is needed.
When a skill has a `TESTING.md`, open it alongside `SKILL.md` for the tested
revision, results and replay guidance.

The published catalogue is a reviewed subset of the private skill library.
See the [contributor guide](CONTRIBUTING.md) for how changes are tested and promoted.

| Area | Examples |
| --- | --- |
| Development | Plan work, debug, review changes, verify releases and diagnose bottlenecks. |
| Mathematics and Lean | [Plan or run a bounded mathematical attack](skills/mathematics/run-bounded-math-round/SKILL.md), find invariants, audit evidence, write proofs and diagnose checker cost. |
| Skill engineering | Author and test reusable skills. |

```mermaid
flowchart LR
    S["Published skills/"] --> C["Catalogue"]
    S --> P["Generated plugin package"]
    S --> T["Pinned project or handoff"]
```

## Mathematical pattern discovery

The [pattern discovery collection](collections/mathematical-pattern-discovery.yaml)
groups six independent workflows. Choose the one that produces the evidence you need.

| Find or explain | Skill |
| --- | --- |
| Factorisations, norms and square classes in exact expressions | [Discover algebraic identities](skills/mathematics/discover-algebraic-identities/SKILL.md) |
| Local words, missing configurations and recurrence candidates | [Discover motifs and recurrences](skills/mathematics/discover-motifs-and-recurrences/SKILL.md) |
| Conditions that cannot occur on one source | [Discover joint obstructions](skills/mathematics/discover-joint-obstructions/SKILL.md) |
| Conditional frequencies, selection effects and dependence | [Analyse density and dependence](skills/mathematics/analyse-density-and-dependence/SKILL.md) |
| Information needed to predict future legal operations | [Discover predictive states](skills/mathematics/discover-predictive-states/SKILL.md) |
| Witness graphs, topology and weighted finite ensembles | [Analyse finite structures](skills/mathematics/analyse-finite-structures/SKILL.md) |

## External upstream contributions

Choose the skill for the decision at hand. Start with an existing scoped
record when it already contains the evidence you need.

| Need | Skill |
| --- | --- |
| Find an open target and establish the receiving requirements | [Scope an upstream contribution](skills/development/scope-upstream-contribution/SKILL.md) |
| Qualify a concrete diff and its verification evidence | [Qualify an upstream contribution](skills/development/qualify-upstream-contribution/SKILL.md) |
| Prepare an authorised GitHub action or reconcile reviews, checks and landing | [Manage an upstream contribution](skills/development/manage-upstream-contribution/SKILL.md) |

[GitHub contribution collection](collections/github-contributions.yaml) · [Lean contribution collection](collections/lean-github-contributions.yaml) · [Evaluation cases](tests/upstream-contributions/README.md)

## Python packaging and release assurance

The six skills ship in
[v0.1.0-alpha.11](https://github.com/CheyLoveday/odskills-public/releases/tag/v0.1.0-alpha.11).
Each skill owns a separate packaging decision. The
[fresh-chat check](docs/python-packaging-activation.md) and
[earlier packaging pilot](docs/python-packaging-codex-pilot.md) show where the
workflows were exercised.

| Outcome | Skill |
| --- | --- |
| Define the installed interface, metadata and version source | [define-python-package-contract](skills/development/define-python-package-contract/SKILL.md) |
| Build a wheel and sdist and record the exact outputs | [build-python-distributions](skills/development/build-python-distributions/SKILL.md) |
| Verify archives and test the installed interfaces in clean environments | [verify-python-distributions](skills/development/verify-python-distributions/SKILL.md) |
| Bind verified bytes and evidence to a reusable candidate | [seal-python-release-candidate](skills/development/seal-python-release-candidate/SKILL.md) |
| Attempt an authorised upload of the approved files | [publish-python-distributions](skills/development/publish-python-distributions/SKILL.md) |
| Confirm the files served by an index against the expected bytes | [verify-python-index-release](skills/development/verify-python-index-release/SKILL.md) |

## Scientific manuscript review

[Review a scientific manuscript](skills/manuscript/review-scientific-manuscript/SKILL.md)
uses three internal passes for contribution, inference and reproducibility.
The [runbook and master prompt](skills/manuscript/review-scientific-manuscript/runbooks/scientific-manuscript-review.md)
produce one source-anchored author report and keep verification evidence
separate. The [record examples](skills/manuscript/review-scientific-manuscript/assets/records.md)
and [synthetic test scope](skills/manuscript/review-scientific-manuscript/TESTING.md)
ship with the skill.

## Released runbooks and templates

Each resource below ships inside its skill package in [v0.1.0-alpha.6](https://github.com/CheyLoveday/odskills-public/releases/tag/v0.1.0-alpha.6).

| Skill | Runbooks and templates |
| --- | --- |
| [Bounded mathematical research rounds][round-skill] | [Round brief][round-brief] |
| [Reframe a mathematical bottleneck][reframe-skill] | [Representation triage][reframe-triage] · [Finite-cover determinant budget][reframe-determinant] · [Incidence budgets and adverse controls][reframe-incidence] · [Map-first theorem closure][reframe-closure] |
| [Lamport-Plus][lamport-skill] | [Proof blueprint][lamport-proof] · [Research record][lamport-research] · [Claim ledger][lamport-ledger] · [Lean crosswalk][lamport-crosswalk] |
| [Discover Mathlib][mathlib-skill] | [Discovery ledger][mathlib-ledger] |
| [Plan development work][planning-skill] | [Task brief][planning-task] · [Development waves][planning-waves] · [Pull request brief][planning-pr] · [Review brief][planning-review] |
| [Prepare a development handover][handover-skill] | [Handover template][handover-template] |
| [Skill tester][tester-skill] | [Skill test case][tester-case] |

[round-skill]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/run-bounded-math-round/SKILL.md
[round-brief]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/run-bounded-math-round/assets/round-brief.md
[reframe-skill]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/reframe-mathematical-bottleneck/SKILL.md
[reframe-triage]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/reframe-mathematical-bottleneck/runbooks/representation-bottleneck-triage.md
[reframe-determinant]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/reframe-mathematical-bottleneck/runbooks/finite-cover-determinant-budget.md
[reframe-incidence]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/reframe-mathematical-bottleneck/runbooks/incidence-budget-and-adverse-controls.md
[reframe-closure]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/reframe-mathematical-bottleneck/runbooks/map-quantitative-theorem-closure.md
[lamport-skill]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/lamport-plus/SKILL.md
[lamport-proof]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/lamport-plus/assets/proof-template.md
[lamport-research]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/lamport-plus/assets/research-record.md
[lamport-ledger]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/lamport-plus/assets/claim-ledger.csv
[lamport-crosswalk]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/lamport-plus/assets/lean-crosswalk.md
[mathlib-skill]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/discover-mathlib/SKILL.md
[mathlib-ledger]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/mathematics/discover-mathlib/assets/discovery-ledger.md
[planning-skill]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/development/plan-development-work/SKILL.md
[planning-task]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/development/plan-development-work/assets/task.md
[planning-waves]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/development/plan-development-work/assets/waves.md
[planning-pr]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/development/plan-development-work/assets/pr.md
[planning-review]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/development/plan-development-work/assets/review.md
[handover-skill]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/development/prepare-development-handover/SKILL.md
[handover-template]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/development/prepare-development-handover/assets/handover.md
[tester-skill]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/skill-engineering/skill-tester/SKILL.md
[tester-case]: https://github.com/CheyLoveday/odskills-public/blob/v0.1.0-alpha.6/skills/skill-engineering/skill-tester/assets/test-case.md

## Use one pinned skill

Check out a reviewed commit or [release tag](https://github.com/CheyLoveday/odskills-public/releases).
For the full bundle, use the [plugin marketplace](docs/install.md#install-the-codex-plugin).
The [installation guide](docs/install.md) also covers the GitHub installer,
verification and rollback.
For an explicit handoff, including Open Math OS, give the agent that pin and the
path to the chosen `SKILL.md`. Make the entire skill folder readable in the task
workspace.

For Codex native discovery, start with an empty destination in the consuming
project. From the odskills checkout, copy one complete package and check its
bytes. This example selects `write-lean-proofs`.

```sh
source_package=skills/mathematics/write-lean-proofs
consumer_skills=/absolute/path/to/consumer/.agents/skills
destination="$consumer_skills/write-lean-proofs"
mkdir -p "$consumer_skills" &&
  mkdir "$destination" &&
  cp -R "$source_package/." "$destination/" &&
  python tools/verify_install.py --source "$source_package" --installed "$destination"
```

Start Codex in that project, look for the skill with `/skills`, and try one task
with a known outcome. Check which instructions were read and the result.
Record the pin and keep the previous verified package outside discovery paths
if you upgrade.

## Contribute

Edit the selected package under `skills/<domain>/<id>/`. See the
[contributor guide](CONTRIBUTING.md) and [agent instructions](AGENTS.md).
GitHub hosts the canonical source for these skills. ChatGPT directory
submission is parked.

[MIT licence](LICENSE) · [Notices](NOTICES.md) · [Support](SUPPORT.md) ·
[Privacy](PRIVACY.md) · [Terms](TERMS.md)
