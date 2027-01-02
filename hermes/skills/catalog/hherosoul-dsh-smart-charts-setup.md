---
title: "Smart Charts - Setup Guide"
description: "hherosoul/dsh-smart-charts: 0.5K combined installs across 1 listing; turns data files into offline interactive ECharts HTML charts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hherosoul-dsh-smart-charts-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "data visualization", "echarts", "charts"]
---

# Smart Charts - Setup Guide

**Source:** [hherosoul/dsh-smart-charts](https://www.skills.sh/hherosoul/dsh-smart-charts) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 23 stars, MIT license, `main` branch, last pushed 2026-09-29, one skill at `skills/smart-charts/SKILL.md` with scripts, references and ECharts assets, 36 files.
**Category:** Data visualization (data files to interactive ECharts HTML charts)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

hherosoul/dsh-smart-charts is a DeepSeek Harness plugin that turns a tabular data file into standalone interactive ECharts HTML. The single smart-charts skill supports 32 chart types, three themes, a `--profile` data read, and fully offline rendering with no CDN.

Generation runs entirely locally: ECharts JavaScript is bundled under `assets/` and inlined into every HTML file, and any LLM-written transform code passes a three-layer sandbox (blocklist, AST allowlist and safe builtins) before it runs. The same skill is also published on Tencent SkillHub.

## Installation

The README installs through the DeepSeek Harness plugin system. First install may fail because pnpm 10 refuses to run git dependency build scripts; add the package to the profile's allowlist and retry:

```bash
dsh plugin --profile web add github:hherosoul/dsh-smart-charts
```

```yaml
allowBuilds:
  dsh-smart-charts: true
```

```bash
dsh plugin --profile web add github:hherosoul/dsh-smart-charts
```

The README carries no `npx skills add` line. The skills.sh listing command is `npx skills add hherosoul/dsh-smart-charts`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| smart-charts | 526 | Turn a CSV, TSV, TXT, XLSX, XLS or JSON file into standalone interactive ECharts HTML with 32 chart types, three themes and offline rendering. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Hermes agent that needs a chart from a spreadsheet usually has two bad options: write fragile hand-rolled chart code, or call a CDN or a hosted chart service. This skill removes both constraints by rendering fully offline and embedding a fact sheet (a stats summary plus data preview) in every chart, so the agent can read the data itself and decide what to plot.

The sandboxed transform path matters for trust: when the model writes pandas cleanup code, it is validated before execution and a structured error with a suggestion is returned, so the agent can correct itself without a human in the loop.

## Usage

| You say | What happens |
|---|---|
| "Chart sales.csv as a bar chart" | Loads smart-charts and renders a standalone interactive bar chart HTML. |
| "Show me what this dataset looks like before charting" | Runs the `--profile` data read and returns per-column dtype, cardinality, missing rate and candidate insights. |
| "Make a dark-theme dashboard from this Excel file" | Parses the sheet and renders with the dark theme preset. |
| "Clean these columns and re-plot" | Uses `--transform-code` to run sandboxed pandas transforms, then re-renders. |
| "Generate a map of these regions" | Uses the built-in China or world GeoJSON for an offline map chart. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hherosoul/dsh-smart-charts/main/skills/smart-charts/SKILL.md | head -8
```

After installing, run `python skills/smart-charts/scripts/cli.py --doctor` to check the Python dependency matrix before the first chart.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| smart-charts | Warn | Warn | Pass |

The single listing carries Warn on Gen Agent Trust Hub and Socket and Pass on Snyk. Check the skills.sh security page for the specific finding before relying on the transform sandbox in production.

## Limitations

- Snapshot data, verified 2027-01-01: 526 combined installs across 1 indexed listing; 23 GitHub stars; MIT; last pushed 2026-09-29. Counts drift over time.
- Rendering needs Python 3.11 or newer plus the pandas, numpy, openpyxl and xlrd dependencies.
- Single files are capped at 100 MB (50 MB recommended); databases, streaming and nested JSON beyond one level are unsupported.
- Map charts finer than province or country level need a self-supplied GeoJSON file.
- The two security Warn cells are unreviewed in this snapshot; verify them before production use.

## Related

- [AntV Chart Visualization Skills - Data to Charts](/hermes/skills/catalog/antvis-chart-visualization-setup)
- [Dataviz Skills - Charts and Data Visualization Setup](/hermes/skills/catalog/holtzy-dataviz-skills-setup)
- [Tufte Data Viz Skill - Honest, High Data-Ink Charts Setup](/hermes/skills/catalog/caylent-tufte-data-viz-setup)
- [mviz - AI Chart and Report Builder Setup](/hermes/skills/catalog/matsonj-mviz-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `--profile` first when the user has not said what to chart; it lets the agent pick the chart type from the data.
- Use `--dry-run` to compute statistics without rendering while deciding what to plot.
- Fix the pnpm allowlist once at install time rather than retrying the same failing command.
- Review the embedded fact sheet in each chart before presenting it; it keeps the agent's read honest.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
