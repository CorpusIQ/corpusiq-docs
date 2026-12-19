---
title: "Nagi Skills - AI Learning Companion Skills Setup"
description: "nagi-studio/skills: 6.5K combined installs across 12 listings; Bilibili AI-learning companion skills covering planning, review and cleanup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nagi-studio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "planning", "code review", "ai learning"]
---

# Nagi Skills - Setup Guide

**Source:** [nagi-studio/skills](https://www.skills.sh/nagi-studio/skills) via skills.sh - 6.5K combined installs across 12 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 1,085 stars, MIT license, `main` branch, last pushed 2026-12-17, eight skill directories under `skills/pondering/` and `skills/rookie/` with per-skill `agents/openai.yaml` files (43 files).
**Category:** Planning and agent workflow skills
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 30 Pass, 4 Warn, 2 Fail.

Nagi Skills is the companion skill set for a Bilibili video series about learning AI from zero, where each skill has a matching video explaining why it works that way. The publisher, nagi-studio, frames the skills as thinking tools more than software: compare options before acting, make the agent prove its work, subtract before shipping, and clean up as the project grows. Eight skills ship in the repo, grouped into Pondering (grill) and Rookie (architect, prove-it, de-slop, tidy, checkup, team, setup-team).

Four more listings (summarize-paper, adhd-friendly, taste, de-claudish) carry install counts in the index but have no matching directory in the current tree; the README documents only the eight in-repo skills.

## Installation

The repo README carries the global install command:

```bash
npx skills@latest add nagi-studio/skills -g
```

The `-g` flag installs globally so every project sees the skills; omit it to scope to the current project, and add `-a <agent>` to target one agent. The skills CLI auto-detects installed agents (Claude Code, Codex, Cursor, Antigravity). Claude Code users can install as a plugin instead:

```text
/plugin marketplace add nagi-studio/skills
/plugin install nagi-skills@nagi-studio
```

WorkBuddy is not covered by the skills CLI; copy each skill folder under `skills/` into `~/.workbuddy/skills/` (or `~/.workbuddy-ai/skills/`). Update a skill with `npx skills@latest update grill -g`, replacing `grill` with the skill name.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| grill | 1,241 | Multi-round questioning of a plan, decision or idea until important unknowns surface, then acting. |
| architect | 1,185 | Comparing two or three tech-stack options and recommending one for a new project. |
| prove-it | 1,007 | Making the agent deliver evidence instead of a bare "done" claim, including browser checks and error-turning checks. |
| de-slop | 888 | Removing the AI look from a finished UI by screenshot review against a checklist and subtraction. |
| tidy | 778 | Project cleanup: deduplicating rules, removing dead code and stale worktrees, adding file-size hooks. |
| checkup | 582 | Health-checking installed skills, MCP servers, plugins and hooks for usage counts and stale configs. |
| team | 385 | Dispatching work to other vendors' models as subagents using your own model table. |
| setup-team | 382 | Building or editing the model table that team uses to pick subagents. |
| summarize-paper | 4 | No matching directory in the current tree; not described in the repo README. |
| adhd-friendly | 4 | No matching directory in the current tree; not described in the repo README. |
| taste | 3 | No matching directory in the current tree; not described in the repo README. |
| de-claudish | 2 | No matching directory in the current tree; not described in the repo README. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Each skill encodes a workflow habit that a builder can copy into any agent prompt: compare before committing, prove before claiming done, subtract before shipping, and clean up as the project grows. The team and setup-team pair is a concrete multi-model orchestration pattern, dispatching subagents from a model table that the user reviews and builds interactively.

The checkup skill is harness hygiene made routine: it audits installed skills, MCP servers, plugins and hooks for 30-day usage counts, context overhead and stale configuration, with ready scripts for Codex and DSH. The de-slop and prove-it skills target two of the most common failure modes in agent output: AI-looking interfaces and unverified "done" claims.

## Usage

| You say | What happens |
|---|---|
| "Grill my plan for this launch" | grill questions the plan in rounds until the important unknowns are exposed. |
| "Which stack should I use for this?" | architect compares two or three options and recommends one. |
| "Prove the build actually works" | prove-it runs checks and browser verification instead of asserting done. |
| "This UI looks too AI-generated" | de-slop reviews screenshots against a checklist and subtracts. |
| "Tidy up this project" | tidy deduplicates rules and removes dead code and stale worktrees. |
| "Check up on my installed skills" | checkup audits harness extensions for usage and stale configs. |
| "Split this across models" | team dispatches subagents from the model table. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nagi-studio/skills/main/skills/rookie/architect/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/nagi-studio/skills/main/skills/pondering/grill/SKILL.md | head -8
```

The eight in-repo skills live at `skills/rookie/<name>/SKILL.md` and `skills/pondering/grill/SKILL.md`; the four index-only listings have no counterpart to fetch.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| grill | Pass | Pass | Pass |
| architect | Pass | Pass | Warn |
| prove-it | Pass | Pass | Warn |
| de-slop | Pass | Pass | Pass |
| tidy | Pass | Pass | Warn |
| checkup | Pass | Pass | Fail |
| team | Pass | Pass | Fail |
| setup-team | Pass | Pass | Warn |
| summarize-paper | Pass | Pass | Pass |
| adhd-friendly | Pass | Pass | Pass |
| taste | Pass | Pass | Pass |
| de-claudish | Pass | Pass | Pass |

The sample covers 12 of 12 indexed listings. All 12 carry Pass on the Gen Agent Trust Hub and Socket. On Snyk, architect, prove-it, tidy and setup-team carry Warn, while checkup and team carry Fail; review those two before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 6,461 combined installs across 12 indexed listings; 1,085 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- Four indexed listings (summarize-paper, adhd-friendly, taste, de-claudish) have no matching directory in the current tree; treat their install counts as index-only.
- Skill content and the README are written in Chinese for a Chinese-speaking audience; agents read the instruction layer regardless of language.
- The README asks users to install first and star later, so the star count may not reflect actual adoption.
- checkup and team carry a Snyk Fail, and architect, prove-it, tidy and setup-team carry Warn; review those skills before production use.

## Related

- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)
- [Antigravity Skill Vault - 300+ Skills Setup](/hermes/skills/catalog/antigravity-skill-vault-setup)
- [CMUX Skills - Agent Terminal Multiplexer Setup](/hermes/skills/catalog/cmux-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer `-g` for a global install so every project sees the skills; drop it to scope to one project.
- Each skill has a matching Bilibili video explaining the reasoning; watch the architect and prove-it ones to internalize the habits.
- Run setup-team before team so the model table exists when you first dispatch.
- Update one skill at a time with `npx skills@latest update <name> -g` to avoid updating unrelated global skills.
- checkup ships scripts for Codex and DSH; for Claude Code use the official /doctor command.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
