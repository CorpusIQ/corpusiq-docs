---
title: "Dataviz Skills - Charts and Data Visualization Setup"
description: "holtzy/dataviz-skills: 0.3K combined installs across 8 listings; data visualization skills for charts, color and chart critique."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/holtzy-dataviz-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "data visualization", "charts", "matplotlib"]
---

# Dataviz Skills - Setup Guide

**Source:** [holtzy/dataviz-skills](https://www.skills.sh/holtzy/dataviz-skills) via skills.sh - 0.3K combined installs across 8 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 262 stars, MIT license, `main` branch, last pushed 2026-12-09, skills at the repo root (`d3/SKILL.md`, `roast-my-chart/SKILL.md` and others) with 37 files.
**Category:** Data visualization (charts, color, critique)
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 22 Pass, 2 Warn, 0 Fail.

These AI skills for data visualization, by Yan Holtz, cover both the technical side (clean, idiomatic chart code) and the aesthetic side (chart choice, color and polish). Each skill is a Markdown file that follows the open Agent Skills standard, so any agent that reads SKILL.md can use it.

The set spans three plotting stacks (D3 for React, ggplot2 for R, Matplotlib for Python), a project scaffolder, an inspiration search across curated dataviz galleries, and a roast-my-chart critic built on the 61 Data to Viz caveat flashcards.

## Installation

The README offers an `npx skills add` install:

```bash
npx skills add holtzy/dataviz-skills
```

Add `--skill roast-my-chart` to install one skill, and `--global` to install for all projects. Alternatively, clone the repo and copy the skill folders you want into your tool's skills folder (for example `cp -r dataviz-skills/roast-my-chart ~/.claude/skills/`), or use the Claude Code marketplace:

```text
/plugin marketplace add holtzy/dataviz-skills
/plugin install dataviz-skills@dataviz-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| roast-my-chart | 68 | Review a finished chart, plot or dashboard against the 61 Data to Viz caveat flashcards. |
| inspiration | 61 | Find 3 to 5 published chart references to borrow form, annotation, palette and layout from. |
| matplotlib | 52 | Create, improve or reproduce Matplotlib charts with deliberate styling, typography and maps. |
| ggplot2 | 51 | Generate, review or refactor ggplot2 R code following an opinionated set of best practices. |
| d3 | 43 | Build, fix or animate D3.js charts inside a React or Next.js app. |
| new-dataviz-project | 33 | Scaffold a new web dataviz project with React, D3, shadcn/ui, Tailwind and GitHub Pages deploy. |
| color | 8 | Color guidance for charts; no counterpart in the current repo tree and no SKILL.md description. |
| chart-type | 8 | Chart-type selection guidance; no counterpart in the current repo tree and no SKILL.md description. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Chart code is easy to generate and easy to get subtly wrong, and the wrong kind of error is invisible in the code itself: the chart renders, but it misleads. These skills attack that failure mode from both ends, with library-specific skills for clean code and a roast-my-chart critic that checks the finished visual against a known list of caveats.

The inspiration skill is the most unusual part. Instead of letting the agent pick the first default chart, it forces a search across curated galleries before any code is written, so the agent borrows ideas from real published work rather than regenerating the same generic plot.

For a Hermes agent that produces reports or dashboards, the roast-my-chart pass is a cheap quality gate: run it on any chart before it ships, and it returns a prioritized list of what to fix.

## Usage

| You say | What happens |
|---|---|
| "What is wrong with my chart?" | Uses roast-my-chart to flag misleading axes, wrong chart type and color issues. |
| "Make a map of X" | Uses inspiration to find published map references before any plotting code runs. |
| "Build a barplot in D3 for my React app" | Uses the d3 skill to split D3 math from React rendering and handle responsiveness. |
| "Improve this Matplotlib figure" | Uses matplotlib to restyle, annotate and fix the layout of the Python chart. |
| "Refactor this ggplot2 code" | Uses ggplot2 to align the R code with opinionated best practices. |
| "Scaffold a new dataviz project" | Uses new-dataviz-project to set up the React and D3 stack with a default barplot. |
| "Review this dashboard before we publish" | Runs roast-my-chart on the dashboard and returns a prioritized fix list. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/holtzy/dataviz-skills/main/roast-my-chart/SKILL.md | head -12
```

After installing, confirm the copied folder contains the skill's SKILL.md and any references it cites, then run roast-my-chart against a chart you know to see the report shape.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| roast-my-chart | Pass | Pass | Warn |
| inspiration | Pass | Pass | Warn |
| matplotlib | Pass | Pass | Pass |
| ggplot2 | Pass | Pass | Pass |
| d3 | Pass | Pass | Pass |
| new-dataviz-project | Pass | Pass | Pass |
| color | Pass | Pass | Pass |
| chart-type | Pass | Pass | Pass |

The sample covers 8 of 8 indexed listings. Two skills carry a Snyk Warn (roast-my-chart and inspiration) and no skill carries a Fail; everything else passes all three scanners. The inspiration skill fetches from external galleries and the repo ships a Python search script, so review that script before use.

## Limitations

- Snapshot data, verified 2026-12-22: 324 combined installs across 8 indexed listings; 262 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- Two indexed listings, color and chart-type, have no counterpart in the current repo tree and no published SKILL.md description; treat them as unverified names pending your own review.
- The skills live at the repo root rather than under a `skills/` subfolder, so manual installs copy `d3/`, `ggplot2/` and similar top-level folders.
- The inspiration skill depends on external galleries (dataviz-inspiration.com and Dataviz Index), so its results rely on those services staying available.
- The roast-my-chart skill embeds a copy of the Data to Viz caveat flashcards under its own LICENSE file, separate from the repo's MIT license.

## Related

- [AntV Chart Visualization Skills - Data to Charts](/hermes/skills/catalog/antvis-chart-visualization-setup)
- [Data Animation Skills - Charts That Move](/hermes/skills/catalog/iart-data-animation-skills-setup)
- [React Router Skills - Data and Framework Modes](/hermes/skills/catalog/react-router-agent-skills-setup)
- [60s Skills - Chinese News, Weather and Trends](/hermes/skills/catalog/60s-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run roast-my-chart as a publish gate on every chart or dashboard, not just the ones that look off.
- For a one-line request like "make a map of X", let inspiration search the galleries first so the output is not a generic default.
- Pick the stack-specific skill for the code and keep the aesthetic checks separate; d3, ggplot2 and matplotlib each know their own idioms.
- The inspiration skill fires even before data fetching, so load it at the start of any visualization task, not after the chart exists.
- For a new project, use new-dataviz-project instead of assembling React, D3 and shadcn/ui by hand.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
