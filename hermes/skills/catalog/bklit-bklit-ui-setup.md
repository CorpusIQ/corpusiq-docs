---
title: "Bklit UI - React Charts Skill Suite Setup"
description: "Setup guide for bklit/bklit-ui: 10.1K combined installs across 16 listings; Bklit React chart components plus monorepo contributor skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bklit-bklit-ui-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "react", "data visualization", "charts"]
---

# Bklit UI - Setup Guide

**Source:** [bklit/bklit-ui](https://www.skills.sh/bklit/bklit-ui) via skills.sh - 10.1K combined installs across 16 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)

**GitHub:** 2,141 stars, MIT license, `main` branch, last pushed 2026-12-11. Skills split across `.agents/skills/<name>/SKILL.md` (nine contributor skills plus shadcn and wiki-llms-text) and `skills/` (bklit-ui and bklit-ui-design); three indexed listings (wiki-llms-txt, bklit-ui-migrate, bklit-ui-vocabulary) have no directory in the current tree.

**Category:** React chart components and monorepo contributor workflow

**Quality Tier:** 🟡 Beta - 0 Fail cells and 3 Warn cells across 10 sampled verdicts (bklit-ui, add-x-tweet, and wiki-llms-txt warn on Snyk).

bklit/bklit-ui is an open-source React charts library distributed as a shadcn registry of customizable chart and utility components. The main skill walks an agent through installing, composing, theming, and animating the charts in a React or Next.js app, from line and bar charts to scatter, candlestick, radial, heatmap, sankey, and choropleth. Around it sit a styling-vocabulary skill and contributor skills for the bklit-ui monorepo itself.

The contributor half is monorepo-specific: unit-tests, turborepo, pr-open, bklit-ship, bklit-studio, bklit-studio-chart-performance, and bklit-playground guide work inside the repository. The chart components are MIT licensed, while Bklit Studio (the hosted playground) is proprietary under a separate LICENSE-STUDIO.md.

## Installation

```bash
# add a chart via the shadcn registry
npx shadcn@latest init
npx shadcn@latest add @bklit/line-chart
```

Install the skills via skills.sh:

```bash
npx skills add bklit/bklit-ui -g
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bklit-ui | 1,892 | Install, compose, theme, and animate Bklit UI charts in a React or Next.js app. |
| unit-tests | 779 | Guardrails for adding unit tests in bklit-ui without over-testing. |
| bklit-studio-chart-performance | 777 | Reusable Studio chart performance audit and fix workflow for sluggish charts. |
| turborepo | 770 | Turborepo monorepo guidance: task pipelines, caching, filtering, and CI optimization. |
| bklit-ship | 765 | Ship a chart or component from Studio prototype to production in packages/ui with docs and registry. |
| bklit-playground | 755 | Deprecated local /playground workflow, replaced by bklit-studio. |
| pr-open | 747 | Open a PR the bklit-ui way: hooks, ultracite, registry rebuild, test build, and a structured summary. |
| add-x-tweet | 745 | Add X (Twitter) testimonials to the bklit homepage from a status URL. |
| bklit-studio | 728 | Build, edit, tune, and prototype charts in Studio, the interactive playground. |
| wiki-llms-txt | 634 | No counterpart directory in the current tree; the repo ships the near-identical wiki-llms-text under .agents/skills/. |
| bklit-ui-design | 519 | Styling vocabulary for Bklit charts: patterns, squircle/rounded/3D bars, fades, and theme matching. |

The remaining 5 indexed listings range from 31 to 457 installs.

## Why This Matters for Hermes Agents

Chart code is where agents hallucinate the most: they invent props, misuse scales, or drop in a library's defaults and call it done. bklit-ui replaces that guessing with a single skill that covers every chart type and its composition, theming, and animation, and bklit-ui-design supplies the styling vocabulary (patterns, bar shapes, fades, loading looks) so the output matches the app's theme instead of the library's demo.

The contributor skills exist for the same reason at the repo level. A Hermes agent working inside the bklit-ui monorepo can run unit-tests guardrails, follow the turborepo conventions, and open a PR through pr-open's hooks, ultracite, registry rebuild, and production test build. bklit-ship then carries a chart from Studio prototype to production with docs and registry, closing the loop from idea to shipped component.

## Usage

| You say | What happens |
|---|---|
| "Add a line chart to my Next.js app" | bklit-ui walks through composing, theming, and animating the chart, or installs it via the shadcn registry. |
| "This chart feels sluggish in Studio" | bklit-studio-chart-performance audits and fixes pan, slider tick, and legend hover performance. |
| "Ship this chart component to production" | bklit-ship moves it from Studio prototype to packages/ui with docs and registry. |
| "Open a PR the bklit way" | pr-open runs hooks, ultracite, registry rebuild, and a production test build, then opens a structured PR. |
| "Add this tweet to the homepage testimonials" | add-x-tweet fetches username, avatar, and text and appends an entry to testimonials.ts. |
| "What chart styling matches my theme?" | bklit-ui-design supplies patterns, bar shapes, fades, and loading looks for the app theme. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/bklit/bklit-ui/main/skills/bklit-ui/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Three Warn cells across the sample (bklit-ui, add-x-tweet, and wiki-llms-txt on Snyk); the rest are all Pass.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bklit-ui | Pass | Pass | Warn |
| unit-tests | Pass | Pass | Pass |
| bklit-studio-chart-performance | Pass | Pass | Pass |
| turborepo | Pass | Pass | Pass |
| bklit-ship | Pass | Pass | Pass |
| bklit-playground | Pass | Pass | Pass |
| pr-open | Pass | Pass | Pass |
| add-x-tweet | Pass | Pass | Warn |
| bklit-studio | Pass | Pass | Pass |
| wiki-llms-txt | Pass | Pass | Warn |

The sample covers 10 of the 16 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 10,103 combined installs across 16 indexed listings; 2,141 GitHub stars; MIT; last pushed 2026-12-11. Counts drift over time.
- The chart components are MIT licensed, but Bklit Studio is proprietary (LICENSE-STUDIO.md), so do not redistribute Studio.
- Three indexed listings (wiki-llms-txt, bklit-ui-migrate, bklit-ui-vocabulary) have no directory in the current tree.
- The main bklit-ui skill targets React and Next.js; React Native and Expo support for line and area charts is beta.
- Several contributor skills are monorepo-only and require a bklit-ui repository checkout.

## Related

- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)
- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)
- [MattBX shadcn Skills - Discovery and Review Setup](/hermes/skills/catalog/mattbx-shadcn-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with bklit-ui for charts and bklit-ui-design for styling; use bklit-ui-vocabulary when you can't name the chart you want.
- Treat bklit-playground as deprecated; use bklit-studio for the chart development workflow.
- The shadcn registry install (`npx shadcn@latest add @bklit/line-chart`) is the library path; the skills.sh install brings the SKILL.md guidance.
- Contributor skills are monorepo-scoped, so install them in a bklit-ui checkout, not a consuming app.
- Re-check the three Snyk Warn skills (bklit-ui, add-x-tweet, wiki-llms-txt) before production use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
