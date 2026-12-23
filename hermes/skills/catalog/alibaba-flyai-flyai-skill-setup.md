---
title: "FlyAI Skill - Travel Search and Booking Setup"
description: "alibaba-flyai/flyai-skill: 3.9K combined installs across 2 listings; natural-language flight, hotel and travel search via Fliggy for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alibaba-flyai-flyai-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "travel", "fliggy", "booking"]
---

# FlyAI Skill - Setup Guide

**Source:** [alibaba-flyai/flyai-skill](https://www.skills.sh/alibaba-flyai/flyai-skill) via skills.sh - 3.9K combined installs across 2 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 1,318 stars, MIT license, `main` branch, last pushed 2026-11-30, flat `skills/flyai/SKILL.md` layout with 18 files.
**Category:** Travel search and booking via Fliggy
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

FlyAI is an Alibaba-backed agent skill that turns Claude Code, OpenClaw and other skill-compatible agents into travel search assistants over Fliggy's platform. It exposes eight specialized search commands (flights, trains, hotels, attractions and Marriott packages) that return structured, bookable results as JSON without leaving the terminal.

The skill ships a single `skills/flyai/SKILL.md` plus per-command reference files and a companion CLI (`@fly-ai/flyai-cli`) that the agent calls under the hood. The second indexed listing, flyai-travel-search, carries a single install and has no counterpart in the current tree.

## Installation

```bash
npx skills add alibaba-flyai/flyai-skill
```

OpenClaw users can instead run `clawhub install flyai`. Then install the CLI and verify it works:

```bash
npm i -g @fly-ai/flyai-cli
flyai keyword-search --query "things to do in Tokyo"
```

The Claude Code path copies the skill folder manually: `cp -r /path/to/flyai-skill/skills/flyai ~/.claude/skills/flyai`. An optional API key enables enhanced results: `flyai config set FLYAI_API_KEY "your-key"`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flyai | 3,940 | Search flights, hotels, attractions, concerts and travel deals with natural language via the Fliggy MCP. |
| flyai-travel-search | 1 | Indexed listing with no counterpart in the current repo tree; not described in the README. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

FlyAI is a good example of a skill wrapping an external platform API behind natural language, so an agent can answer travel questions with live, bookable data instead of general knowledge. The value is the structured JSON contract: results can be piped, filtered or rendered by the agent.

The command surface is split by search type, which matches how a traveler actually plans: broad keyword discovery, semantic ai-search for complex intent, then structured flight, train, hotel and attraction queries with deep filters. A Hermes agent can route a query to the right command by intent.

For builders, the skill shows a clean pattern: a thin SKILL.md that routes to a CLI, with reference files per command holding the parameter tables, and an optional API key for enhanced results.

## Usage

| You say | What happens |
|---|---|
| "Find flights from Beijing to Shanghai next week" | Runs search-flight with origin, destination and date filters, returning bookable results. |
| "Plan a 3-day Hangzhou trip on a budget" | Uses ai-search to combine flights, hotels and activities into one trip plan. |
| "Compare hotels near West Lake" | Runs search-hotel filtered by destination and nearby attraction. |
| "Find a direct high-speed train to Shanghai" | Runs search-train with journey-type and seat-class filters. |
| "What are the top attractions in Xi'an?" | Runs search-poi by city and category. |
| "Find Marriott afternoon tea packages in Shanghai" | Runs search-marriott-package filtered by keyword and price. |

## Verification

Confirm the skill file exists on the `main` branch, then verify the CLI:

```bash
curl -fsSL https://raw.githubusercontent.com/alibaba-flyai/flyai-skill/main/skills/flyai/SKILL.md | head -12
flyai keyword-search --query "things to do in Tokyo"
```

The second command should print structured JSON. After installing, confirm `~/.claude/skills/flyai` (Claude Code) or the agent's skills directory contains the skill folder.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flyai | Pass | Pass | Warn |
| flyai-travel-search | Pass | Pass | Warn |

Both sampled listings pass the Gen Agent Trust Hub and Socket scanners and carry a Snyk Warn. The skill shells out to the `flyai` CLI and the Fliggy MCP, so review what data it sends and which third-party services it calls before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 3,941 combined installs across 2 indexed listings; 1,318 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The listing flyai-travel-search carries a single install and has no counterpart in the current repo tree.
- Search and booking depend on the external `@fly-ai/flyai-cli` and the Fliggy MCP platform, so results and availability come from a third party.
- The README is bilingual (English and Simplified Chinese); some per-command parameter values, such as hotel bed types and POI categories, are Chinese-only strings.

## Related

- [Surreal Skills - SurrealDB 3 Agent Skill Setup](/hermes/skills/catalog/24601-surreal-skills-setup)
- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Browserbase Skills - Agent Browser Automation](/hermes/skills/catalog/browserbase-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `ai-search` for multi-criteria queries; the structured commands give deeper filters for flights, trains and hotels.
- The skill works without an API key; set `FLYAI_API_KEY` only when you want enhanced results.
- Use the `/flyai <command>` slash form in Claude Code or OpenClaw, or call the CLI directly from scripts.
- For Marriott-specific needs, prefer the dedicated search-marriott commands over the generic hotel search.
- Install the CLI globally before first use; the skill routes every command through `flyai`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
