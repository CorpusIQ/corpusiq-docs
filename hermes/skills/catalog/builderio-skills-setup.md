---
title: "BuilderIO Skills - Agent-Native Visual Planning Setup"
description: "builderio/skills: 8.1K combined installs across 28 listings; visual plans, recaps and Agent-Native workflows for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/builderio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "visual planning", "agent-native", "code review"]
---

# BuilderIO Skills - Setup Guide

**Source:** [builderio/skills](https://www.skills.sh/builderio/skills) via skills.sh - 8.1K combined installs across 28 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 4,720 stars, MIT license, `main` branch, last pushed 2026-12-18, skills under `skills/<name>/SKILL.md` plus an `.agents/skills/` path and a `plugins/turn-into-app/` plugin, 114 files.
**Category:** Agent-Native skills / visual planning, code review, and agent workflows
**Quality Tier:** 🟠 Orange. 20 of 28 sampled skills, 3 scanners each: 45 Pass, 10 Warn, 5 Fail.

builderio/skills is BuilderIO's collection of small, composable skills for coding agents, built around the Agent-Native platform: visual plans, visual recaps, turn-into-app, and the `/an` app surface. It ships as a Claude Code plugin marketplace, a shared `.agents` install path for Codex, Pi, Cursor, OpenCode and Copilot, and a plain `npx skills` copy.

The top listings are the visual-planning trio (visual-plan, visual-recap, turn-into-app) and the efficient-orchestrator aliases, which keep a premium model on planning, judgment and review while cheaper subagents do bounded research, coding and QA. Below them sit discipline skills (read-the-damn-docs, plan-arbiter, plow-ahead, stay-within-limits, quick-recap) and the experimental Factory delivery suite.

## Installation

The README's installer is `npx @agent-native/skills@latest add`, which opens a picker with the recommended skills preselected. Skip the picker with `--skill`:

```bash
npx @agent-native/skills@latest add --skill quick-recap
npx @agent-native/skills@latest add --skill visual-recap --with-github-action
npx @agent-native/skills@latest add --skill webmcp
```

A plain skill-folder copy via the skills CLI is also documented:

```bash
npx skills@latest add BuilderIO/skills --skill quick-recap
```

The repo is also a Claude Code plugin marketplace: run `/plugin marketplace add BuilderIO/skills` then `/plugin install builder-skills@builder-skills`, which namespaces the skills under `/builder-skills:`. The plain-copy installer does not add the managed `AGENTS.md`/`CLAUDE.md` instruction blocks or the PR Visual Recap GitHub Action, and it cannot configure the local `clips-screen-memory` connection that Rewind needs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| visual-plan | 1,381 | Turn text plans into rich interactive visual plans with diagrams, file maps, annotated code and open questions. |
| quick-recap | 1,095 | Add a red/yellow/green final status block convention to completed agent responses. |
| visual-recap | 1,060 | Turn a PR, branch, commit or git diff into an interactive visual recap with review notes. |
| efficient-fable | 1,025 | Alias for /efficient-orchestrator; runs only on explicit invocation. |
| read-the-damn-docs | 874 | Force web-search for current official docs before assuming from memory. |
| stay-within-limits | 384 | Check 5-hour and weekly usage between waves and pause near the cap. |
| agent-watchdog | 367 | Audit, review or fix another agent's work from a session, transcript, PR or branch. |
| plan-arbiter | 332 | Compare, cross-review and arbitrate competing plans from multiple agents. |
| plow-ahead | 281 | Convert ambiguity into stated assumptions and proceed autonomously without routine stops. |
| efficient-frontier | 241 | Alias for /efficient-orchestrator; runs only on explicit invocation. |
| adding-a-skill | 189 | Add, update, publish, document or validate a skill in the BuilderIO/skills repo. |
| visual-edit | 188 | Open and collaboratively edit a running local app in Design. |
| rewind | 151 | Retrieve recent local Clips Rewind screen context. |
| webmcp | 62 | Open a URL in the host browser and use the page's MCP or WebMCP tools first. |
| turn-into-app | 51 | Turn a thread, skill, spreadsheet or project into a visual Agent-Native app. |
| an | 47 | Show and work with email, calendar, decks, docs, designs, forms and dashboards in Agent-Native apps. |

The remaining 12 indexed listings range from 3 to 39 installs.

## Why This Matters for Hermes Agents

The visual-planning skills solve the plan-too-important-to-bury-in-chat problem: a plan rendered as an interactive, commentable surface a human can approve before code changes start. That approval step is exactly the seam where a Hermes agent hands work back to a builder. visual-recap does the same for diffs, so reviewers understand contracts, schema moves and UI impact before reading line-by-line.

The efficient-orchestrator family is a cost model in skill form: keep the expensive model on judgment and let short-lived subagents absorb token-heavy research, coding, QA and log reduction. read-the-damn-docs and agent-watchdog are discipline guards, one forcing a current-docs pass before implementation and the other auditing cross-agent handoffs. plow-ahead and plan-arbiter shape how an agent handles ambiguity and competing plans, which is where most multi-agent work stalls.

## Usage

| You say | What happens |
|---|---|
| "Turn this plan into a visual" | visual-plan renders the text plan as an interactive visual plan with diagrams and file maps. |
| "Make a visual recap of this PR" | visual-recap turns the diff into an annotated, diagrammed review surface. |
| "Turn this spreadsheet into an app" | turn-into-app builds a visual Agent-Native app with the in-app agent behind controls. |
| "Audit what the other agent did" | agent-watchdog reconstructs the request, inspects the changes, and reports gaps. |
| "Keep going until it's done" | plow-ahead converts ambiguity into assumptions and proceeds with a final recap. |
| "Read the docs before you code this" | read-the-damn-docs web-searches current official docs instead of trusting memory. |
| "End every response with a status block" | quick-recap adds the green/yellow/red final status convention. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/BuilderIO/skills/main/skills/visual-plan/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/BuilderIO/skills/main/skills/read-the-damn-docs/SKILL.md | head -12
```

After installing, confirm the skill directories exist under `skills/` and read each SKILL.md frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| visual-plan | Pass | Pass | Pass |
| quick-recap | Pass | Pass | Fail |
| visual-recap | Pass | Pass | Warn |
| efficient-fable | Pass | Pass | Pass |
| read-the-damn-docs | Pass | Pass | Warn |
| stay-within-limits | Fail | Pass | Warn |
| agent-watchdog | Pass | Pass | Warn |
| plan-arbiter | Pass | Pass | Warn |
| plow-ahead | Pass | Pass | Pass |
| efficient-frontier | Pass | Pass | Pass |
| adding-a-skill | Warn | Pass | Pass |
| visual-edit | Pass | Pass | Fail |
| rewind | Pass | Pass | Warn |
| webmcp | Pass | Pass | Warn |
| turn-into-app | Pass | Pass | Fail |
| an | Pass | Pass | Fail |
| efficient-orchestrator | Pass | Pass | Pass |
| factory | Pass | Pass | Pass |
| factory-watchdog | Pass | Pass | Warn |
| factory-ship | Pass | Pass | Warn |

The sample covers 20 of 28 indexed listings. Five listings carry a Fail (quick-recap, stay-within-limits, visual-edit, turn-into-app, an) and ten carry a Warn; everything else passes. These are prompt-and-workflow skills, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 8,091 combined installs across 28 indexed listings; 4,720 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The installer is `@agent-native/skills`, not a plain `npx skills add`; a plain copy skips managed instruction blocks, the PR Visual Recap GitHub Action, and Rewind's local screen-memory connection.
- Rewind is macOS-only and requires the signed Clips Desktop app plus a compatible local MCP connection; invoking it before setup asks permission to open the install flow rather than installing capture software silently.
- The Factory suite is experimental and policy-gated; configuration does not install integrations or create schedules for you.
- Several skills are aliases (efficient-fable, efficient-frontier) or slash-command surfaces (/an, /turn-into-app) that only make sense with the Agent-Native host features present.

## Related

- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [Frontend Design Skills - UI Composition and UX Review](/hermes/skills/catalog/hueyexe-frontend-agent-skills-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [DeepSeek Stack - Agent Skills Collection Setup](/hermes/skills/catalog/aicodeking-deepseek-stack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill` instead of pulling the whole catalog through the picker.
- Use the `@agent-native/skills` installer, not the plain copy, if you want the managed instruction blocks and the PR Visual Recap GitHub Action.
- Start with visual-plan and quick-recap, then add read-the-damn-docs and plan-arbiter for multi-agent planning work.
- Treat efficient-fable and efficient-frontier as aliases you invoke by name; they never self-activate.
- Read each SKILL.md frontmatter `description` before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
