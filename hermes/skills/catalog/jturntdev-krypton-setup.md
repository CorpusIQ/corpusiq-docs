---
title: "Krypton - Goal Planning and Proof Gate Skills"
description: "jturntdev/krypton: 0.2K combined installs across 3 listings; goal-based planning and proof gate for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jturntdev-krypton-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "goal planning", "proof gate", "coding agents"]
---

# Krypton - Setup Guide

**Source:** [jturntdev/krypton](https://www.skills.sh/jturntdev/krypton) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 130 stars, MIT license, `main` branch, last pushed 2026-07-24, three skills under `skills/` (krypton-planning, krypton-execution, krypton-vps-codex-app) plus a GitHub Action and goal-package templates, 44 files.
**Category:** Goal-based planning and proof gate for AI coding agents
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 7 Pass, 2 Warn, 0 Fail.

Krypton is a goal-based planning and proof gate for running Claude Code, Codex and other coding agents against production codebases. Its target failure mode is not bad syntax but the plausible wrong result: a feature that compiles while living on the wrong layer, inventing a second source of truth, skipping cutover or claiming success without proof from the real path.

The workflow forces the plan before the code: a truth owner, a contract boundary, a displaced path, a cutover decision, acceptance evidence and review gates. krypton-planning turns a request into a goal package (PLAN.md, GOAL.md, EVIDENCE.md), and krypton-execution keeps the approved plan on track during implementation. A beta krypton-vps-codex-app workflow guides setting up a Linux VPS as a Codex App SSH host, and a beta GitHub Action gates pull requests on goal-package evidence.

## Installation

Install every Krypton skill for a named agent, or run the interactive selector:

```bash
npx --yes skills add jturntdev/krypton --skill '*' --agent codex --copy -y
npx --yes skills add jturntdev/krypton --skill '*' --agent claude-code --copy -y
npx --yes skills add jturntdev/krypton
```

The README also documents a Claude Code plugin route (`/plugin marketplace add jturntdev/krypton` then `/plugin install krypton@krypton-dev`, invoked as `/krypton:krypton-planning`), a Codex repo marketplace route, and manual git-clone installs into `~/.claude/skills` or `~/.codex/skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| krypton-execution | 66 | Execute an approved Krypton plan without drifting from ownership, cutover or proof requirements. |
| krypton-planning | 64 | Turn a request into an outcome contract, architecture slice, task plan, evidence gate and goal handoff prompt. |
| krypton-vps-codex-app | 32 | Set up, harden or audit a Linux VPS as a Codex App SSH host with proof checks. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Agents create weeks of architectural debt in one enthusiastic session, and the damage is invisible until the codebase is a pile of current-looking alternatives. Krypton turns "build this" into an operational contract before the agent touches code, naming what is replaced, who owns the truth and what evidence proves the result. That is the difference between agent speed and agent speed you can trust on a production system.

For a Hermes agent, the two-stage shape maps cleanly onto a plan-then-execute loop: planning produces a durable handoff, and execution records proof from the real command, artifact, payload or browser state into EVIDENCE.md. The agent roles (explorer, plan-reviewer, reviewer, maintainer, verifier) give independent checks even when the harness lacks named agents.

## Usage

| You say | What happens |
|---|---|
| "Plan this refactor before writing code" | Loads krypton-planning and produces PLAN.md, GOAL.md and EVIDENCE.md. |
| "Execute my approved plan" | Loads krypton-execution and keeps ownership, cutover and evidence gates in force. |
| "Move my Codex work to a VPS" | Loads krypton-vps-codex-app and walks the SSH-host setup with consent checks. |
| "Gate my PRs on goal evidence" | Loads the GitHub Action and checks pull requests for the goal package. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jturntdev/krypton/main/skills/krypton-planning/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jturntdev/krypton/main/skills/krypton-execution/SKILL.md | head -8
```

After installing, run `./scripts/validate.sh` from the repo to check required files, skill metadata and plugin JSON.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| krypton-execution | Pass | Pass | Pass |
| krypton-planning | Pass | Pass | Pass |
| krypton-vps-codex-app | Warn | Pass | Warn |

The sample covers all three indexed listings, with 7 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells both land in krypton-vps-codex-app (Gen Agent Trust Hub and Snyk).

## Limitations

- Snapshot data, verified 2026-12-25: 162 combined installs across 3 indexed listings; 130 GitHub stars; MIT; last pushed 2026-07-24. Counts drift over time.
- The GitHub Action and the krypton-vps-codex-app workflow are marked beta; test them in a throwaway repo before production use.
- The krypton-vps-codex-app skill carries a Gen Agent Trust Hub Warn and a Snyk Warn, so review it before use.
- The workflow is built for the `/goals` pattern; if the harness lacks it, paste GOAL.md into a fresh session instead.
- This is a first public cut (v0.3.2), intentionally small, and the version policy reserves breaking changes for major releases.

## Related

- [BuilderIO Skills - Agent-Native Visual Planning Setup](/hermes/skills/catalog/builderio-skills-setup)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [GodMode - Engineering Discipline for Coding Agents Setup](/hermes/skills/catalog/noobygains-godmode-setup)
- [Vibium - Verification Layer for Coding Agents Setup](/hermes/skills/catalog/vibiumdev-vibium-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Plan before code: load krypton-planning and produce the goal package before the agent writes anything.
- Record acceptance evidence from the real route, not a claim; EVIDENCE.md is the proof.
- Test the GitHub Action against three cases (no goal package, docs-only, full package) in a throwaway repo.
- Pair krypton-execution with the plan so ownership, cutover and review gates stay in force.
- Treat the VPS setup as consent-based: ask before editing SSH config or bootstrapping tools.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
