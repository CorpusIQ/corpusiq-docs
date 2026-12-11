---
title: "Worktrunk - Git Worktree Management Skill Setup"
description: "max-sixty/worktrunk: 7.2K combined installs; a Git worktree CLI skill suite for running AI agents in parallel."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/max-sixty-worktrunk-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "git worktree", "parallel agents", "cli"]
---

# Worktrunk - Setup Guide

**Source:** [max-sixty/worktrunk](https://www.skills.sh/max-sixty/worktrunk) via skills.sh - 7.2K combined installs across 4 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [max-sixty/worktrunk](https://github.com/max-sixty/worktrunk), 13,013 stars, Apache-2.0, branch main, last pushed 2026-12-11, not archived. Skills live under skills/worktrunk/SKILL.md and skills/wt-switch-create/SKILL.md, each with a references/ directory, plus mirrored copies under plugins/worktrunk/skills/.

**Category:** Developer tooling: Git worktree management for running many AI agents in parallel, with hooks, LLM commit messages, and merge workflows.

**Quality Tier:** 🟠 Community. All 4 listings sampled: worktrunk and wt-switch-create each carry a Snyk Fail, issue-triage a single Snyk Warn, and pr-review a Warn on all three engines; Apache-2.0 licensed and heavily starred.

Worktrunk is a Rust CLI that makes git worktrees as easy as branches, built for running AI agents in parallel so each one works in its own working directory without stepping on another's changes. The skills wrap the `wt` CLI: worktree creation and switching, listing with CI status and AI summaries, merge workflows, hooks, and LLM commit message generation. The catalog carries four listings, led by the core `worktrunk` skill and a `wt-switch-create` helper that launches a session straight into a fresh worktree.

For an operator running several parallel tasks in one repository, the value is isolation and speed. Instead of the multi-step `git worktree add` dance, Worktrunk collapses branch creation, worktree setup, and switching into one command, and its hooks automate the setup each agent needs when it lands. The skill keeps the agent pointed at the right worktree, config file, hook, and alias rather than improvising raw git commands.

## Installation

The README documents a Homebrew and a Cargo install for the CLI; the skill installs through skills.sh:

```bash
brew install worktrunk && wt config shell install
cargo install worktrunk && wt config shell install
npx skills add max-sixty/worktrunk
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| worktrunk | 5,692 | Guidance for the wt CLI: git worktree management, hooks, config, commit message generation, and troubleshooting. |
| wt-switch-create | 1,455 | Create a new worktree, optionally in another repo, and switch the session's working directory into it. |
| issue-triage | 11 | Issue triage workflow. |
| pr-review | 1 | Pull request review workflow. |

All 4 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Parallel agent workflows fail most often on shared state: two agents editing the same branch, or one agent's build artifacts clobbering another's. Git worktrees solve that by giving every agent its own working directory and branch, and Worktrunk makes that model as easy to use as switching branches. The skill matters because it routes the agent to the documented `wt` commands, hooks, and config instead of letting it improvise fragile git worktree invocations. For a builder scaling from one agent to five or ten at once, that is the difference between clean isolation and a pile of merge conflicts and duplicated setup steps. The hooks and LLM commit messages also remove two repetitive chores, so the agent spends its budget on the actual task rather than on boilerplate.

## Usage

| You say | What happens |
|---|---|
| Create a worktree for a new feature | Runs wt switch --create <branch> to create the branch and worktree and switch into it. |
| Launch three Claude agents in parallel | Runs wt switch -x claude -c <branch> for each, starting an agent in its own worktree. |
| Show me all my worktrees | Runs wt list with status, CI, and AI-generated summaries. |
| Merge this branch into main | Runs wt merge main to commit, rebase, merge, and clean up in one command. |
| Clean up after a merged PR | Runs wt remove to delete the worktree and branch. |
| Write a commit message from this diff | Uses the LLM commit message generation. |
| Automate setup when an agent lands | Configures post-start and post-merge hooks. |

## Verification

```bash
npx skills add max-sixty/worktrunk
curl -sL https://raw.githubusercontent.com/max-sixty/worktrunk/main/skills/worktrunk/SKILL.md | head -12
curl -sL https://raw.githubusercontent.com/max-sixty/worktrunk/main/skills/wt-switch-create/SKILL.md | head -12
```

The raw SKILL.md paths return 200 (probed 2026-12-11). After installing, confirm the skills appear under your agent's skills directory and that `wt list` reports your worktrees.

## Security

skills.sh verdicts for the 4 sampled listings (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| worktrunk | Pass | Pass | Fail |
| wt-switch-create | Pass | Pass | Fail |
| issue-triage | Pass | Pass | Warn |
| pr-review | Warn | Warn | Warn |

All 4 sampled listings carry real verdicts. worktrunk and wt-switch-create carry a Snyk Fail, issue-triage a Snyk Warn, and pr-review a Warn on all three engines.

## Limitations

- Snapshot data, verified December 11, 2026: 7,159 combined installs across 4 indexed listings; 13,013 GitHub stars; Apache-2.0; last pushed 2026-12-11. Counts drift over time.
- Two of four listings carry a Snyk Fail and one a Warn on all three engines; review the skills.sh security pages before production use.
- issue-triage and pr-review carry no description in the catalog beyond their names, so their exact scope is unverified.
- The README documents Homebrew and Cargo installs for the CLI but no skills.sh skill installer; the npx command in Installation is the standard skills.sh path.
- The skill assumes a git repository with multiple branches and worktrees; single-branch projects get little from it.

## Related

- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup/)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup/)
- [Dev Agent Skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup/)
- [Coding Agent Session Search (cass) - Setup Guide](/hermes/skills/catalog/coding-agent-session-search-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Launch each agent with wt switch -x claude -c <branch> followed by the task description, so it lands in its own worktree.
- Configure post-start hooks to install dependencies and start dev servers automatically per worktree.
- Run wt list --full before switching to see CI status and AI summaries per branch.
- Prefer wt merge main for the local squash, rebase, merge, and cleanup flow instead of hand-running git steps.
- Audit the two Snyk Fail verdicts on skills.sh before trusting worktrunk and wt-switch-create in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
