---
title: "mviz - AI Chart and Report Builder Setup"
description: "matsonj/mviz: 0.4K combined installs across 1 listing; compact JSON specs rendered to static HTML and PDF analysis reports."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/matsonj-mviz-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "data visualization", "charts", "reports"]
---

# mviz - Setup Guide

**Source:** [matsonj/mviz](https://www.skills.sh/matsonj/mviz) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 227 stars, no LICENSE file (README states MIT), `main` branch, last pushed 2026-12-16, a single SKILL.md at the repo root (10 files in tree).
**Category:** AI data visualization / report builder
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

matsonj/mviz is a chart and report builder designed for use by AI: it turns compact JSON or markdown chart specs into static HTML and PDF reports rendered with ECharts. Instead of writing 50-100 lines of chart boilerplate, an agent emits a short spec that expands into a full artifact with light and dark modes and a theme toggle.

Reports are driven by a 16-column grid with 17 chart types and 8 UI components (KPI, delta, table, note and more). Data comes from an MCP server such as MotherDuck or local DuckDB, and the CLI renders a markdown report file to HTML or validates it with lint mode.

## Installation

Install the skill with the skills.sh listing command, or clone the repo and work from it:

```bash
npx skills add matsonj/mviz
```

For Claude Web or Desktop, download `mviz.skill` from the gist linked in the README and add it to project knowledge. The CLI runs via npx and needs Node.js 24.12+:

```bash
npx mviz dashboard.md -o output.html
npx mviz --lint dashboard.md
```

Connect data through a MotherDuck MCP server or a local DuckDB MCP server, or load CSV files directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mviz | 368 | Render compact JSON and markdown chart specs into static HTML and PDF analysis reports with ECharts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most analysis is point-in-time and highly contextual: it drives one decision and is never reused. Traditional BI tools optimize for reusability and get in the way, while mviz optimizes for speed, so an agent can query data, visualize, refine and share a static report without standing up any infrastructure.

For Hermes agents the fit is the token-lean spec format. A report is a markdown file with chart blocks carrying a small JSON spec, and the CLI expands it to a self-contained HTML artifact. That means the agent reasons over compact specs while the human gets a polished, printable report.

## Usage

| You say | What happens |
|---|---|
| "Use mviz to report on this analysis" | Generates a polished HTML report from the data explored. |
| "Change that bar chart to a line chart" | Swaps the chart type in the spec. |
| "Show two charts side by side at size=[8,6] each" | Lays charts out in the 16-column grid. |
| `npx mviz dashboard.md -o output.html` | Renders the report to HTML (the -o flag is required). |
| `npx mviz --lint dashboard.md` | Validates the spec without generating output. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `main` branch and carries the `mviz` name:

```bash
curl -fsSL https://raw.githubusercontent.com/matsonj/mviz/main/SKILL.md | head -8
```

The repo also ships a JSON schema (schema/), a chart-type reference (reference/chart-types.md), Best_practices.md, sample reports and light/dark mode screenshots.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mviz | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings. mviz passes the Gen Agent Trust Hub and Socket, but carries a Fail on Snyk. Treat the Snyk Fail as blocking for production use until you review the specific findings on the skills.sh security page.

## Limitations

- Snapshot data, verified 2026-12-16: 368 combined installs across 1 indexed listing; 227 GitHub stars; no LICENSE file; last pushed 2026-12-16. Counts drift over time.
- No LICENSE file in the tree even though the README states MIT; treat reuse terms as unconfirmed.
- Snyk verdict is Fail, so review the specific findings before production use.
- The CLI needs Node.js 24.12+ and the `-o` output flag is mandatory.
- Data access depends on an MCP server (MotherDuck or DuckDB); direct CSV loads are limited by context size.

## Related

- [D3.js Visualization Skill - Interactive Charts Setup](/hermes/skills/catalog/chrisvoncsefalvay-claude-d3js-skill-setup)
- [AntV Chart Visualization Skills - Data to Charts](/hermes/skills/catalog/antvis-chart-visualization-setup)
- [Markdown Viewer Skills - Diagrams, Charts and Cards Setup](/hermes/skills/catalog/markdown-viewer-skills-setup)
- [Lightdash Skills - Agentic BI and Analytics Setup](/hermes/skills/catalog/lightdash-lightdash-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Reference external JSON or CSV files with `file=` instead of embedding large specs, so context stays small.
- Use `size=auto` to let mviz compute grid dimensions, or `size=[cols,rows]` for explicit layout.
- Pipe DuckDB query output to CSV (`duckdb -csv -c "..." > data/monthly.csv`) and reference it from chart blocks.
- Run `npx mviz --lint` in CI to validate specs before rendering.
- For chart types not in the compact bundle, point the agent at the TypeScript source in the repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
