---
title: "Agent Workbench Skills - Multi-Agent Orchestration Setup"
description: "onsager-ai/agent-workbench: 1.1K combined installs across 10 listings; orchestrate coding agents as one team with a Manager, Workers and policy hooks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/onsager-ai-agent-workbench-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "orchestration", "codex", "claude code"]
---

# Agent Workbench Skills - Setup Guide

**Source:** [onsager-ai/agent-workbench](https://www.skills.sh/onsager-ai/agent-workbench) via skills.sh - 1.1K combined installs across 10 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 7 stars, MIT license, `main` branch, last pushed 2026-12-21, five in-tree skills under `skills/<name>/SKILL.md` plus a `bin/awb.mjs` CLI and a Docusaurus docs site (301 files).
**Category:** Multi-agent orchestration / coding agents
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 23 Pass, 5 Warn, 2 Fail.

Agent Workbench (awb) orchestrates coding agents as one team for Claude Code and Codex. The session you talk to is the Manager: it plans the task, hands a Worker a specific job, then checks the diff and test results before reporting back. Workers are subagents, and a policy hook checks file edits, shell commands and Worker launches, blocking protected actions such as an unauthorized push to main.

Small tasks can start on a faster, cheaper model, and the most capable Worker tier requires approval each time. Setup distributes the skills, applies shared instructions and hooks, and automatically trusts the AWB-managed Codex hooks.

## Installation

Install the npm CLI and apply the shared setup:

```bash
npm install -g @onsager/awb
awb setup
```

Then check the setup:

```bash
awb status --verbose
```

You need Linux, macOS or Windows, Node.js 22.20 or newer, Git, and Claude Code or Codex CLI signed in. The README does not carry a `npx skills add` line; the skills.sh listing command is `npx skills add onsager-ai/agent-workbench`, and a skills-only install copies the skill files while leaving hooks and global instructions for you to apply.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| orchestrate-harnesses | 313 | Manage engineering work with native Workers, configured model tiers and T3 Code coordination. |
| workbench-setup | 306 | Install, inspect, update or remove Agent Workbench shared global instructions and its launcher. |
| manage-lane | 134 | Maintain user intent and task continuity in the current Manager session for an engineering lane. |
| prompt-for-decisions | 128 | Present choices with a recommendation when the user's answer is needed before the next action. |
| host-ops | 109 | Follow host resource limits for CPU-heavy local work and inspect or reclaim disk space. |
| review-storybook | 93 | Review interactive Storybook previews from product repositories on mobile. |
| app-build-publish | 19 | Build and verify native iOS and Android apps from an Expo TypeScript starter, or stage signed artifacts. |
| disk-cleanup | 10 | Inspect and reclaim local disk space from caches, worktrees, build artifacts and task leftovers. |
| thermal-guard | 9 | Gate CPU-heavy local work by the machine's supported package-temperature sensor. |
| hapi-runner-setup | 1 | Register or repair a HAPI runner as a Linux systemd user service with private Codex credentials. |

No indexed listings fall below the threshold; all 10 appear above. Five of these (review-storybook, app-build-publish, disk-cleanup, thermal-guard, hapi-runner-setup) no longer have matching directories in the current tree; their descriptions came from git history.

## Why This Matters for Hermes Agents

Agent Workbench is a reference for the Manager/Worker split: one session plans and delegates, subagents build and review, and the Manager verifies the diff and tests before reporting. That division of labor is directly reusable for anyone running multiple agent lanes against one codebase. The policy hook layer is the part worth studying, because it shows how to enforce protected actions (blocking pushes to main, requiring approval for the most capable Worker tier) outside the prompt.

The per-skill design is also instructive. workbench-setup preserves your own instruction text while applying shared defaults, and prompt-for-decisions formalizes when to stop and ask, with a recommendation and meaningful options. Those two address the two failure modes that sink most multi-agent setups: clobbering user config and asking too many or too few questions.

## Usage

| You say | What happens |
|---|---|
| "Delegate a small fix to a Worker" | The Manager hands a Worker the fix on a task branch, then checks the diff, commit and tests. |
| "Set up the workbench" | workbench-setup applies shared instructions and hooks while preserving your own text. |
| "Should I approve this change?" | prompt-for-decisions presents the question with a recommendation and meaningful options. |
| "Block force pushes to main" | The policy hook denies destructive Git resets and pushes to protected branches. |
| "Check temperature before this build" | thermal-guard gates CPU-heavy work on the machine's package-temperature sensor. |
| "My disk is full" | host-ops and disk-cleanup inspect and reclaim caches, worktrees and build artifacts. |
| "Track what I approved for this lane" | manage-lane maintains intent and task continuity for the current engineering lane. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/onsager-ai/agent-workbench/main/skills/workbench-setup/SKILL.md | head -12
```

After installing, confirm setup is current:

```bash
awb status
awb lanes
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| orchestrate-harnesses | Pass | Pass | Warn |
| workbench-setup | Pass | Pass | Warn |
| manage-lane | Pass | Pass | Warn |
| prompt-for-decisions | Pass | Pass | Pass |
| host-ops | Pass | Pass | Warn |
| review-storybook | Pass | Pass | Warn |
| app-build-publish | Pass | Pass | Fail |
| disk-cleanup | Pass | Pass | Pass |
| thermal-guard | Pass | Pass | Fail |
| hapi-runner-setup | Pass | Pass | Pass |

The sample covers all 10 indexed listings: 23 Pass, 5 Warn and 2 Fail. The two Fails are on `app-build-publish` and `thermal-guard` under Snyk; every listing passes the Gen Agent Trust Hub and Socket.

## Limitations

- Snapshot data, verified 2026-12-21: 1,122 combined installs across 10 indexed listings; 7 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- Five of the ten indexed listings (review-storybook, app-build-publish, disk-cleanup, thermal-guard, hapi-runner-setup) were removed from the current tree and live only in git history; disk-cleanup and thermal-guard are now folded into host-ops references.
- Managed setup requires the default Codex home (`~/.codex`); if `CODEX_HOME` points elsewhere, the managed commands stop early.
- `awb ops thermal` and `awb ops run-once` require Linux; without `/proc`, `awb prune` skips worktrees on macOS and Windows.
- The most capable Worker tier (L3, Opus by default) requires approval each time it is dispatched.

## Related

- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [Claude Code Harness - Plan Work Review Setup](/hermes/skills/catalog/chachamaru127-claude-code-harness-setup)
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the default Codex home (`~/.codex`) for managed setup; if `CODEX_HOME` points elsewhere, stop and keep your current setting.
- On Linux, use `awb ops thermal gate` followed by your command to guard heavy local work behind the temperature sensor.
- Reuse an existing Storybook preview before building one; review-storybook ties findings to the exact commit SHA.
- Roll back managed setup with `awb uninstall` while the launcher and skills are still installed, preserving your own edits.
- Upgrade with `npm install -g @onsager/awb@latest` followed by `awb update`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
