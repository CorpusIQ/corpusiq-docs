---
title: "Gabriel Greco Skills - Motion, UI and Scraping Setup"
description: "gabrielgreco1/skills: 1.0K combined installs across 6 listings; drop-in skills for motion design, video editing, UI humanizing and web scraping."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gabrielgreco1-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "motion design", "video editing", "web scraping", "ui design"]
---

# Gabriel Greco Skills - Setup Guide

**Source:** [gabrielgreco1/skills](https://www.skills.sh/gabrielgreco1/skills) via skills.sh - 1.0K combined installs across 6 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 493 stars, no LICENSE file, `main` branch, last pushed 2026-12-21, one skill per top-level folder with a README and SKILL.md, 227 files.
**Category:** Creator skills (motion design, short video editing, web scraping, UI design)
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 12 Pass, 4 Warn, 2 Fail.

gabrielgreco1/skills is a growing pile of drop-in skills for Claude Code and Codex, each one teaching the agent to do a single job well. Right now the pile has six skills: motion-designer, diretor-de-edicao, webscraping-expert, agentbox, aula-interativa and ui-humanizer.

The suite spans motion design, short-form video editing, web scraping and UI de-AI-ing. Several skills are written in Portuguese, including diretor-de-edicao and aula-interativa, and the repo ships no top-level LICENSE file, though the vendored third-party code keeps its own license.

## Installation

Install one skill by name with the skills CLI, as the README shows:

```bash
npx skills add gabrielgreco1/skills --skill agentbox
```

To install by hand, clone the repo and copy a skill folder (the folders sit at the repo root) into `~/.claude/skills/`. The README's own by-hand example writes the folder path with a `skills/` prefix, but the skill folders live at the top level of the repo. Each skill's own README lists what it needs installed; aula-interativa's README adds Claude Code and Codex setup.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| motion-designer | 234 | Turn a product website or any story into short motion-graphics videos for Reels, TikTok, Shorts, Instagram, LinkedIn and X, rendered as real MP4s from code. |
| ui-humanizer | 203 | Take the "made with AI" look out of sites, landing pages, apps, docs and slides, with a brief, build and audit process. |
| aula-interativa | 201 | Turn any topic into a self-contained HTML lesson with interactive slides, worked examples and animations checked frame by frame. |
| webscraping-expert | 144 | The whole playbook for getting data off a website or API, from a plain HTTP request up through stealth browsers and anti-bot bypasses. |
| agentbox | 124 | Run web-scraping subagents inside isolated Docker sandboxes, one box per subagent, with logged requests and an audit trail. |
| diretor-de-edicao | 105 | Edit the short videos you shoot (Reels, TikTok, Shorts, YouTube, LinkedIn) with word-level cuts, captions and viral sound effects. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Each skill here encodes a workflow an agent would otherwise have to reconstruct from scratch. motion-designer runs a full intake, extracts the brand from a site and generates several MP4 versions in parallel, checking each frame by frame before the user sees it, which is the difference between a plan for a video and a finished one.

ui-humanizer is valuable because it turns a fuzzy request ("make it look less AI") into a concrete process: a brief, a sketch before code, a design system, a build and an audit, plus a dependency-free detector script. webscraping-expert and agentbox pair well: the first chooses the cheapest path from HTTP up through stealth browsers, and the second isolates each scraping subagent in a Docker sandbox with logged requests and a hard proxy budget, which gives a builder an auditable, bounded scraping stack.

## Usage

| You say | What happens |
|---|---|
| "Make a motion video about how coffee gets from farm to cup" | Loads motion-designer, runs a short intake and renders real MP4 versions. |
| "Edit the Reel I just shot" | Loads diretor-de-edicao, cuts by word, adds captions and searches references in the browser. |
| "Scrape this website for me" | Loads webscraping-expert and climbs the cheapest path first. |
| "Run scraping subagents in isolation" | Loads agentbox and provisions one Docker box per subagent with request logging. |
| "Make this landing page look less AI-generated" | Loads ui-humanizer and runs the brief, build and audit process. |
| "Turn this topic into an interactive lesson" | Loads aula-interativa and produces a self-contained HTML lesson. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gabrielgreco1/skills/main/motion-designer/SKILL.md | head -12
```

After installing, ask for the work directly (for example "make a motion video about X") or call it with `/motion-designer`, and confirm the skill folder is present in the agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| motion-designer | Pass | Pass | Fail |
| ui-humanizer | Pass | Pass | Pass |
| aula-interativa | Pass | Pass | Warn |
| webscraping-expert | Pass | Warn | Pass |
| agentbox | Pass | Warn | Warn |
| diretor-de-edicao | Pass | Pass | Fail |

The sample covers all 6 indexed listings, with 12 Pass, 4 Warn and 2 Fail across the three scanners. The two Fail cells are Snyk on motion-designer and diretor-de-edicao; webscraping-expert and agentbox carry Socket Warns.

## Limitations

- Snapshot data, verified 2026-12-24: 1,011 combined installs across 6 indexed listings; 493 GitHub stars; no LICENSE file; last pushed 2026-12-21. Counts drift over time.
- The repo ships no top-level LICENSE file; the README states the vendored third-party code keeps its own license (Three.js is MIT).
- diretor-de-edicao and aula-interativa are written in Portuguese; other skills mix Portuguese and English.
- The README's by-hand copy example uses a `skills/` prefix, but the skill folders live at the repo root.
- agentbox needs Docker to run the isolated sandboxes.

## Related

- [Webflow Agent Skills - Designer API and Components Setup](/hermes/skills/catalog/224-industries-webflow-skills-setup)
- [Surreal Skills - SurrealDB 3 Agent Skill Setup](/hermes/skills/catalog/24601-surreal-skills-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Agently Skills - Framework Agent Development Setup](/hermes/skills/catalog/agently-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the repo is a pile of independent folders, not a single bundle.
- Let the intake run: motion-designer and diretor-de-edicao ask a few short questions first so the output matches what you meant.
- Read each skill's own README before the first run; it lists the extra tools the skill needs.
- Pair webscraping-expert with agentbox when you need an auditable, budgeted scrape across several subagents.
- Use ui-humanizer's dependency-free detector script as a fast audit even when you build the UI yourself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
