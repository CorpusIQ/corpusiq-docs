---
title: "dancorreia-swe Skills - Autonomous PR Workflow Setup"
description: "dancorreia-swe/skills: 4.5K combined installs across 13 indexed listings; autonomous PR-workflow skills for Claude Code and Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dancorreia-swe-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "codex", "pull requests"]
---

# dancorreia-swe Skills - Setup Guide

**Source:** [dancorreia-swe/skills](https://www.skills.sh/dancorreia-swe/skills) via skills.sh - 4.5K combined installs across 13 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [dancorreia-swe/skills](https://github.com/dancorreia-swe/skills), 3 stars, no LICENSE file, branch main, last pushed 2026-11-25, not archived. Thirteen skills are indexed; eleven live under skills/<name>/SKILL.md with agent-setup holding the shared config (models.yaml, autonomy.yaml) and the guard hooks.

**Category:** Autonomous PR workflow and review orchestration for Claude Code and Codex.

**Quality Tier:** 🟠 Community. 2 Fail cells (Snyk) across 8 sampled skills (coordinating-setup, agent-setup); the repo also ships no LICENSE file.

dancorreia-swe/skills is a personal skill set for agentic work done well: agents that take a ticket to a finished PR while the author is away, tuned for T3 Code, token efficiency, and mixing Claude and Codex providers in one run. The focused PR skills are adapted from Theo Browne's tstack (MIT, per licenses/tstack-MIT.txt).

The suite is organized as three head skills (full-send, full-stop, autopilot) that call focused skills (council, review-loop, babysit-pr, takeover, modernize, qa-sweep, leaving-pr-comments), plus an agent-setup skill that installs the shared config and guard hooks. There is no hub skill: each skill carries the rules it needs, and shared state lives in models.yaml and autonomy.yaml.

## Installation

```bash
npx skills add dancorreia-swe/skills -g -y   # install all, globally
npx skills update -g -y                      # update
```

Then ask the agent to set up the agent skills: the agent-setup skill picks the model tiers and autonomy policy, installs the guard hooks for Claude Code and Codex, and adds the global instructions, showing every change first. The babysit-pr skill's pr-wait helper needs python3 and an authenticated gh.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| coordinating | 375 | No counterpart in the current tree; the older coordinator skill that agent-setup replaces (it moves the hooks and instructions left behind). |
| coordinating-setup | 365 | No counterpart in the current tree; setup for the older coordinating skill, superseded by agent-setup. |
| modernize | 345 | Rebase an old PR and judge whether it should still exist. |
| leaving-pr-comments | 345 | Formats the comments an agent posts on GitHub on your behalf. |
| review-loop | 344 | Reviews a change with a second-family model in rounds until both agree, on a round budget with a findings ledger. |
| qa-sweep | 343 | Device and browser QA checks, plus staging sweeps that file defects as agent-ready issues. |
| takeover | 341 | Continues existing work (a PR, branch, thread, or autopilot run) as its new owner. |
| agent-setup | 340 | Installs, checks, or removes the model tiers, autonomy policy, guard hooks, and global instructions for Claude Code and Codex. |
| council | 337 | Runs one strong model per provider in parallel, looping until they agree, for risky reviews and lasting choices. |
| babysit-pr | 337 | Takes a PR through CI and review bots via watch_pull_request in T3 or pr-wait elsewhere. |
| autopilot | 337 | Runs a backlog or epic to done: sizing, one builder thread per ticket, short coordinator wakes, a heartbeat, and digests. |
| full-stop | 335 | One change or ticket to a PR ready for you to merge, stopping before the merge. |
| full-send | 335 | One change or ticket to a merged PR, nobody watching: prove, review, file, babysit, merge. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

The collection encodes a complete agentic PR loop as composable skills rather than one monolith, so a builder agent can route a change through prove, review, file, and merge without re-deriving the process each run. The review-loop and council skills give an agent a deterministic second-opinion step, which is the missing piece in most single-model workflows. The autonomy policy in agent-setup is the notable design choice: only production, money, secrets, destructive, and outward-facing actions reach the human, and everything else is decided with the most reversible default and logged as decided for you. The short-thread pattern (one thread per PR, a fresh context per helper, state in GitHub and a run card) is a concrete recipe for keeping context windows bounded on long-running tasks. The council skill, which puts one strong model per provider on the hard calls, is a clean pattern for upgrading decision quality without a committee. For a Hermes builder, the caveats are the Community tier status, two sampled skills carrying a Snyk Fail, and the missing LICENSE file.

## Usage

| You say | What happens |
|---|---|
| Take this ticket to a merged PR | full-send proves the change, runs review-loop or council, files the PR, babysits CI, and merges on evidence. |
| Take this change to a PR for me to review | full-stop runs the same flow but stops at a PR ready for you to merge. |
| Run this backlog while I am away | autopilot sizes the tickets, spawns one builder thread each, and wakes the coordinator with one-line results. |
| Give this PR a second opinion | review-loop runs a second-family reviewer in rounds until the two models agree, with a findings ledger. |
| Rebase this old PR | modernize rebases the PR and judges whether it should still exist. |
| Continue this handoff | takeover picks up the PR, branch, thread, or autopilot run from its run card as the new owner. |
| Sweep staging for defects | qa-sweep runs device and browser checks and files defects as agent-ready issues. |

## Verification

```bash
npx skills list | grep -E 'full-send|autopilot|agent-setup|review-loop'
curl -sL https://raw.githubusercontent.com/dancorreia-swe/skills/main/skills/agent-setup/SKILL.md | head -20
```

The agent-setup SKILL.md path resolves (HTTP 200), and the skills.sh source page resolves (HTTP 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| coordinating | Pass | Pass | Warn |
| coordinating-setup | Pass | Pass | Fail |
| modernize | Pass | Pass | Warn |
| leaving-pr-comments | Pass | Pass | Warn |
| review-loop | Pass | Pass | Warn |
| qa-sweep | Pass | Pass | Warn |
| takeover | Pass | Pass | Warn |
| agent-setup | Pass | Pass | Fail |

8 of 13 indexed listings sampled carry real verdicts.

## Limitations

- Snapshot data, verified 2026-12-10: 4,479 combined installs across 13 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-11-25. Counts drift over time.
- Two indexed listings (coordinating, coordinating-setup) have no counterpart in the current tree; they are the older coordinator skill that agent-setup replaces.
- The repo ships no top-level LICENSE file; the focused PR skills are adapted from Theo Browne's tstack under MIT (licenses/tstack-MIT.txt).
- coordinating-setup and agent-setup carry a Snyk Fail verdict in the sampled set; re-check before production use.
- The install index (13 listings) outruns the current tree (11 skill directories).
- Security verdicts are sampled on 8 of 13 listings; re-check the security pages on skills.sh before production use.

## Related

- [TStack - Agentic Coding Workflow Skills](/hermes/skills/catalog/tstack-setup)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with the -g -y flags to get all thirteen skills globally in one command.
- Run agent-setup first: it installs the model tiers, autonomy policy, and guard hooks before the other skills are useful.
- Treat full-send as the default end-to-end path and full-stop as the review-and-stop variant of the same flow.
- Keep babysit-pr on an authenticated gh with python3, or its pr-wait helper cannot watch CI.
- Review the autonomy policy after setup: what agent-setup marks as decided for you versus what still reaches you is the whole safety model.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
