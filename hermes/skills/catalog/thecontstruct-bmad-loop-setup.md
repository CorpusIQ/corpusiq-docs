---
title: "BMad Loop - BMAD Dev Cycle Orchestrator Setup"
description: "thecontstruct/bmad-loop: 1.1K combined installs across 4 indexed listings; skills to automate the BMAD dev cycle orchestration loop."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thecontstruct-bmad-loop-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "orchestration", "dev workflow", "bmad"]
---

# BMad Loop - Setup Guide

**Source:** [thecontstruct/bmad-loop](https://www.skills.sh/thecontstruct/bmad-loop) via skills.sh - 1.1K combined installs across 4 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 0 stars, GitHub license NOASSERTION (the repo LICENSE and README state MIT), `main` branch, last pushed 2026-12-16, skills under `skills/<name>/SKILL.md` (4 skill directories), 397 files.
**Category:** Development workflow / agent orchestration (BMAD dev cycle)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 8 Pass, 2 Warn, 2 Fail.

bmad-loop is a deterministic orchestrator for the BMAD-METHOD implementation phase, driven by plain Python rather than an LLM control loop. It picks a story, launches a fresh coding-agent session inside a terminal multiplexer, verifies what the session left on disk, runs your tests and commits, then moves to the next story.

The skills are the four bundled BMAD module skills the orchestrator installs: bmad-loop-setup installs and configures the module, bmad-loop-sweep triages the deferred-work ledger, bmad-loop-resolve handles CRITICAL escalations interactively, and bmod-bmad-loop carries required metadata that is never invoked directly.

## Installation

The README installs the orchestrator itself, not the skills through skills.sh. The skills.sh listing command for this repo is:

```bash
npx skills add thecontstruct/bmad-loop
```

The README's own install flow uses uv and the upstream repo:

```bash
uv tool install "bmad-loop[tui] @ git+https://github.com/bmad-code-org/bmad-loop.git"
cd /path/to/your/bmad/project
bmad-loop init
bmad-loop validate
bmad-loop run
```

On a BMAD v7 project the README instead says to run `npx skills add bmad-code-org/bmad-loop`, then `/bmad setup bmad-loop` and `/bmad-loop-setup`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bmad-loop-sweep | 304 | Triage the deferred-work ledger: verify each open entry against the codebase and return a machine-readable partition. |
| bmad-loop-setup | 304 | Set up the BMAD Loop Skills module in a project when asked to install, configure or set up BMAD Loop Skills. |
| bmad-loop-resolve | 304 | Interactively disambiguate a CRITICAL escalation so a paused story can be re-driven. |
| bmod-bmad-loop | 158 | Required bmod metadata; never invoked directly. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

bmad-loop is a concrete answer to the hardest part of agentic development: running unattended coding agents against real repositories without losing track of what actually changed. Because the control loop is plain Python, story selection, retry budgets and completion checks are deterministic and debuggable instead of depending on model prose. The bundled skills define the contracts the orchestrator drives, so an agent that understands the skills understands where the loop will pause, defer or escalate. For a Hermes agent, the value is twofold: the skills teach the BMAD workflow, and the design itself is a reference for building deterministic orchestration around disposable, fresh-context coding sessions.

## Usage

| You say | What happens |
|---|---|
| "Install the bmad-loop module" | bmad-loop-setup configures the module, hooks and policy file for the project. |
| "Run a sweep of deferred work" | bmad-loop-sweep checks each open entry against the code and partitions it for build, skip or decision. |
| "Resolve this paused run" | bmad-loop-resolve opens an interactive session to disambiguate the frozen spec. |
| "Set up a BMAD v7 project" | The setup skill wires bmad-loop and the bmod-bmad-loop module record. |
| "Validate my project" | bmad-loop validate runs the preflight: config, board, git, multiplexer, CLI and hooks. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/thecontstruct/bmad-loop/main/skills/bmad-loop-setup/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/thecontstruct/bmad-loop/main/skills/bmad-loop-sweep/SKILL.md | head -20
```

After installing, confirm the four skill directories exist under `skills/` and read each SKILL.md frontmatter description.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bmad-loop-sweep | Pass | Pass | Fail |
| bmad-loop-setup | Pass | Pass | Fail |
| bmad-loop-resolve | Pass | Pass | Warn |
| bmod-bmad-loop | Pass | Pass | Warn |

All four sampled skills pass Gen Agent Trust Hub and Socket. Two carry a Snyk Fail (bmad-loop-sweep and bmad-loop-setup) and two a Snyk Warn (bmad-loop-resolve and bmod-bmad-loop). The orchestrator drives real coding agents that write and commit in your repository, so review the Snyk flags before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,070 combined installs across 4 indexed listings; 0 GitHub stars; GitHub license NOASSERTION (MIT per LICENSE); last pushed 2026-12-16. Counts drift over time.
- The repo is an early open beta with documented breaking changes in any pre-1.0 release.
- skills.sh indexes thecontstruct/bmad-loop while the README's install commands point at the upstream bmad-code-org/bmad-loop; the two names can diverge.
- GitHub reports NOASSERTION even though the LICENSE file and README state MIT; the BMad name and brand are trademarks not covered by that license.
- The orchestrator drives real coding agents that write and commit, so point it at work you can review and roll back.

## Related

- [5dive Skills - Knowledge Compile and Dev Loop Setup](/hermes/skills/catalog/5dive-skills-setup)
- [BMad Game Dev Studio - Game Development Skills Setup](/hermes/skills/catalog/bmad-code-org-bmad-module-game-dev-studio-setup)
- [Claude Software Skills - Coding Skills Collection Setup](/hermes/skills/catalog/claude-software-skills-setup)
- [Solidity Agent Kit - Solidity and DeFi Dev Skills Setup](/hermes/skills/catalog/0xlayerghost-solidity-agent-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run bmad-loop init first so the module installs its skills, hooks and policy file, then validate before the first run.
- Use `[scm] isolation = "worktree"` so each story runs on its own branch and keeps your main checkout clean.
- Pin a release tag rather than tracking main, since the project is pre-1.0 and breaks compatibility.
- bmod-bmad-loop is metadata only; never invoke it.
- Read the CHANGELOG before upgrading, since pre-1.0 releases break CLI flags, policy keys and on-disk state.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
