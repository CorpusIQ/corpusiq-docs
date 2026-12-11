---
title: "DonnFelker Plugin Marketplace - Dev Workflow Skills Setup"
description: "donnfelker-plugin-marketplace: 2.5K combined installs; dev-productivity skills for codebase analysis, session recall, and release notes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/donnfelker-plugin-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "code review", "release notes", "dev productivity"]
---

# DonnFelker Plugin Marketplace - Setup Guide

**Source:** [donnfelker/donnfelker-plugin-marketplace](https://www.skills.sh/donnfelker/donnfelker-plugin-marketplace) via skills.sh - 2.5K combined installs across 10 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [donnfelker/donnfelker-plugin-marketplace](https://github.com/donnfelker/donnfelker-plugin-marketplace), 4 stars, MIT, branch main, last pushed 2026-06-15, not archived. Plugin-per-skill layout under plugins/<name>/skills/<name>/SKILL.md; four skills ship a SKILL.md in the current tree.

**Category:** Developer productivity for coding agents: codebase analysis, conversation recall, release notes, and PR workflows.

**Quality Tier:** 🟠 Community. 10 of 10 listings sampled; Gen Agent Trust Hub reports 9 Pass and 1 Warn, Socket 9 Pass and 1 Warn, Snyk reports 4 Pass, 5 Warn, and 1 Fail (codebase-analyzer); MIT licensed but lightly maintained (4 stars, last push mid-2026).

This is a small plugin marketplace that packages a few high-value developer skills, each as its own plugin. The three with real traction do distinct jobs: `codebase-analyzer` produces a multi-phase technical analysis of a repository (architecture, code quality, testing, infrastructure) as a report for engineers; `find-past-conversation` searches past session transcripts under `~/.claude/projects/` to recover a previous conversation by a recalled phrase, error, or topic; and `generate-release-notes` parses conventional commits into categorized changelog and release notes. Around them sit smaller workflow skills (PR autopilot, address PR comments, triangulated code review, plan-to-tickets) with modest install counts.

The pattern is worth noting as much as the skills: one plugin per skill, each plugin shipping its own SKILL.md, so an agent can install only the workflow it wants. For a team running an agent over a real codebase, the codebase-analyzer and session-recall pair are the parts most likely to save time, since they turn "read the whole repo" and "where did we leave this" into repeatable routines.

## Installation

Install through skills.sh per plugin, or the whole marketplace:

```bash
npx skills add donnfelker/donnfelker-plugin-marketplace
npx skills add donnfelker/donnfelker-plugin-marketplace --skill codebase-analyzer
```

The plugins live under `plugins/<name>/skills/<name>/SKILL.md`; install a single plugin if you want one workflow rather than all of them.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codebase-analyzer | 869 | A multi-phase technical analysis of a codebase or project (architecture, code quality, testing, infrastructure) as a detailed markdown report. |
| find-past-conversation | 765 | Recover a previous session by a recalled phrase, error, or topic from past transcripts under ~/.claude/projects/. |
| generate-release-notes | 764 | Parse conventional commits into categorized release notes or changelog entries. |
| multi-llm-convergence | 21 | Run a task across multiple LLMs and converge on a result. |
| plan-to-tickets | 20 | Turn a plan into tickets. |
| dev-team | 20 | Assemble a multi-agent development team. |
| address-pr-comments | 20 | Address pull request review comments. |
| triangulated-code-review | 20 | Cross-check a review from multiple angles. |
| pr-autopilot | 19 | Automate pull request flow. |
| implement-full-spec | 19 | Implement a full specification end to end. |

All 10 indexed skills appear in the table above.

## Why This Matters for Hermes Agents

Three routines recur in every agent-on-a-codebase workflow: understanding an unfamiliar repo, recovering what a past session decided, and turning a pile of commits into readable release notes. This marketplace packages each as a named skill, so the agent routes to a defined procedure instead of improvising. codebase-analyzer's phase structure gives a consistent report format, find-past-conversation adds a memory surface most agents lack (recovering earlier work from transcripts), and generate-release-notes enforces a conventional-commit discipline on the way out. The single-plugin-per-skill layout also shows a clean way to ship a marketplace where users install only what they need.

## Usage

| You say | What happens |
|---|---|
| Analyze this codebase and write a technical overview | codebase-analyzer runs its multi-phase analysis and produces a markdown report. |
| Search your history for the conversation where we fixed the auth bug | find-past-conversation searches past transcripts and returns session ID, date, and a summary. |
| Did we ever finish the billing work | find-past-conversation recalls the session and reports its outcome (commit, branch, PR). |
| Generate release notes since the last tag | generate-release-notes parses conventional commits into a categorized changelog. |
| Address the comments on my PR | address-pr-comments works through the review comments. |
| Turn this plan into tickets | plan-to-tickets converts the plan into a ticket set. |

## Verification

```bash
npx skills add donnfelker/donnfelker-plugin-marketplace --skill codebase-analyzer
curl -sL https://raw.githubusercontent.com/donnfelker/donnfelker-plugin-marketplace/main/plugins/codebase-analyzer/skills/codebase-analyzer/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-10). find-past-conversation needs past transcripts present under `~/.claude/projects/` to search.

## Security

skills.sh verdicts for the 10 sampled skills (verified 2026-12-10); re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codebase-analyzer | Pass | Pass | Fail |
| find-past-conversation | Pass | Pass | Pass |
| generate-release-notes | Pass | Pass | Warn |
| multi-llm-convergence | Warn | Pass | Warn |
| plan-to-tickets | Pass | Pass | Pass |
| dev-team | Pass | Pass | Pass |
| address-pr-comments | Pass | Pass | Warn |
| triangulated-code-review | Pass | Pass | Pass |
| pr-autopilot | Pass | Warn | Warn |
| implement-full-spec | Pass | Pass | Warn |

All 10 sampled listings carry real verdicts (10 of 10 sampled). The single Fail is codebase-analyzer on Snyk; multi-llm-convergence and pr-autopilot each carry a Warn from one auditor.

## Limitations

- Snapshot data, verified 2026-12-10: 2,537 combined installs across 10 indexed listings; 4 GitHub stars; MIT; last pushed 2026-06-15. Counts drift over time.
- The install index outruns the tree: only four plugins ship a SKILL.md in the current tree (codebase-analyzer, find-past-conversation, generate-release-notes, and skill-scout), while seven smaller skills are indexed without a SKILL.md directory, so their install path may differ from the three big ones.
- Snyk reports Fail on codebase-analyzer; review that report before running it over a sensitive repository.
- find-past-conversation depends on Claude Code's transcript layout under ~/.claude/projects/; agents with a different session store will not find history there.
- The repository is lightly maintained (4 stars, mid-2026 last push); fork it if you need to evolve any skill.

## Related

- [Coding Agent Session Search - Setup Guide](/hermes/skills/catalog/coding-agent-session-search-setup/)
- [Dev Agent Skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup/)
- [React Doctor - React Codebase Diagnostics Setup](/hermes/skills/catalog/react-doctor-setup/)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugins you will use; the marketplace is small but each plugin adds its own trigger surface.
- Run codebase-analyzer once per repository and keep the report as onboarding material for the next agent session.
- find-past-conversation is only as good as your transcript history; keep the ~/.claude/projects/ directory intact.
- Adopt generate-release-notes with a conventional-commit habit already in place, so the output stays clean.
- Audit the codebase-analyzer Snyk Fail before pointing it at a private repository.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
