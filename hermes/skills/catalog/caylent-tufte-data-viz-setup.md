---
title: "Tufte Data Viz Skill - Honest, High Data-Ink Charts Setup"
description: "caylent/tufte-data-viz: 0.4K combined installs; Tufte data visualization principles for clean charts across Recharts, ECharts and matplotlib."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/caylent-tufte-data-viz-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "data visualization", "tufte", "charts"]
---

# Tufte Data Viz - Setup Guide

**Source:** [caylent/tufte-data-viz](https://www.skills.sh/caylent/tufte-data-viz) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 259 stars, MIT license, `main` branch, last pushed 2026-11-19, single SKILL.md at the repo root with per-library rule files under `rules/`, 34 files.
**Category:** Data visualization (Tufte's principles applied across charting libraries)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

caylent/tufte-data-viz is an agent skill that applies Edward Tufte's data visualization principles when generating charts, plots and graphs, producing clean, honest, high-data-ink-ratio visuals across Recharts, ECharts, Chart.js, matplotlib, Plotly and D3/SVG. It extends Tufte with modern screen-first standards for accessibility, responsiveness and interactivity.

It is opinionated by design: it removes gridlines and legends, rejects pie charts and insists on serif fonts. It applies 22 rules in three tiers (static, screen-first, content and formatting), each backed by a per-library rule file plus runnable examples.

## Installation

```bash
npx skills add caylent/tufte-data-viz
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tufte-data-viz | 419 | Apply Tufte's 22 chart rules so generated charts are clean, honest and high-data-ink-ratio, across Recharts, ECharts, Chart.js, matplotlib, Plotly and D3/SVG. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Charts are easy to generate and easy to get subtly wrong: gridlines, legends, 3D bars and dual axes that add noise instead of signal. This skill gives a Hermes agent a concrete rule set (maximize data-ink, direct labels, range-frame axes, no 3D) so every chart it produces is defensible rather than decorative.

The rules are per-library, so an agent gets library-specific guidance (a matplotlib rule file, an ECharts theme, a Recharts component) instead of generic advice. Screen-first rules layer in WCAG contrast, dual encoding and reduced-motion respect, so the output is accessible as well as clean.

## Usage

| You say | What happens |
|---|---|
| "Make a clean line chart of this data" | Applies direct labels, a range-frame axis and peak annotation instead of a default grid. |
| "Clean up this bar chart" | Sorts bars by value, adds direct labels and highlights the leader, dropping the legend. |
| "Do this in matplotlib" | Loads the matplotlib rule file and applies the Tufte style in Python. |
| "Add dark mode to my chart" | Applies an intentional desaturated palette instead of inverting the colors. |
| "Make my scatter plot accessible" | Dual-encodes with shape and color so data is distinguishable without color. |
| "Turn these numbers into a chart" | Checks first whether a sentence or table says it better, per the content rules. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/caylent/tufte-data-viz/main/SKILL.md | head -8
```

After installing, confirm the SKILL.md is present and read its frontmatter for the trigger wording. The repository also ships a live demo at caylent.github.io/tufte-data-viz.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tufte-data-viz | Pass | Pass | Pass |

The single sampled skill carries 3 Pass across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 419 combined installs across 1 indexed listing; 259 GitHub stars; MIT; last pushed 2026-11-19. Counts drift over time.
- Opinionated by design: it enforces Tufte's philosophy, removing gridlines, legends and pie charts; not for total creative freedom.
- One indexed listing only; the security sample covers 1 of 1 skills.
- The SKILL.md sits at the repo root rather than under a `skills/` folder, a single-skill layout.

## Related

- [Dataviz Skills - Charts and Data Visualization Setup](/hermes/skills/catalog/holtzy-dataviz-skills-setup)
- [D3.js Visualization Skill - Interactive Charts Setup](/hermes/skills/catalog/chrisvoncsefalvay-claude-d3js-skill-setup)
- [AntV Chart Visualization Skills - Data to Charts](/hermes/skills/catalog/antvis-chart-visualization-setup)
- [AG Grid Skills - Grid, Charts and Studio Agent Setup](/hermes/skills/catalog/ag-grid-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let it remove the chartjunk; the result is cleaner than a default-styled chart.
- Pair it with a specific library request so the right rule file loads.
- Check the before-and-after images in the repo to calibrate what the rules change.
- Use the live demo to preview Tufte vs default styling before committing to it.
- For interactive charts, lean on the screen-first rules (accessibility, reduced motion, dark mode).

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
