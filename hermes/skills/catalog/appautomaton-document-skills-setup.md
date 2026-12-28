---
title: "AppAutomaton Document Skills - PDF and Office Setup"
description: "appautomaton/document-skills: 4.3K combined installs across 4 listings; Claude Code and Codex skills for PDF, Excel, Word and PowerPoint manipulation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/appautomaton-document-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "document processing", "pdf", "excel", "office"]
---

# AppAutomaton Document Skills - Setup Guide

**Source:** [appautomaton/document-skills](https://www.skills.sh/appautomaton/document-skills) via skills.sh - 4.3K combined installs across 4 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 198 stars, MIT license, `master` branch, last pushed 2026-10-15, one skill per top-level folder (docx, pdf, pptx, xlsx) each with a SKILL.md plus references and helper scripts, 156 files.
**Category:** Document manipulation (PDF, Word, Excel and PowerPoint creation, editing, forms, formulas and tracked changes)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 11 Pass, 1 Warn, 0 Fail.

appautomaton/document-skills adapts Anthropic's document skills into Claude Code and Codex skills for the four office formats. Each skill covers one format end to end: extraction, fillable and flat forms, formulas, tracked changes, and building decks from HTML slides. Helper scripts per format (fillable-field extraction, PDF-to-image conversion, OOXML pack/unpack/render, spreadsheet recalculation) sit alongside each SKILL.md.

The repository also carries an English and a Chinese README and an OOXML schema bundle for docx and pptx. Note that the README fetched during the sweep returned a 503 Varnish error, so install commands are not taken from it (see Installation).

## Installation

The GitHub README fetched during the sweep returned a 503 error, so it carries no install commands of its own. The skills.sh listing command for this source is the only one recorded here:

```bash
npx skills add appautomaton/document-skills
```

After installing, confirm the four skill folders are present in the agent's skills directory and read each SKILL.md frontmatter for its trigger wording.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xlsx | 1,356 | Create, edit, analyze and recalculate Excel workbooks with live formulas, formatting and charts. |
| docx | 1,335 | Create, edit, review and read Word documents including tracked changes, comments, footnotes and tables. |
| pptx | 883 | Create, edit and analyze PowerPoint decks, building new decks from HTML slides or filling a template. |
| pdf | 737 | Read, create, fill and transform PDFs, including OCR, fillable and flat forms, and merging or splitting. |

All 4 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Document work is a high-frequency agent task, and getting it wrong corrupts files people rely on. This suite gives a Hermes agent exact, per-format procedures for the four office formats: reading tracked changes in Word, filling forms in PDF, recalculating formulas in Excel, and building decks from HTML. Each skill ships helper scripts, so the agent manipulates files programmatically instead of guessing at OOXML structure. Because the skills were adapted from Anthropic's own document skills, the wording and structure are familiar to Claude-family agents and transfer cleanly to Hermes. Builders who need reliable file output with no hallucinated API calls benefit most. The one-folder-per-format layout means you install only the formats your jobs touch.

## Usage

| You say | What happens |
|---|---|
| "Extract the text and tables from this PDF" | Loads pdf and pulls text, tables, and OCR of scanned pages. |
| "Fill this form and flatten it" | Loads pdf and fills the fillable fields, then flattens or stamps the result. |
| "Redline this contract" | Loads docx and applies tracked changes and comments the agent can review. |
| "Rebuild this CSV into a spreadsheet with formulas" | Loads xlsx and writes a workbook with live formulas and formatting. |
| "Make a deck from these HTML slides" | Loads pptx and builds a PowerPoint deck from HTML slides. |
| "Read the speaker notes from this deck" | Loads pptx and extracts slide layout, text and notes. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/appautomaton/document-skills/master/docx/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/appautomaton/document-skills/master/pdf/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/appautomaton/document-skills/master/xlsx/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/appautomaton/document-skills/master/pptx/SKILL.md | head -8
```

After installing, check each skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xlsx | Pass | Warn | Pass |
| docx | Pass | Pass | Pass |
| pptx | Pass | Pass | Pass |
| pdf | Pass | Pass | Pass |

The sample covers all 4 indexed listings, with 11 Pass and 1 Warn across the three scanners. The single Warn sits on the Socket scanner for xlsx, and no Fail cells appear in this sample.

## Limitations

- Snapshot data, verified 2026-12-28: 4,311 combined installs across 4 indexed listings; 198 GitHub stars; MIT; last pushed 2026-10-15. Counts drift over time.
- The README fetched during the sweep returned a 503 error, so install and capability detail beyond the SKILL.md files was not available to this guide.
- The skills live on the `master` branch; future editors should not rewrite the raw URLs to `main`.
- Only the four office formats are covered; image, audio and other file types are out of scope.

## Related

- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup)
- [Agent-XLSX - Excel CLI for Agents Setup](/hermes/skills/catalog/apetta-agent-xlsx-setup)
- [PDF Best Practices - HTML to PDF Skill Setup](/hermes/skills/catalog/pdfnoodle-pdf-best-practices-setup)
- [read-pdfs - Token-Efficient PDF Reading Setup](/hermes/skills/catalog/brainqub3-read-pdfs-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the formats your jobs touch; each skill lives in its own top-level folder.
- Read the SKILL.md frontmatter for the exact trigger wording before relying on automatic loading.
- Use the helper scripts (fillable-field extraction, OOXML pack/unpack) rather than hand-editing file XML.
- For PDFs that need OCR, confirm the pdf skill's OCR reference before assuming scanned-page support.
- Re-check the xlsx Socket verdict on skills.sh before production use, since it is the one Warn in the sample.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
