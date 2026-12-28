---
title: "Stock Qualitative Analysis Skill - Setup Guide"
description: "fakehank/stock_qualitative_analysis_skills: 0.1K combined installs across 1 listing; buy-side qualitative stock analysis reports from SEC filings."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fakehank-stock-qualitative-analysis-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "stock analysis", "sec filings", "investing"]
---

# Stock Qualitative Analysis - Setup Guide

**Source:** [fakehank/stock_qualitative_analysis_skills](https://www.skills.sh/fakehank/stock_qualitative_analysis_skills) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 28 stars, no LICENSE file, `main` branch, last pushed 2026-01-16, a single `SKILL.md` at the repository root plus `references/`, `scripts/` and `assets/`, 27 files.
**Category:** Buy-side qualitative stock analysis
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

fakehank/stock_qualitative_analysis_skills is a single skill for producing buy-side style qualitative stock analysis reports from SEC filings and other public sources. It enforces strict citations, comprehensive section coverage and explicit placeholders for missing evidence.

The skill ships modular scripts for SEC EDGAR fetching, local PDF ingestion and manifest building, plus an HTML 10-K section extractor for faster analysis.

## Installation

Place the `stock-qualitative-analysis/` folder in the skills directory your agent scans; for Claude Code, Codex or OpenCode, use the tool's configured skills path and keep the folder name matching `stock-qualitative-analysis`. The README carries no `npx skills add` line; `npx skills add fakehank/stock_qualitative_analysis_skills` is the skills.sh listing command.

Prepare sources with the bundled Python scripts:

```bash
python3 scripts/ingest_local_pdfs.py --folder <local_pdf_dir> --out ./cache/source_manifest.json
python3 scripts/fetch_sec_edgar.py --ticker AAPL --form 10-K 10-Q --start 2022-01-01 --out ./cache/sec_edgar
python3 scripts/build_source_manifest.py --ticker AAPL --forms 10-K 10-Q --start 2022-01-01 --sec-out ./cache/sec_edgar --out ./cache/source_manifest.json
python3 scripts/extract_sec_html_sections.py --html <path/to/10k.htm> --items 1,1a,7,7a,8 --out-dir ./cache/sections
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| stock-qualitative-analysis | 150 | Buy-side qualitative stock analysis reports from SEC filings with strict citations and placeholders. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Qualitative stock analysis fails in predictable ways: claims without sources, missing sections, and confident statements where the evidence is absent. This skill encodes the discipline instead, requiring citations for every claim and an explicit placeholder wherever a source is missing, which keeps an agent honest about what it actually found.

The modular acquisition path matters for agents that run in constrained environments. SEC EDGAR fetching, local PDF ingestion and manifest building are separate scripts, and the offline mode falls back to local files when the network is blocked, so a report can still be produced without live access.

The skill also fixes the language-shift problem: an English query produces an English report while preserving the template structure, so a Hermes agent gets a consistent deliverable regardless of how the question was phrased.

## Usage

| You say | What happens |
|---|---|
| "Analyze AAPL's latest 10-K" | Loads stock-qualitative-analysis, fetches SEC filings, extracts sections and fills the report template with citations. |
| "Build a report from local PDFs" | Ingests local PDFs into a manifest and generates the report offline. |
| "Validate my report" | Runs scripts/validate_report.py to check the required headings. |
| "Give me a buy-side view of this company" | Produces a qualitative report with explicit placeholders where evidence is missing. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/fakehank/stock_qualitative_analysis_skills/main/SKILL.md | head -8
```

After installing, confirm the folder is named `stock-qualitative-analysis` in the agent's skills directory and read the SKILL.md frontmatter for the execution rules.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| stock-qualitative-analysis | Warn | Pass | Warn |

The single listing sampled carries 1 Pass and 2 Warn cells: Socket Pass, with Warn on the Gen Agent Trust Hub and Snyk. No Fail cells.

## Limitations

- Snapshot data, verified 2026-12-27: 150 combined installs across 1 indexed listing; 28 GitHub stars; no LICENSE file; last pushed 2026-01-16. Counts drift over time.
- The README's License section is a placeholder ("Add your license terms here"); there is no LICENSE file in the tree.
- The skill does not provide investment advice or price targets, and real-time data requires user verification.
- Section filling depends on available sources; missing data is marked explicitly.
- The skill is inspired by noho/learning_notes, which the README credits as the source of many practices.

## Related

- [UZI Skill - Stock Deep Analysis Setup](/hermes/skills/catalog/wbh604-uzi-skill-setup)
- [China A-Share Research Skills - Agent Workflow Setup](/hermes/skills/catalog/spikehongg-china-stock-research-skills-setup)
- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)
- [AI Berkshire Skills - Value Investing Setup](/hermes/skills/catalog/ai-berkshire-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer local PDFs first when filings are available; the offline path avoids SEC fetch limits.
- Set `SEC_USER_AGENT` with comma-separated agents when Cloudflare or SSL blocks the fetch.
- Review `assets/report-template.md` and `references/validation-checklist.md` before trusting the output.
- Treat the output as analysis, not investment advice; the skill says so itself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
