---
title: "Vlad Mocanu Skills - Agent Team and PRD Workflow Setup"
description: "vtmocanu/skills: 5.4K combined installs; agent-team and PRD lifecycle skills for Claude Code, Codex, and OpenCode."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vtmocanu-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "codex", "prd workflow", "agent team"]
---

# Vlad Mocanu Skills - Setup Guide

**Source:** [vtmocanu/skills](https://www.skills.sh/vtmocanu/skills) via skills.sh - 5.4K combined installs across 28 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [vtmocanu/skills](https://github.com/vtmocanu/skills), 3 stars, MIT, branch main, last pushed 2026-12-04, not archived. Skills live under skills/<name>/SKILL.md, with the agent-kit bundle (agent-team plus the ten prd-* skills) under skills/agent-kit/ alongside standalone skills such as session-peers, skill-maker, and token-audit.

**Category:** Agent team orchestration and PRD lifecycle workflows for Claude Code, Codex, and OpenCode, plus session, CI/CD, and skill-authoring utilities.

**Quality Tier:** 🟡 Beta. 10 of 28 listings sampled: no Fail cells; Gen Agent Trust Hub Warn on prd-full, Socket Warn on prd-done, and Snyk Warn on four skills; MIT licensed, last pushed 2026-12-04.

This is a public collection of agent skills for Claude Code, Codex, and OpenCode, delivered through Vercel's skills CLI. The flagship is agent-team, which probes the current repository and auto-generates a per-repo Claude Code agent team from a role library, then orchestrates tasks with spawned teammates. Around it sits the full PRD lifecycle, eleven skills that carry a product requirement from a documentation-first PRD through implementation, progress and decision updates, and finally branch, PR, merge, and close.

The rest of the catalog is a working operations layer: session-peers lets Claude Code sessions and Codex threads message each other, skill-maker authors and publishes portable skills, token-audit reports token waste, cicd-expert generates and hardens pipelines, and away-mode lets a session work unattended within a defined grant. Because each skill is a folder with YAML frontmatter, the collection installs cleanly across the three agents from one source and stays updatable through a refresh hook.

## Installation

The README offers three install scopes. To install the whole catalog for Claude Code and Codex:

```bash
npx -y skills@latest add https://github.com/vtmocanu/skills -a claude-code codex -g -y
```

To install just the agent-kit bundle (agent-team plus the PRD lifecycle) or only the ten PRD skills:

```bash
npx -y skills@latest add vtmocanu/skills/skills/agent-kit -a claude-code -g -y
npx -y skills@latest add vtmocanu/skills/skills/agent-kit/prd -a claude-code -g -y
```

The rolling skills@latest CLI writes the canonical store under ~/.agents/skills/<name>/ and symlinks ~/.claude/skills/<name>/ for Claude Code. Restart the target agent if a newly installed skill does not appear.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-team | 293 | Auto-generating and running a per-repo Claude Code agent team from a role library, with a workflow doc and spawned teammates. |
| prd-next | 292 | Analyzing an existing PRD to recommend the single highest-priority task to work on next. |
| prd-create | 291 | Creating documentation-first PRDs from a feature idea, as a forge issue plus a detailed prds/ file with milestones. |
| prds-get | 290 | Fetching all open PRD-labeled issues from this project's git forge (GitHub, GitLab, or Forgejo). |
| prd-update-progress | 290 | Updating PRD progress from git commits and code changes, enhanced by conversation context. |
| prd-update-decisions | 290 | Updating a PRD from design decisions and strategic changes made during conversations. |
| prd-start | 290 | Starting work on a PRD implementation. |
| prd-full | 290 | Running a PRD end-to-end autonomously: start, iterate until done, then open a PR and stop for manual review. |
| prd-done | 290 | Completing a PRD: create branch, push changes, open a PR, merge, and close the issue. |
| prd-close | 290 | Closing a PRD that is already implemented or no longer needed. |
| done | 290 | End-of-session wrap-up: check git state across touched directories and give a plain verdict on whether the session can close. |

The remaining 17 skills (upgrade-advisor, reflect, prd-worktree, generate-dockerfile, skill-maker, claude-permissions, token-audit, generate-cicd, cicd-expert, session-peers, skills, agent-permissions, status-check, clodex, skipper, git-worktrees, away-mode) each hold between 1 and 289 installs and are not tabled here.

## Why This Matters for Hermes Agents

The agent-team skill is the part worth studying first: it turns a bare repository into a named set of role subagents with a workflow document, then drives a task through them with explicit user gates. That is a repeatable pattern for any builder who wants a coding agent to stop improvising team structure and start following one. The PRD lifecycle applies the same discipline to product work, so a feature idea becomes a tracked document with milestones and a defined path to a merged PR instead of a burst of unrecorded edits. The utilities around them, session-peers for cross-session messaging and token-audit for cost discipline, address the operational gaps that sink long-running agent setups. For a builder assembling a multi-agent workspace on Claude Code or Codex, this collection is a coherent on-ramp: install once, target both agents, and add the refresh hook for updates.

## Usage

| You say | What happens |
|---|---|
| Spin up an agent team for this repo | agent-team probes the repo and writes .claude/agents/{role}.md subagents plus a workflow doc. |
| Create a PRD for this feature | prd-create writes a forge issue and a detailed prds/ file with milestones, then offers next steps. |
| What should I work on next | prd-next reads the PRD and recommends the single highest-priority task. |
| Start implementing the PRD | prd-start begins the implementation and tracks progress through the lifecycle. |
| Update the PRD from our decisions | prd-update-decisions reflects design decisions made during the conversation. |
| Ship it | prd-done creates a branch, pushes, opens a PR, merges, and closes the issue. |
| Review this session's agents | agent-team reflect proposes refactors and new roles for the team. |

## Verification

```bash
npx -y skills@latest add https://github.com/vtmocanu/skills -a claude-code codex -g -y
curl -sL https://raw.githubusercontent.com/vtmocanu/skills/main/skills/agent-kit/agent-team/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). List the catalog without installing with npx -y skills@latest add vtmocanu/skills -l; after install, skills land under ~/.agents/skills/<name>/ and symlink into ~/.claude/skills/<name>/.

## Security

skills.sh verdicts for the 10 sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-team | Pass | Pass | Warn |
| prd-next | Pass | Pass | Pass |
| prd-create | Pass | Pass | Pass |
| prds-get | Pass | Pass | Warn |
| prd-update-progress | Pass | Pass | Pass |
| prd-update-decisions | Pass | Pass | Warn |
| prd-start | Pass | Pass | Pass |
| prd-full | Warn | Pass | Pass |
| prd-done | Pass | Warn | Warn |
| prd-close | Pass | Pass | Pass |

All 10 sampled listings carry real verdicts (10 of 28 sampled). No Fail cells appear; the Warns are prd-full on Gen Agent Trust Hub, prd-done on Socket, and four skills on Snyk.

## Limitations

- Snapshot data, verified December 11, 2026: 5,424 combined installs across 28 indexed listings; 3 GitHub stars; MIT; last pushed 2026-12-04. Counts drift over time.
- Only 10 of 28 listings were sampled for security verdicts; the other 18 are unverified.
- Several skills (session-peers, clodex, skipper, away-mode, prd-worktree) lean on Claude Code or Codex specifics and need those agents or their hooks to be useful.
- The prd-* and generate-dockerfile skills are vendored from Viktor Farcic's dot-ai under MIT; they carry provenance lines and remain his copyright.
- The full-catalog installer targets claude-code codex explicitly; a Claude-only target uses copy mode and does not populate the shared .agents/skills store.

## Related

- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup/)
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup/)
- [Agent Skills Workflow - Scoped Change Delivery Setup](/hermes/skills/catalog/b-mendoza-agent-skills-setup/)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the agent-kit bundle first; it is the coherent core (agent-team plus the PRD lifecycle) and the rest builds around it.
- Target claude-code codex together on the full-catalog install so Codex provides the universal store and Claude Code gets the symlink.
- Add the skill-maker refresh hook to settings.json for automatic updates, and run direct modifying commands only with the skill store closed.
- Edit the source repository, never the npx-installed store; add and update overwrite those projections.
- Drop -g to install into the current project only, or use -l to list the catalog before committing to an install.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
