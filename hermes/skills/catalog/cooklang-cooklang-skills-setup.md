---
title: "Cooklang Skills - AI Recipe and Meal Planning Setup"
description: "cooklang/cooklang-skills: 0.4K combined installs across 20 listings; 14 skills plus the Cook MCP server for recipe, meal plan and nutrition workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cooklang-cooklang-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "recipes", "meal planning", "nutrition", "pantry"]
---

# Cooklang Skills - Setup Guide

**Source:** [cooklang/cooklang-skills](https://www.skills.sh/cooklang/cooklang-skills) via skills.sh - 0.4K combined installs across 20 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 19 stars, MIT license, `main` branch, last pushed 2026-12-23, one skill per `skills/<name>/SKILL.md` plus plugin manifests and `mcp.json`, 31 files.
**Category:** Recipe and meal planning (Cooklang .cook recipes, .menu plans, nutrition, pantry, shopping lists)
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

cooklang/cooklang-skills lets AI agents work with Cooklang plain-text recipes: `.cook` recipes and `.menu` meal plans in a folder you own. The repo packages two things for every agent client: 14 skills (step-by-step guides for writing, validating, searching, scaling, importing and exporting recipes, meal planning, shopping lists, pantry tracking, reports and nutrition) and the Cook MCP server (`@cookmd/mcp`), the tools the skills call to read, search, validate and write your files.

Everything runs locally and is free with no account. Nutrition evaluation and importing from photos or social links use cook.md and need Cook Basic or Cook Pro. The server runs through `npx`, so Node.js is required, with macOS and Linux builds available and no Windows builds yet. skills.sh indexes 20 listings: the 14 current skills plus six 1.x names that were renamed in the 2.x upgrade.

## Installation

Claude Code, in the app:

```
/plugin marketplace add cooklang/cooklang-skills
/plugin install cooklang@cooklang-skills
```

Codex:

```sh
codex plugin marketplace add cooklang/cooklang-skills
codex plugin add cooklang@cooklang-skills
```

Gemini CLI:

```sh
gemini extensions install https://github.com/cooklang/cooklang-skills
```

Skills only, for any agent that reads Agent Skills:

```sh
npx skills add cooklang/cooklang-skills
```

The skills call the Cook server, so add the server too for your client. In Codex the plugin server cannot take environment variables, so add a separate server entry that sets COOK_RECIPES_DIR to your recipe folder (a server you add yourself named `cook` takes the place of the plugin's). Open your recipe folder in the client or set COOK_RECIPES_DIR, or the server cannot find your recipes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scale-recipe | 40 | Show a recipe for more or fewer servings without changing the file. |
| shopping-list | 37 | Build a shopping list from recipes or a meal plan, grouped by aisle and minus the pantry. |
| organize-collection | 33 | Folder layout, metadata audit, aisle and pantry config, whole-library checks. |
| export-recipe | 30 | Turn a recipe into Markdown, JSON, plain text or HTML. |
| cooklang-validation | 24 | Check a recipe, a folder or the whole collection for syntax errors and broken references. |
| cooklang-editing | 24 | Write a new recipe or edit and fix a .cook file. |
| recipe-search | 23 | Find recipes by ingredient, tag, cuisine, course or a remembered phrase. |
| recipe-import | 23 | Import a recipe from a URL, photos or pasted text and save it as a .cook file. |
| metadata | 23 | Add or fix YAML frontmatter (title, tags, servings, times), including bulk changes. |
| report-authoring | 22 | Custom Jinja reports and printouts with render_report. |
| nutrition-goals | 22 | Change a recipe or plan to hit nutrition targets. |
| meal-planning | 22 | Build or edit a .menu meal plan. |
| pantry | 21 | Track stock, expiry and low items, and answer what can be cooked with what is on hand. |
| nutrition-reports | 21 | Nutrition evaluation and screening of a recipe or plan. |
| create-recipe | 15 | Legacy 1.x name for cooklang-editing; renamed in the 2.x upgrade. |
| convert-recipe | 13 | Legacy 1.x name for recipe-import; renamed in the 2.x upgrade. |

The remaining 4 indexed listings range from 7 to 12 installs.

## Why This Matters for Hermes Agents

Recipe and meal data is a good fit for agents because it is structured, local and personal, but the format details (Cooklang syntax, YAML frontmatter, pantry config, aisle groups) are easy to get wrong by hand. This suite gives a Hermes agent exact rules for each task plus an MCP server that does the file work, so meal planning becomes a reliable local workflow instead of a free-text guess.

The hub-and-tools split matters for builders: the skills are the guidance, the Cook server is the mechanism, and the server reads, validates and writes your files locally with no account. Nutrition and photo import are the only paid surfaces, layered on top of a free local core.

The 20 indexed listings include six legacy 1.x names, which tells builders the index outruns the current skill set; a fresh install delivers 14 skills, not 20. The repo is honest about this in its upgrade notes, mapping each old name to its replacement.

## Usage

| You say | What happens |
|---|---|
| "Plan dinners for next week from my recipes" | meal-planning builds a .menu plan, then shopping-list turns it into a grouped list. |
| "What can I cook with what's in my pantry?" | pantry checks stock and suggests recipes that match what is on hand. |
| "Check my whole collection for broken references" | cooklang-validation scans the library and reports syntax errors and broken references. |
| "Import this recipe link" | recipe-import fetches the URL and saves it as a .cook file. |
| "Double this cake recipe" | scale-recipe shows scaled quantities without editing the saved file. |
| "How much protein is in this week's plan?" | nutrition-reports evaluates the plan's macros and checks targets. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cooklang/cooklang-skills/main/skills/scale-recipe/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cooklang/cooklang-skills/main/skills/shopping-list/SKILL.md | head -8
```

After installing, check the plugin server is running (in Claude Code, `/mcp` should show `plugin:cooklang:cook`) and that the skill is present in the agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scale-recipe | Pass | Pass | Pass |
| shopping-list | Pass | Pass | Pass |
| organize-collection | Pass | Pass | Pass |
| export-recipe | Warn | Pass | Pass |
| cooklang-validation | Pass | Pass | Warn |
| cooklang-editing | Pass | Pass | Warn |
| recipe-search | Pass | Pass | Pass |
| recipe-import | Pass | Pass | Warn |
| metadata | Pass | Pass | Pass |
| report-authoring | Pass | Pass | Pass |
| nutrition-goals | Pass | Pass | Pass |
| meal-planning | Pass | Pass | Pass |
| pantry | Pass | Pass | Pass |
| nutrition-reports | Pass | Pass | Pass |
| create-recipe | Pass | Pass | Pass |
| convert-recipe | Pass | Pass | Warn |
| meal-plan | Pass | Pass | Pass |
| validate-recipes | Pass | Pass | Pass |
| search-recipes | Pass | Pass | Pass |
| manage-pantry | Pass | Pass | Pass |

The sample covers 20 of 20 indexed listings with 55 Pass, 5 Warn and 0 Fail. The five Warn cells are export-recipe on Gen Agent Trust Hub and cooklang-validation, cooklang-editing, recipe-import and convert-recipe on Snyk. All 20 are knowledge guides plus a local MCP server that runs through npx, with remote calls only to cook.md for nutrition and import.

## Limitations

- Snapshot data, verified 2026-12-25: 431 combined installs across 20 indexed listings; 19 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- Six of the 20 indexed listings are 1.x names renamed in the 2.x upgrade (create-recipe, convert-recipe, meal-plan, validate-recipes, search-recipes, manage-pantry); their install counts are historical.
- Nutrition evaluation and photo or social import need cook.md Cook Basic or Cook Pro; everything else runs locally and free.
- The Cook server runs through npx, so Node.js is required; macOS and Linux builds exist, with no Windows build yet.
- The skills/ directory is a copy of cook-md/cook-mcp; edit the canonical skills there, not here, or the weekly drift check fails.

## Related

- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Chalk AI Plugins - Claude Code & Codex Marketplace Setup](/hermes/skills/catalog/chalk-ai-chalk-ai-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Open your recipe folder in the client or set COOK_RECIPES_DIR; otherwise the server cannot find your recipes.
- In Codex, add the server yourself with COOK_RECIPES_DIR set, because plugin servers cannot take env vars.
- Install all 14 skills together; they share the Cook server and reference each other for setup.
- Ask by outcome ("plan dinners and make the shopping list") and let the agent pick the skill.
- Try the three recipes in examples/sample-recipes/ before pointing the server at your own library.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
