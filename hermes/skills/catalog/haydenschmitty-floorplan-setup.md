---
title: "Floorplan Skill - Codebase Map Setup"
description: "haydenschmitty/floorplan: 0.5K combined installs across 1 listing; an interactive plain-English map of your codebase drawn by Claude or Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/haydenschmitty-floorplan-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "codebase mapping", "visualization"]
---

# Floorplan Skill - Setup Guide

**Source:** [haydenschmitty/floorplan](https://www.skills.sh/haydenschmitty/floorplan) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 8,528 stars, MIT license, `main` branch, last pushed 2026-11-16, a single skill at `skills/floorplan/SKILL.md` with scripts, assets, and a large test tree (297 files).
**Category:** Codebase visualization / architecture mapping
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

Floorplan is a skill by Hayden Smith that draws an interactive map of a codebase. Claude Code or Codex reads the repo and produces a self-contained floorplan/index.html where every subsystem, module, file, and HTTP route gets a plain-English name and a one-line description, connected by the imports and HTTP calls between them.

The skill is the entry point to a larger tool: scripts parse code in a dozen languages and match web requests to endpoints, while the agent does the part only a reader can, deciding what each part of the app is and saying so plainly. It runs with no dependencies and no API keys, and it can also start from a PRD or spec to draw a blueprint before any code exists.

## Installation

The README installs Floorplan as a plugin (it carries no `npx skills add` line; the skills.sh listing command is `npx skills add haydenschmitty/floorplan`). Claude Code:

```bash
claude plugin marketplace add haydenschmitty/floorplan
claude plugin install floorplan@floorplan
```

Codex, either through the Plugins UI (add marketplace `haydenschmitty/floorplan`) or from a terminal:

```bash
codex plugin marketplace add haydenschmitty/floorplan
codex plugin add floorplan@floorplan
```

Requirements: Node.js 18+ and Claude Code or Codex. Start a new session after install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| floorplan | 497 | Draw an interactive node-graph map of a codebase (or several repos) with plain-English names for every part, file, and route. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The honest problem Floorplan targets: an app was built, often with heavy agent help, and nobody can answer "what happens when someone checks out?" or "what breaks if I change this?" Floorplan draws the diagram nobody drew, in plain English, so a builder can understand the app without reading the code.

The map answers the questions agents and their users actually ask. "How does a refund reach the customer's card?" returns an answer plus a mini-map of the pieces involved. "If I change the users table, what breaks?" traces dependencies. A Health check catches classic agent-built mistakes such as keys in code, open Supabase tables, and fakeable Stripe webhooks, each with a ready-to-paste fix.

For teams onboarding onto unfamiliar code or validating what an agent just changed, the Recent work view shows exactly which cards the AI touched and why. The map stays current by re-reading only what changed, and nothing is committed to git.

## Usage

| You say | What happens |
|---|---|
| "Make me a floorplan of this app" | Scans the repo and builds an interactive map with a short tour. |
| "Update the floorplan" | Re-reads only what changed and lights up the Recently changed parts. |
| "What happens when someone places an order?" | Answers with a mini-map and a step-by-step walkthrough. |
| "Fix the important issues from the Health check" | Opens the flagged keys, open tables, and webhooks with fix prompts. |
| "Here is my PRD. Make me a floorplan of what we would need to build" | Draws a blueprint of the planned system, marked as a plan. |
| "Export the floorplan so I can send it to the team" | Exports the map as one self-contained HTML file. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/haydenschmitty/floorplan/main/skills/floorplan/SKILL.md | head -10
```

After installing, start a new session, ask for a floorplan of a small project, and confirm floorplan/index.html opens in the browser. The repo ships a test suite and a CHECKSUMS.txt fingerprint list you can use to verify your installed copy.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| floorplan | Warn | Pass | Fail |

The sample covers 1 of 1 indexed listings. One warn (Gen Agent Trust Hub) and one fail (Snyk); Socket passes. The tool itself runs locally with no dependencies, no install scripts, and no telemetry, but review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 497 combined installs across 1 indexed listing; 8,528 GitHub stars; MIT license; last pushed 2026-11-16. Counts drift over time.
- The map runs on Claude Code or Codex plans; it needs one of those agents, though the map itself has no API key requirement.
- The Ask bar reads your code through your own account; opening the map in the Claude app uploads names and structure (not source) to claude.ai and asks first.
- Mapping existing code is the primary use; blueprint mode from a PRD or spec is a planning aid, not a full design tool.
- The Health check is a check, not an audit; it flags common patterns but does not replace a security review.

## Related

- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Superpowers Symfony - 44 Symfony Skills for Coding Agents](/hermes/skills/catalog/superpowers-symfony-setup)
- [UI/UX Agent Skill System - Vendor-Neutral Skill Suite Setup](/hermes/skills/catalog/ui-ux-agent-skill-system-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Open the folder that holds both the frontend and backend repos so the map connects requests across repos.
- Ask "Update the floorplan" after changes; only what changed is re-read, so updates are fast.
- Run the Health check early on agent-built apps to catch keys in code and open database rules.
- Share a PRD or spec and ask for a blueprint to plan an app before any code exists.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
