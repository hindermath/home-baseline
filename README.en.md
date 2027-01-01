# home-baseline

[Deutscher Einstieg](README.md) · [Getting started in English](docs/getting-started.en.md)

Home Baseline provides shared tools and rules for your workspace. Edit the
source in `home-baseline-source`. The files distributed to your home directory
support everyday work.

**New here?** Start with [the three levels and their roles](docs/getting-started.en.md).
Choose from seven projects with their own exercises. You can practise in an
existing project without creating another workspace.

[Find documentation by task](docs/README.en.md)

## Default setup

The [fifteen-preset matrix](scripts/config/spec-kit-constitution-governance-presets.json)
applies to Level 0 and registered Level 1 and 2 targets. Preset source
repositories are excluded. The profile with sixteen presets is optional for isolated tests.

## Previous deliveries

Model Routing Governance **0.2.6** and Autonomous Run Governance **0.4.10**:
this delivery updates the local preset integration and its validated normal
execution path. [Evidence and limits](docs/maintenance/model-routing-v026-installation.md).

[Publication status and improvements across all fourteen presets](docs/maintenance/preset-release-documentation-closeout-2026-10-24.md):
Follow-up for #342 and #343. Published packages, historical validation and new
documentation PRs are separate states. This source report starts no rollout.

[Stable fourteen-preset rollout: historical planning evidence](docs/maintenance/stable-preset-rollout-2026-10-24.md).
Its candidate state describes preparation; later delivery and sync evidence
is recorded in the related PR. This documentation task does not resume rollout.

[Assurance 0.1.5: package correction and Level-0 rollout](https://github.com/hindermath/home-baseline/blob/main/docs/maintenance/assurance-0.1.5-level0-2026-10-20.md).

[14 README-Patch-Releases / Fourteen README patch releases](docs/maintenance/preset-readme-patch-releases-2026-10-18.md).
Central release bindings are updated; installation, Home Runtime sync and community updates remain separate.

[Bounded installation rollout](docs/maintenance/preset-readme-patch-rollout-2026-10-18.md):
Level 0, TinyCalc, Show-CommandTui400 and absdd-image-sandbox only; Home Runtime follows Level-0 delivery. Community updates remain separate.

[Deutsche Fassung](README.md)

`home-baseline` is the versioned Level 0 source for a secure, cross-platform,
AI-agent-assisted development workspace. It manages shared scripts, governance,
Spec Kit presets, documentation rules, and learning material. No prior Spec Kit
experience is required to start here.

## Level 0 preset versions

The [default profile](scripts/config/spec-kit-constitution-governance-presets.json) sets the target for new installations. Existing repositories require their own rollout. Check the [release sources](docs/maintenance/preset-source-lock.json) and [installed files](docs/maintenance/preset-installed-lock.json) separately.

| Preset | Version | Priority |
|---|---|---:|
| `constitution-governance` | v0.2.2 | 5 |
| `security-governance` | v0.7.7 | 10 |
| `secure-development-assurance-governance` | v0.1.13 | 15 |
| `architecture-governance` | v0.6.8 | 20 |
| `isaqb-architecture-governance` | v0.2.7 | 30 |
| `a11y-governance` | v0.4.10 | 40 |
| `cross-platform-governance` | v0.2.9 | 50 |
| `agent-parity-governance` | v0.6.1 | 60 |
| `model-routing-governance` | v0.3.2 | 61 |
| `intake-authoring-governance` | v0.3.17 | 64 |
| `intake-review-governance` | v0.2.12 | 65 |
| `intake-sequencing-governance` | v0.4.1 | 66 |
| `autonomous-run-governance` | v0.7.1 | 70 |
| `parallel-autonomous-run-governance` | v0.5.1 | 80 |
| `project-statistics-governance` | v0.1.8 | 90 |

The [optional 16-preset profile](docs/man/install-spec-kit-governance-presets.1.md#pilot-16) adds Security Scan Governance v0.2.1 at priority 16 in an isolated test copy. The default stays at 15. Three commands handle approved evidence. Installation starts no external checks.

Local projects without a remote require explicit registration for constitution checks. Local worker series retain one worktree and verify each handoff. Run statistics are optional. A role assignment alone does not demonstrate model access.

### Earlier package references

[Archive compatibility and verified 0.3.14 binding](docs/maintenance/intake-authoring-v0314-rollout-2026-11-13.md).
Historical Authoring rollout: [bounded v0.3.7 delivery](docs/maintenance/intake-authoring-v037-rollout.md).
Publication does not establish installation in any particular consumer.
[New packages and bounded rollout](docs/maintenance/preset-documentation-rollout-2026-10-24.md): Level 0, Home Runtime and the three named pilots only; no wider fleet or community submission.

Historical bounded rollout: [Security 0.7.1, Architecture 0.6.2 and Sequencing 0.2.8](docs/maintenance/preset-patches-bounded-2026-10-10.md).
[Package bindings, pilots and remaining steps](docs/maintenance/coordinated-governance-oct03.md).
Installation does not start product implementation.

[Annual review and staged delivery](docs/maintenance/governance-review-and-rollout.md):
central baseline/Home Runtime, two named pilots, remaining public Level-2 repositories
only after a separate request, remaining fleet after another request.

## Spec Kit runs in repositories and local field tests

<!-- public-speckit-runs:begin -->
<div lang="en">

Public data as of: 2026-12-07T12:39:02Z; private: 2026-12-07T12:27:25Z · [Method and evidence boundaries](https://github.com/hindermath/home-baseline/blob/main/docs/spec-kit-runs/README.md)

<table aria-label="Spec Kit runs and repository estimates" lang="en">
<caption>Spec Kit runs and repository estimates</caption>
<thead>
<tr>
<th scope="col">Level</th>
<th scope="col">Public GitHub repository / group</th>
<th scope="col">Started</th>
<th scope="col">Executed</th>
<th scope="col">Completion evidenced</th>
<th scope="col">Manual</th>
<th scope="col">Autonomous serial</th>
<th scope="col">Autonomous parallel</th>
<th scope="col">Mixed</th>
<th scope="col">Not clearly evidenced</th>
<th scope="col">Acceleration factor (repository estimate)</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<th scope="row"><a href="https://github.com/hindermath/home-baseline">home-baseline</a></th>
<td align="right">30</td>
<td align="right">30</td>
<td align="right">29</td>
<td align="right">0</td>
<td align="right">23</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">7</td>
<td align="right">66.8&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/cc65">cc65</a></th>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">73.7&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/tvision">tvision</a></th>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">89.5&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/agent-operations-cockpit">agent-operations-cockpit</a></th>
<td align="right">5</td>
<td align="right">5</td>
<td align="right">5</td>
<td align="right">1</td>
<td align="right">4</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">162.9&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/InventarWorkerService">InventarWorkerService</a></th>
<td align="right">2</td>
<td align="right">2</td>
<td align="right">2</td>
<td align="right">0</td>
<td align="right">1</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">1</td>
<td align="right">31.5&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/TinyCalc">TinyCalc</a></th>
<td align="right">7</td>
<td align="right">6</td>
<td align="right">6</td>
<td align="right">0</td>
<td align="right">1</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">5</td>
<td align="right">50.6&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/TinyPl0">TinyPl0</a></th>
<td align="right">6</td>
<td align="right">6</td>
<td align="right">6</td>
<td align="right">0</td>
<td align="right">4</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">2</td>
<td align="right">38.6&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/TuiVision">TuiVision</a></th>
<td align="right">47</td>
<td align="right">47</td>
<td align="right">47</td>
<td align="right">0</td>
<td align="right">20</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">27</td>
<td align="right">91.6&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/absdd-image-sandbox">absdd-image-sandbox</a></th>
<td align="right">4</td>
<td align="right">4</td>
<td align="right">3</td>
<td align="right">0</td>
<td align="right">2</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">2</td>
<td align="right">71.4&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/Show-CommandTui400">Show-CommandTui400</a></th>
<td align="right">2</td>
<td align="right">2</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">2</td>
<td align="right">148.2&#215;</td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>Public level-2 repositories total</strong></th>
<td align="right"><strong>73</strong></td>
<td align="right"><strong>72</strong></td>
<td align="right"><strong>69</strong></td>
<td align="right"><strong>1</strong></td>
<td align="right"><strong>32</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>39</strong></td>
<td align="right"><strong>69.9&#215;</strong></td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>Public level-0/2 repositories total</strong></th>
<td align="right"><strong>103</strong></td>
<td align="right"><strong>102</strong></td>
<td align="right"><strong>98</strong></td>
<td align="right"><strong>1</strong></td>
<td align="right"><strong>55</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>46</strong></td>
<td align="right"><strong>69.4&#215;</strong></td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>Private GitHub repositories total</strong></th>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>68.7&#215; (34/112 Repos)</strong></td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>All included repositories total</strong></th>
<td align="right"><strong>127</strong></td>
<td align="right"><strong>126</strong></td>
<td align="right"><strong>98</strong></td>
<td align="right"><strong>1</strong></td>
<td align="right"><strong>55</strong></td>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>46</strong></td>
<td align="right"><strong>69.1&#215; (44/122 Repos)</strong></td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>Local field tests (2026-12-27)</strong></th>
<td align="right"><strong>12</strong></td>
<td align="right"><strong>12</strong></td>
<td align="right"><strong>12</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>12</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right">N/A</td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>All feature runs total</strong></th>
<td align="right"><strong>139</strong></td>
<td align="right"><strong>138</strong></td>
<td align="right"><strong>110</strong></td>
<td align="right"><strong>1</strong></td>
<td align="right"><strong>67</strong></td>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>46</strong></td>
<td align="right">N/A</td>
</tr>
</tbody>
</table>

Field tests count once per feature. The acceleration factor applies only to repository rows.

Execution modes partition Executed only. Unreviewed private candidates: 0; excluded from counts.

Repository estimate against 80 text lines/workday; × denotes a factor. Entire text stock and Git active days, including imported content and repositories without Spec Kit runs; not measured AI time savings. Totals are weighted by repository active days; N/M indicates partial coverage.
Statistics source dates, public: 2026-11-23 to 2026-12-07; private: 2026-11-14 to 2026-12-07. Existing values retain their source dates; [calculation evidence and gaps](https://github.com/hindermath/home-baseline/blob/main/docs/spec-kit-runs/README.md).

</div>
<!-- public-speckit-runs:end -->

## Start safely

Use the permanent `~/home-baseline-source` checkout for changes, commits, pull
requests, and pushes. The home directory `~/` contains only the selected
**Home Runtime**, meaning operational copies and machine-local state. It is not
a second Level 0 source.

Preview a writing maintenance run first:

```bash
# macOS or Linux: inspect and preview planned changes
bash scripts/maintain-agentic-workspace.sh --dry-run
```

```powershell
# Windows with PowerShell 7: inspect and preview planned changes
pwsh -NoProfile -File scripts/maintain-agentic-workspace.ps1 -WhatIf
```

The preview may perform safe remote reads, but it does not modify working files.
Review the text-oriented result and its exact next action before authorizing a
real run.

## Choose your reader path

| You want to ... | Entry | Next action |
|---|---|---|
| learn or get started | [Learning path](docs/learning-units/START-HERE-FUER-LERNENDE.md) | choose occupation, training year, and first unit |
| maintain the workspace day to day | [Maintenance](docs/maintenance/README.en.md) | select the platform and run a preview |
| work as a maintainer or AI agent | [Source and Home Runtime](docs/architecture/source-and-home-runtime.en.md) | identify the canonical edit location and sync need |
| audit or troubleshoot | [Audit and troubleshooting](docs/troubleshooting/README.en.md) | identify the head, evidence, and proof boundary |

The detailed
[efficiency guide](docs/maintenance/agentic-workspace-efficiency-guide.en.md)
connects these four reader paths with safe commands, evidence, and clear stop
boundaries.

## Local model routing for AI agents

**Model routing** maps a stable work role such as `frontier-reasoning` or
`fast-mechanical` to a model that the locally installed agent harness actually
provides. Spec Kit artefacts therefore name roles, not short-lived model IDs.

The default profile includes `model-routing-governance`. This preset at priority `61` discovers local
harness capabilities, for example through Codex or Antigravity. It publishes no
model inventory and handles no credentials. The concrete choice remains in a
`machineLocal` configuration on each computer. Unknown or ambiguous mappings
are blocked and never guessed.

```bash
# Read only: inspect harness capabilities and the local binding
bash scripts/resolve-model-routing.sh -Action Status -Harness Codex \
  -RoutingRoot .specify/presets
```

```powershell
# Explicit local refresh; no repository file is changed
pwsh -NoProfile -File scripts/resolve-model-routing.ps1 `
  -Action Refresh -Harness Codex -RoutingRoot .specify/presets
```

In JSON, `accessEvidence.profile` reports profile status and `roleBinding`
reports role alignment. Even for `Aligned`, `authentication` and `modelAccess`
remain `NotChecked`. A live model request requires separate permission and may
consume quota.

The one-command maintenance run performs only the read-only status check after
toolchain maintenance. Refresh requires current local authority. Autonomous
presets may change models only at validated phase boundaries in a new process.
This grants neither delivery nor provider authority.

The new storage stage follows: `Safe` inventories and reclaims verified
Level-2 build outputs and selected caches; pressure mode applies below 15
percent free space. `Deep` requires a separate confirmation for an update run,
while `scripts-only` selects `None`. Curated non-MSL adapters preserve the
justifications and build evidence of `cc65` and `tvision`; container volumes
always remain untouched. See the
[maintenance portal](docs/maintenance/README.en.md#storage-cleanup).

The complete [documentation portal](docs/README.en.md) organizes every topic
and canonical source. The [script reference](docs/scripts/reference.md) lists
available commands, platforms, and safe inspection modes.

### Preview the Stage B fleet rollout safely

Stage B rolls the accepted CI budget governance out serially across the
authorized fleet. The first action remains read-only:

```bash
bash scripts/maintain-agentic-workspace.sh --stage-b-action preflight --dry-run
```

```powershell
pwsh -NoProfile -File scripts/maintain-agentic-workspace.ps1 -StageBAction Preflight -WhatIf
```

A real `Deliver` or `Resume` run needs current `MergeAndSync` authority and
stops before the next repository on the first non-recoverable error. The
[quickstart](specs/030-stage-b-rollout/quickstart.md) and
[manpage](docs/man/maintain-agentic-workspace.1.md#stage-b-flottenrollout-stage-b-fleet-rollout)
explain evidence, exit codes, the review/bypass boundary, and the separate G4
follow-up.

## Prerequisites

- Git and a personal or institutional Git repository;
- PowerShell 7 on Windows and Bash on macOS/Linux;
- `gh` for GitHub or `glab` for GitLab only when you use that platform;
- Python 3 and `pwsh` for the complete governance checks;
- an approved sandbox for agentic work on Secure Trader systems.

Detailed installation guidance is available in
[Getting started](docs/getting-started.en.md). GitHub is one supported profile,
not a universal learner prerequisite.

## Security and accessibility boundaries

- `Programmierung #include<everyone>` applies to documentation, CLI, and UI.
- User-facing content follows German first, English second, CEFR B2, and
  applicable WCAG 2.2 AA criteria.
- Secrets, production data, and personal absolute paths do not belong in commits
  or publishable evidence.
- Agentic work on Secure Trader systems runs container-first in an approved
  sandbox.
- Maintenance scripts do not commit, push, or merge in target repositories.
- Stage B may write only under an explicit current delivery authority and its
  hash-bound ExternalWriteGate; preview remains read-only.
- Remote or administrative authority requires an explicit current grant.

See the [security documentation](docs/security/README.md),
[maintenance TUI accessibility](docs/accessibility/maintenance-tui.md), and
[documentation governance](docs/documentation-governance.md).

## Source, runtime, and local state

Three distribution classes prevent confusion between source, operational copy,
and private machine data:

- `homeRuntime`: changed canonically in Level 0 and then synchronized to `~/`
  through the manifest;
- `sourceOnly`: read directly from `~/home-baseline-source` and requires no Home
  sync;
- `machineLocal`: remains on the machine and receives no implicit remote
  authority.

The complete owner, sync-trigger, and container model is documented in
[Source and Home Runtime](docs/architecture/source-and-home-runtime.en.md).
Concrete runtime membership is derived from
[`scripts/config/home-sync-manifest.json`](scripts/config/home-sync-manifest.json).

## Contributing changes

1. Read `AGENTS.md` and the Constitution.
2. Work on a current `codex/` or numbered feature branch.
3. Use the affected script's safe inspection mode before making changes.
4. Record exactly one Documentation Impact decision.
5. Run affected tests, links, language-partner, accessibility, and security checks.
6. Open a pull request against the canonical default branch.

More detail is available in the
[maintainer and agent path](docs/architecture/source-and-home-runtime.en.md#maintainers-and-ai-agents)
and the [repository guidelines](AGENTS.md).

<!-- BEGIN spec-kit-diagrams-completion -->
## Diagrams and outcome reports

[Mermaid and completion-report rules](docs/spec-kit-diagrams-and-completion-reports.md)
explain accessible diagrams for new requirements intakes and complete, evidence-based
reports after Spec Kit feature runs. The shared rule and report template are bilingual.
<!-- END spec-kit-diagrams-completion -->
Statistics pilot: [installation status and boundaries](docs/maintenance/project-statistics-installation-v010.md).
Statistics rollout: [six-repository closeout and evidence](docs/maintenance/project-statistics-rollout-closeout-v010.md).
