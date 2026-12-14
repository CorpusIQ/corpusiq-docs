---
title: "Remit - Design Intent Verification Setup Guide"
description: "Setup guide for lvlup-sw/remit: 7.6K combined installs across 41 listings; resolve behavior choices before build and verify delivered revisions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lvlup-remit-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "design intent", "verification", "git workflow"]
---

# Remit - Design Intent Verification Setup Guide

**Source:** [lvlup-sw/remit](https://www.skills.sh/lvlup-sw/remit) via skills.sh - 7.6K combined installs across 41 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 19 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-12. Skills ship as authored sources under `content/<domain>/skills/<name>/SKILL.md`, copied to `skills/<name>/SKILL.md` and rendered under `rendered/skills/standard/<name>/SKILL.md`.

**Category:** Design intent verification

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 43 Pass, 6 Warn, 11 Fail.

lvlup-sw/remit verifies design intent before and after agents build. Coding agents pass CI while silently violating what you meant; Remit surfaces open behavioral choices before code is written, pins your answers into a versioned capsule, and verifies the delivered Git revision, including counterfactual probes that catch tests which cannot fail.

The 41 indexed listings span skill checks, reference validation, merge and worktree orchestration, and the ideate, synthesize, review and delegate phases of a build that must settle against its stated intent. The repo requires Node.js 20+ and installs through a signed installer that also offers the workflow plugin for Codex, Claude Code or both.

## Installation

Any agent via the skills CLI:

```bash
npx skills add lvlup-sw/remit
```

Or a single skill:

```bash
npx skills add lvlup-sw/remit --skill review
```

Remit also ships a native CLI installer (requires Node.js 20+):

```bash
curl -fsSL https://remit.lvlup.software/get-remit.sh | bash
```

On Windows PowerShell:

```powershell
irm https://remit.lvlup.software/get-remit.ps1 | iex
```

Pass `--cli-only` for the CLI alone, or run `remit plugin install --targets codex|claude-code` to add a host later. Verify with `remit --version` and `remit doctor`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xml-tags | 287 | XML tag checking for skill content |
| cleanup | 287 | Cleanup of generated skill content |
| debug | 286 | Debugging skill or workflow issues |
| body-too-long | 286 | Too-long body detection |
| wrong-name | 285 | Skill naming checks |
| valid-skill | 285 | Skill validity checks |
| shepherd | 285 | Shepherding a skill through authoring |
| refactor | 285 | Refactoring skills and content |
| orphan-reference | 285 | Orphan reference detection |
| no-negative-trigger | 285 | Negative trigger checks |
| merge-orchestrator | 285 | Merge orchestration across worktrees |
| git-worktrees | 285 | Git worktree management |
| dogfood | 285 | Dogfooding the suite on itself |
| broken-reference | 285 | Broken reference detection |
| oneshot | 260 | Single-shot run workflow |
| ideate | 260 | Ideation for open choices |
| synthesize | 259 | Synthesis into a versioned capsule |
| review | 259 | Review of delivered revisions |
| delegate | 259 | Delegation across agents |
| checkpoint | 259 | Resumable checkpoints |

The remaining 21 indexed listings range from 1 to 258 installs.

## Why This Matters for Hermes Agents

The failure Remit targets is silent: an agent writes tests that confirm its own guess, the build goes green, and the wrong behavior ships. Remit makes the open choices explicit before code is written, as concrete Option A / Option B trade-offs, then pins the answers into a versioned capsule so a later reviewer can see what was decided and why.

For operators, the payoff is that verification stops trusting a green run. After the build, Remit requires each test to fail on base, pass on head, and fail again when the expected output is perturbed, flagging tests that pass either way as cannot-fail. That turns the delivered Git revision into evidence rather than a claim.

The indexed listings extend the loop with checks and orchestration: skill and reference validation, merge and worktree orchestration, and resumable checkpoint and delegation workflows. A Hermes agent can pull the whole suite through the skills CLI, or run the native CLI and let its agents drive the skills while a person only makes the design calls.

## Usage

| You say | What happens |
|---|---|
| "Resolve this design before we build" | The suite surfaces open behavioral choices as Option A / Option B trade-offs and pins the answers into a versioned capsule. |
| "Check my skills for bad references" | broken-reference and orphan-reference detect references that do not resolve. |
| "Validate a skill before I publish it" | valid-skill and wrong-name check that a skill is well-formed and correctly named. |
| "Run this build in an isolated worktree" | git-worktrees sets up parallel worktrees and merge-orchestrator merges the results. |
| "Verify the delivered revision changed behavior" | The settle step runs counterfactual probes so tests that pass either way are flagged. |
| "Delegate this slice and pick it back up later" | delegate and checkpoint carry a task's intent and evidence across handoffs and resumable state. |
| "Generate a test campaign for this change" | test-campaign builds or improves the repository's native test suite for the stated correctness obligation. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/lvlup-sw/remit/main/skills/test-campaign/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xml-tags | Pass | Pass | Pass |
| cleanup | Pass | Pass | Fail |
| debug | Pass | Warn | Fail |
| body-too-long | Pass | Pass | Pass |
| wrong-name | Pass | Pass | Pass |
| valid-skill | Pass | Pass | Pass |
| shepherd | Warn | Pass | Fail |
| refactor | Pass | Pass | Fail |
| orphan-reference | Pass | Pass | Pass |
| no-negative-trigger | Pass | Pass | Pass |
| merge-orchestrator | Pass | Pass | Pass |
| git-worktrees | Pass | Warn | Fail |
| dogfood | Pass | Warn | Fail |
| broken-reference | Pass | Pass | Pass |
| oneshot | Pass | Pass | Fail |
| ideate | Pass | Warn | Fail |
| synthesize | Pass | Pass | Fail |
| review | Pass | Pass | Fail |
| delegate | Pass | Pass | Fail |
| checkpoint | Pass | Pass | Warn |

The sample covers 20 of 41 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 7,551 combined installs across 41 indexed listings; 19 GitHub stars; Apache-2.0; last pushed 2026-12-12. Counts drift over time.
- Security verdicts cover only 20 of 41 sampled listings; the other 21 are unverified by this snapshot. Eleven skills carry a Snyk Fail (cleanup, debug, shepherd, refactor, git-worktrees, dogfood, oneshot, ideate, synthesize, review, delegate); six carry a Warn: shepherd on Gen Agent Trust Hub, debug, git-worktrees, dogfood and ideate on Socket, and checkpoint on Snyk.
- Most listings carry no description in this snapshot beyond their names, so per-skill behavior should be read from each skill's own SKILL.md before relying on it.
- The repo is a younger project: 19 stars and a December 2026 push mean community signal is thin and the API surface is still moving.

## Related

- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [Odyssey4Me Agent Skills - Workspace and Git Suite Setup](/hermes/skills/catalog/odyssey4me-agent-skills-setup)
- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the signed CLI first and verify with remit --version and remit doctor before wiring skills into an agent.
- Point your agent at a design and let analyze-design and decompose ask only the open behavioral forks; approve once.
- Read each skill's SKILL.md before relying on it: most listings carry no description in this snapshot beyond their names.
- Use git-worktrees with merge-orchestrator for parallel builds that merge cleanly back.
- Re-check the security pages on skills.sh before production use: eleven sampled skills carry a Snyk Fail.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
