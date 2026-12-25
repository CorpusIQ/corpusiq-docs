---
title: "Apple Health Analyst - Health Export Analyzer Setup"
description: "ruochenlyu/apple-health-analyst: 0.1K combined installs across 1 listing; privacy-conscious Apple Health export analyzer with bilingual reports."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ruochenlyu-apple-health-analyst-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "apple health", "health data", "training", "bilingual"]
---

# Apple Health Analyst - Setup Guide

**Source:** [ruochenlyu/apple-health-analyst](https://www.skills.sh/ruochenlyu/apple-health-analyst) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 66 stars, MIT license, `main` branch, last pushed 2026-10-26, one skill in `.agents/skills/apple-health-analyst/SKILL.md` plus a TypeScript CLI, 129 files.
**Category:** Personal health data analysis (Apple Health export)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

ruochenlyu/apple-health-analyst analyzes an Apple Health export locally, producing complementary health and multi-sport training reports with cross-metric reasoning, long-term trends and offline HTML output. It is not a dashboard: it places records in personal long-term context, keeping association distinct from causation and avoiding any false-precision health score.

The skill runs a local prepare-to-render pipeline and generates bilingual reports, in English or Chinese, based on the user's language. The single indexed listing is sampled clean across Socket and Snyk, with a Warn in the Gen Agent Trust Hub.

## Installation

```bash
npx skills add RuochenLyu/apple-health-analyst
```

The skill activates automatically when you mention Apple Health analysis, and can be invoked explicitly with `/apple-health-analyst` in Claude Code or `$apple-health-analyst` in Codex. The package also ships a standalone CLI for deterministic prepare and render steps:

```bash
npx apple-health-analyst prepare /path/to/Export.zip --lang en --out ./output
npx apple-health-analyst render --insights ./output/insights.json --narrative ./output/report.llm.json --with-cross-link --out ./output
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| apple-health-analyst | 121 | Analyzes an Apple Health export ZIP locally into bilingual health and multi-sport training reports. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A raw Apple Health export is too large to fit into context, and dumping XML into an agent produces shallow or wrong conclusions. This skill routes the work through a local CLI that parses and structures the data first, then lets the agent write the narrative on top of deterministic insights, so the agent reasons about patterns instead of raw records.

For builders it models a good division of labor: deterministic steps (parse, normalize, dedupe, compute cross-metrics) run locally with no telemetry, while the language model only writes the narrative. The health and training reports are cross-linked, bilingual, and rendered as a single offline HTML file with inline CSS and SVG charts.

## Usage

| You say | What happens |
|---|---|
| "Analyze my Apple Health export at /path/to/export.zip" | Runs the prepare, narrative and render pipeline and returns both reports. |
| "Only generate the health report" | Skips the training render and returns the health report alone. |
| "Only generate the training report" | Skips the health render and returns the training report alone. |
| "Prioritize boxing in my training report" | Returns both reports with boxing prioritized in the training narrative. |
| "Write my report in Chinese" | Detects the language and renders the report in Chinese. |
| "Do sleep and recovery move together?" | Reads cross-metric patterns and reports the association with caveats. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/RuochenLyu/apple-health-analyst/main/.agents/skills/apple-health-analyst/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory. You can also run the CLI prepare step directly to confirm the pipeline works before asking the agent for a narrative.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| apple-health-analyst | Warn | Pass | Pass |

The single sampled listing carries 2 Pass, 1 Warn and 0 Fail, with the Warn in the Gen Agent Trust Hub and clean Socket and Snyk verdicts. Health data is sensitive, so read PRIVACY.md before use: raw ZIP and XML parsing stay local with no telemetry, but structured JSON may be processed by a hosted model if one writes the narrative.

## Limitations

- Snapshot data, verified 2026-12-25: 121 combined installs across 1 indexed listing; 66 GitHub stars; MIT; last pushed 2026-10-26. Counts drift over time.
- It does not provide medical diagnoses or treatment recommendations.
- ECG waveforms and GPS routes are counted but not analyzed.
- Step count and distance are not merged across devices.
- The narrative JSON step still requires an AI agent or a manually authored file; the CLI only handles prepare and render.
- If a hosted model writes the narrative, the structured JSON may be processed by that provider; see PRIVACY.md.

## Related

- [Terra API Skills - Health Data Integration Setup](/hermes/skills/catalog/tryterra-agent-skills-setup)
- [Health Coach - AI Health Management Skill Setup](/hermes/skills/catalog/h1an1-health-coach-setup)
- [Agent Oura - Oura Ring Health Data Skill](/hermes/skills/catalog/jjenkins-agent-oura-setup)
- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Export from the iPhone Health app first: profile picture, Export All Health Data, then Save to Files or AirDrop.
- Generate both reports by default; they are cross-linked in the topbar and share one prepare pass.
- Naming a sport without saying "only" still produces both reports and prioritizes that sport.
- Use the CLI prepare step to confirm parsing before asking the agent for a narrative.
- Keep health data local; read PRIVACY.md before connecting any hosted model to the narrative step.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
