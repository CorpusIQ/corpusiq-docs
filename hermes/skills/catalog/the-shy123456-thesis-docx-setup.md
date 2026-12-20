---
title: "Thesis Docx - Academic Word Formatting Skill Setup"
description: "the-shy123456/thesis-docx: 0.2K combined installs across 1 listing; a skill for revising thesis Word documents, styles and formatting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/the-shy123456-thesis-docx-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "thesis", "dissertation", "docx", "formatting"]
---

# Thesis Docx - Setup Guide

**Source:** [the-shy123456/thesis-docx](https://www.skills.sh/the-shy123456/thesis-docx) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 495 stars, MIT license, `main` branch, last pushed 2026-04-09, one skill at repo-root `SKILL.md` with `scripts/`, `references/` and `examples/` (19 files).
**Category:** Academic thesis and dissertation formatting
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

thesis-docx is a skill for revising thesis and dissertation Word documents, with the README written in Chinese and an English README_EN.md alongside. Its focus is not batch-editing Word files, but getting an AI to work on a thesis document in a stable order.

The workflow is deliberate: check the Word automation environment first, audit before deciding what to change, enforce the school's explicit format rules strictly, leave unspecified formatting as-is, and export a PDF for page-by-page review at the end. It unifies body, heading, figure-caption, table-caption and reference styles, fixes tables of contents, page numbers, sections, cross-references and figure numbering, and audits OOXML for hidden issues.

## Installation

The README carries no `npx skills` line; it installs by cloning the repository and keeping the directory intact. The skills.sh listing command is:

```bash
npx skills add the-shy123456/thesis-docx
```

The README's own install:

```bash
git clone https://github.com/the-shy123456/thesis-docx.git
```

Keep the repository directory complete; no file splitting is needed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| thesis-docx | 194 | Revise thesis Word documents: style normalization, TOC and paging fixes, OOXML audits and PDF review. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Document formatting is where an agent's "done" claim is most easily wrong: a heading that looks right but carries a broken styleId, a cross-reference that renders but points nowhere, a page number that survives until the next section break. This skill makes those failures visible by auditing the OOXML rather than the rendered text, and it imposes a discipline worth copying: audit first, fix only what the school requires, and refuse to claim completion before a page-by-page PDF review. For a builder, the pipeline of Python (OOXML audit) plus PowerShell (Word COM normalization and PDF export) plus Mermaid (figures from real material) is a compact example of layering scripts behind one skill.

## Usage

| You say | What happens |
|---|---|
| "Fix the formatting of my thesis draft.docx" | Audits OOXML first, then normalizes styles and fixes TOC, paging and cross-references. |
| "Run the OOXML audit on this draft" | Runs audit_docx_ooxml.py to surface hidden issues. |
| "Export my thesis to PDF for review" | Uses export_word_pdf.ps1 for page-by-page review. |
| "Generate a Mermaid architecture figure" | Uses render_mermaid_figure.ps1 to render a real figure. |
| "Check Word COM is available" | Runs check_word_com.ps1 to verify the Word automation environment. |

## Verification

Confirm the skill file exists at the repo root on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/the-shy123456/thesis-docx/main/SKILL.md | head -20
```

After installing, run `powershell -ExecutionPolicy Bypass -File scripts/check_word_com.ps1 -Json` to confirm the Word automation environment is usable.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| thesis-docx | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listing. The single skill carries Pass across all three scanners (3 Pass, 0 Warn, 0 Fail).

## Limitations

- Snapshot data, verified 2026-12-20: 194 combined installs across 1 indexed listing; 495 GitHub stars; MIT license; last pushed 2026-04-09. Counts drift over time.
- The README is written in Chinese; an English README_EN.md is provided.
- Windows-focused: the style-normalization and PDF-export steps use PowerShell and Word COM/DOM; desktop Word is recommended on Windows.
- Python scripts need python-docx and lxml; Mermaid rendering needs Node.js with mmdc or npx.
- The skill deliberately does not globally beautify unspecified sections; it preserves the current format unless the school requires otherwise.

## Related

- [Game Design Document Skill - Setup Guide](/hermes/skills/catalog/ityes22-game-design-document-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always audit before fixing; run audit_docx_ooxml.py first.
- Dry-run style normalization with the -AuditOnly flag before real edits.
- Export a PDF and review page by page before claiming formatting is complete.
- Keep the repository directory intact; do not split files.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
