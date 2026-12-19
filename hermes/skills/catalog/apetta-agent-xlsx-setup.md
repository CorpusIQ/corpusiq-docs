---
title: "Agent-XLSX - Excel CLI for Agents Setup"
description: "apetta/agent-xlsx: 0.8K combined installs across 1 indexed listing; an Excel CLI skill for reading, writing and analyzing spreadsheets with agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/apetta-agent-xlsx-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "excel", "spreadsheets", "data extraction", "cli"]
---

# Agent-XLSX - Setup Guide

**Source:** [apetta/agent-xlsx](https://www.skills.sh/apetta/agent-xlsx) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 10 stars, Apache-2.0 license, `main` branch, last pushed 2026-03-29, one skill at `skills/agent-xlsx/` with a Python CLI under `src/agent_xlsx/` (103 files).
**Category:** Spreadsheet tooling / Excel CLI for agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Apetta/agent-xlsx gives LLM agents the same understanding of an Excel workbook a human gets by opening it in Excel: structure, data, formatting, charts, formulas, VBA and visual layout, all through a single CLI that returns token-efficient JSON. It is built around Agent Experience (AX): progressive disclosure, speed, and minimal tokens per round-trip.

The CLI uses a multi-backend architecture: Polars plus fastexcel for fast data reads, openpyxl for metadata and writes, Aspose.Cells for cross-platform rendering, xlwings for Excel-fidelity rendering, LibreOffice as a free fallback, and oletools for VBA analysis. A single skill wraps the whole command set.

## Installation

Install the agent skill:

```bash
npx skills add apetta/agent-xlsx
```

Install the CLI itself. Zero-install via uvx:

```bash
uvx agent-xlsx probe report.xlsx
```

Global install:

```bash
uv tool install agent-xlsx
```

Or via pip: `pip install agent-xlsx` (also `pipx install agent-xlsx`). Screenshot, recalc and objects use Aspose.Cells, a proprietary third-party library not covered by the Apache-2.0 license; set an Aspose license for production without watermarks, or install LibreOffice as a free rendering fallback.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-xlsx | 798 | Interact with Excel files (.xlsx, .xlsm, .xlsb, .xls, .ods): read, write, format, screenshot, export, VBA analysis and sheet management. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Spreadsheets are a steady source of friction for agents because the standard libraries are designed for humans writing Python, not for an agent building understanding incrementally. openpyxl allocates a Python object per cell, which explodes memory on large workbooks, and a naive read wastes tokens on data the agent never uses.

Agent-xlsx solves that with a three-part design: progressive disclosure (probe, then screenshot, then read, then inspect), a Polars plus fastexcel data path that is 7-10x faster than openpyxl with zero-copy Arrow transfer, and token-efficient JSON with aggregation over enumeration. The result is an agent that can understand a workbook in one or two round-trips instead of ten.

For a builder, the worth is two-fold: a robust, test-backed CLI for workbook work, and a clean reference for how to design agent-facing tool output (capped lists, counts, structured error suggestions) rather than dumping raw results.

## Usage

| You say | What happens |
|---|---|
| "Read this workbook" | probe returns sheet names, dimensions and headers as lean JSON. |
| "Search for revenue across all sheets" | search returns matches with sheet, column, row and value. |
| "Show me what the Sales sheet looks like" | screenshot renders the sheet to a PNG via the best available engine. |
| "Export this sheet to CSV" | export writes the sheet as CSV, JSON or Markdown. |
| "Are there formula errors in this file?" | recalc --check-only scans for #REF! and #DIV/0! errors. |
| "What VBA macros does this workbook contain?" | vba --list extracts macros for review, with a security check. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/apetta/agent-xlsx/main/skills/agent-xlsx/SKILL.md | head -12
```

After installing, confirm the CLI is reachable with `agent-xlsx --help`, then run `agent-xlsx probe <file>` on a sample workbook before using it on real data.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-xlsx | Pass | Pass | Warn |

The single indexed listing passes the Gen Agent Trust Hub and Socket, with a Warn on Snyk. Note the CLI depends on the proprietary Aspose.Cells library, which carries its own commercial license and EULA separate from the project's Apache-2.0 license.

## Limitations

- Snapshot data, verified 2026-12-19: 798 combined installs across 1 indexed listing; 10 GitHub stars; Apache-2.0 license; last pushed 2026-03-29. Counts drift over time.
- Aspose.Cells is proprietary, commercially licensed software not covered by the project's Apache-2.0 license; without a license it runs in evaluation mode with watermarks and a 100-file-per-session limit.
- The repo last pushed 2026-03-29, so it is effectively frozen; file-format support reflects that date.
- Screenshot and recalc need a rendering engine (Aspose, Excel or LibreOffice); the data-only commands need no extra dependency.
- The skill carries a Snyk Warn verdict; review it before production use.

## Related

- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)
- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Probe first, then drill down: `probe`, then `screenshot`, then `read`, then `inspect`.
- Use the Polars plus fastexcel path for big workbooks; it is 7-10x faster than openpyxl.
- Set an Aspose license (`agent-xlsx license --set`) to remove watermarks in production screenshots.
- Prefer `--output` when writing so the original workbook is preserved.
- Run `vba --security` on macro workbooks before executing anything.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
