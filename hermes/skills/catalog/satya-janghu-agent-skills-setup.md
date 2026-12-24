---
title: "Satya Janghu Agent Skills - Universal CLI Setup"
description: "satya-janghu/agent-skills: 0.9K combined installs across 1 listing; an agent-agnostic grill-me interview skill installed via the universal skills CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/satya-janghu-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "interview", "decision", "prompting"]
---

# Satya Janghu Agent Skills - Setup Guide

**Source:** [satya-janghu/agent-skills](https://www.skills.sh/satya-janghu/agent-skills) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-04-27, one skill at `skills/grill-me/SKILL.md` with a per-skill README, guides, scripts and templates, 18 files.
**Category:** Decision and context interviews for agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

satya-janghu/agent-skills is a small collection of high-quality, agent-agnostic AI assistant skills built on the open agent skills format. It currently ships a single skill, grill-me, which interviews the user relentlessly to expand context and surface intent, constraints, hidden assumptions and unstated alternatives.

The repo follows the vercel-labs/agent-skills layout, so the universal skills CLI's list, skill and all flags work out of the box. It is a personal collection with scaffolding for adding more skills, and it installs into Claude Code, Cursor, Codex, OpenCode, Continue, Windsurf and 40+ other agents from one command.

## Installation

Install from the skills.sh listing:

```bash
npx skills@latest add satya-janghu/agent-skills/skills/grill-me
```

Install every skill in the repo, or list them without installing:

```bash
npx skills@latest add satya-janghu/agent-skills --skill '*'
npx skills@latest add satya-janghu/agent-skills --list
```

For a global Claude Code install of grill-me, use `npx skills@latest add satya-janghu/agent-skills/skills/grill-me -g -a claude-code -y`. The CLI prompts for the target agent and local versus global scope.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| grill-me | 911 | Interview the user to surface intent, constraints, hidden assumptions and unstated alternatives before acting. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The highest-leverage moment in agent work is before any action: the user's first message is often more decision than task, with constraints and assumptions left unstated. grill-me turns that into a repeatable interview that runs across coding, business, marketing, personal branding, SOPs, systems thinking and process design. For a Hermes agent, it is a way to stop pattern-matching onto the first plausible reading and instead earn the context first.

The skill is agent-agnostic by design, which makes it portable: it follows the open agent skills format and installs into 40+ agents, so a builder can carry the same interview behavior across Claude Code, Cursor, Codex and OpenCode without adapting it per client. The repo also ships a starter template for new skills and a Makefile wrapper for scaffolding and validation.

For a builder maintaining their own skill collection, the repo doubles as a clean reference for the vercel-labs layout and for the CI validation that keeps every skill well-formed.

## Usage

| You say | What happens |
|---|---|
| "Grill me on this launch plan before I commit." | grill-me loads and interviews you round by round to surface what is missing. |
| "Pressure-test this pricing decision." | grill-me loads and probes the decision's assumptions and alternatives. |
| "Help me think through whether to build or buy this." | grill-me loads and expands the context around the tradeoff. |
| "Interview me about my SOP before I write it down." | grill-me loads and surfaces the unstated steps and constraints. |
| "Stress-test my positioning for this audience." | grill-me loads and questions the positioning across the domains it covers. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/satya-janghu/agent-skills/main/skills/grill-me/SKILL.md | head -12
```

After installing, read `skills/grill-me/README.md` for the per-agent install paths, and note the repo's own validation runs via `scripts/validate.sh`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| grill-me | Pass | Pass | Warn |

The single indexed listing carries 2 Pass, 1 Warn and 0 Fail across the three scanners, with the Warn coming from Snyk. It is a low-risk interview skill, but re-check its skills.sh page before production use.

## Limitations

- Snapshot data, verified 2026-12-24: 911 combined installs across 1 indexed listing; 6 GitHub stars; MIT; last pushed 2026-04-27. Counts drift over time.
- The repo currently ships a single skill; the README notes more will be added over time.
- Only one indexed listing was sampled for the security verdicts above.
- The skill is agent-agnostic, so any Claude Code specific tooling is documented to adapt rather than assumed.
- The last push was 2026-04-27, so the collection has not been actively updated recently.

## Related

- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [AI Agent Skills - Skill Package Manager and Library](/hermes/skills/catalog/ai-agent-skills-setup)
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)
- [Open Agent Hub - Multi-Assistant Skill Library Setup](/hermes/skills/catalog/open-agent-hub-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke grill-me on any first message that reads more like a decision than a task, before acting on the first reading.
- Install with `--list` first to confirm the skill name and avoid installing the whole repo by surprise.
- Use the repo's templates and `make new` to scaffold your own skills in the same vercel-labs layout.
- Keep skills agent-agnostic; document any Claude Code specific tooling so other agents know what to adapt.
- Run the repo's validate script before adding a skill so the CI check passes on the first push.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
