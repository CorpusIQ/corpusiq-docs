---
title: "Kimi Skills - Document Generation Suite Setup"
description: "thvroyal/kimi-skills: 1.4K combined installs across 6 listings; Kimi-extracted skills for designer-quality DOCX, PDF and XLSX generation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thvroyal-kimi-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "document generation", "docx", "pdf", "xlsx"]
---

# Kimi Skills - Setup Guide

**Source:** [thvroyal/kimi-skills](https://www.skills.sh/thvroyal/kimi-skills) via skills.sh - 1.4K combined installs across 6 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 250 stars, no LICENSE file, `main` branch, last pushed 2026-03-28, three skills under `skills/<name>/SKILL.md` with scripts and references, 58 files.
**Category:** Document generation and editing (DOCX, PDF and XLSX with native charts, validation and OpenXML control)
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 9 Pass, 6 Warn, 1 Fail.

thvroyal/kimi-skills packages document-generation skills extracted from Moonshot AI's Kimi assistant, aimed at designer-quality Word, PDF and Excel output. The three main skills (kimi-docx, kimi-pdf, kimi-xlsx) add native charts, validation pipelines and full OpenXML control on top of the basic formatting that generic document skills produce.

The README notes these skills were originally developed by Moonshot AI and are repackaged here for educational and personal use; the rights to the original implementation stay with Moonshot AI. Three lowercase listings (docx, xlsx, pdf) carry install counts on skills.sh but have no counterpart skill in the current tree.

## Installation

```bash
npx skills add thvroyal/kimi-skills
```

The main skills are kimi-docx, kimi-pdf and kimi-xlsx. Dependencies are auto-detected: kimi-docx needs the .NET SDK, Python 3 and optionally pandoc; kimi-pdf needs Node.js, Playwright and Python; kimi-xlsx needs Python 3 with openpyxl and pandas.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kimi-docx | 523 | Generate and edit Word documents with covers, native charts, track-changes and OpenXML control. |
| kimi-xlsx | 444 | Build and analyze spreadsheets with formulas, currency formatting, native charts and PivotTables. |
| kimi-pdf | 434 | Create PDFs from HTML plus Paged.js or LaTeX, and process existing PDFs (extract, merge, split, forms). |
| docx | 6 | Word document listing indexed on skills.sh with no dedicated SKILL.md in the current tree. |
| xlsx | 5 | Spreadsheet listing indexed on skills.sh with no dedicated SKILL.md in the current tree. |
| pdf | 5 | PDF listing indexed on skills.sh with no dedicated SKILL.md in the current tree. |

No indexed listings fall below the table cutoff; all 6 appear above.

## Why This Matters for Hermes Agents

Document generation is a common agent job that usually lands on generic output. This suite's selling point is the designer-quality layer: covers and back covers, Morandi and ink-wash backgrounds, auto-generated tables of contents, and native Word and Excel charts that stay editable and keep file sizes small instead of pasting static images.

For a Hermes agent producing reports or data deliverables, the validation pipeline matters: OpenXML validators, formula checkers and reference verification catch broken output before handoff, which is more than a plain formatting skill offers.

The PDF skill splits creation (HTML plus Paged.js, or LaTeX through Tectonic) from processing (Python for read, extract, merge, split and form-fill), and carries academic features such as KaTeX math, Mermaid diagrams, citations in GB/T 7714 or APA and three-line tables.

The main caveat is licensing: the repository has no LICENSE file, and the README states the skills are extracted from Kimi for educational and personal use, with rights to the original implementation held by Moonshot AI.

## Usage

| You say | What happens |
|---|---|
| "Generate a Word report with charts and a cover page" | Loads kimi-docx and produces a DOCX with native charts, a table of contents and a styled cover. |
| "Build a spreadsheet with formulas and a PivotTable" | Loads kimi-xlsx and recalculates formulas during post-processing. |
| "Make a PDF from this HTML, or compile this LaTeX" | Loads kimi-pdf and picks the HTML or LaTeX route. |
| "Extract and merge these PDFs" | Loads kimi-pdf and processes the existing files with Python. |
| "Add track changes to this document" | Loads kimi-docx and edits the DOCX with comments and revisions. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/thvroyal/kimi-skills/main/skills/kimi-docx/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kimi-docx | Warn | Pass | Warn |
| kimi-xlsx | Pass | Pass | Pass |
| kimi-pdf | Warn | Pass | Warn |
| docx | Pass | None | None |
| xlsx | Pass | Pass | Warn |
| pdf | Fail | Pass | Warn |

The sample covers all 6 indexed listings, with 9 Pass, 6 Warn and 1 Fail across the three scanners. The single Fail cell lands on pdf under the Gen Agent Trust Hub scanner; two cells for docx show None on Socket and Snyk, meaning no verdict was returned.

## Limitations

- Snapshot data, verified 2026-12-29: 1,417 combined installs across 6 indexed listings; 250 GitHub stars; no LICENSE file; last pushed 2026-03-28. Counts drift over time.
- No LICENSE file in the repository; the README states the skills are extracted from Kimi and that rights to the original implementation belong to Moonshot AI, so treat the suite as educational or personal use rather than a standard permissive license.
- Three lowercase listings (docx, xlsx, pdf) carry install counts but have no skills/<name>/SKILL.md in the current tree.
- The last push predates this snapshot by about nine months, so the repository has been quiet.
- kimi-docx needs the .NET SDK, and kimi-pdf needs Node.js and Playwright; dependencies are auto-detected but must be present.

## Related

- [AppAutomaton Document Skills - PDF and Office Setup](/hermes/skills/catalog/appautomaton-document-skills-setup)
- [ComPDF Skills - PDF Processing for Agents Setup](/hermes/skills/catalog/compdfkit-compdf-skills-setup)
- [Belumume Claude Skills - Documents and Obsidian Setup](/hermes/skills/catalog/belumume-claude-skills-setup)
- [PDF Best Practices - HTML to PDF Skill Setup](/hermes/skills/catalog/pdfnoodle-pdf-best-practices-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick the PDF route explicitly: HTML plus Paged.js for reports, LaTeX for academic output.
- Let the skill detect dependencies instead of installing everything up front.
- Approve the validator run before handing a document off; it catches OpenXML and formula errors.
- For financial spreadsheets, rely on the automatic currency formatting rather than hand-formatting.
- Treat the three lowercase listings as aliases of the main skills; the current tree only ships the kimi-prefixed versions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
