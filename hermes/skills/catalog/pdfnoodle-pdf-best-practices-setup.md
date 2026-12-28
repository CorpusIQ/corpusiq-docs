---
title: "PDF Best Practices - HTML to PDF Skill Setup"
description: "pdfnoodle/pdf-best-practices: 0.2K combined installs across 1 listing; guidelines for HTML that renders perfectly as PDF documents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pdfnoodle-pdf-best-practices-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "pdf", "html to pdf", "documents"]
---

# PDF Best Practices - Setup Guide

**Source:** [pdfnoodle/pdf-best-practices](https://www.skills.sh/pdfnoodle/pdf-best-practices) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-02-19, a top-level SKILL.md with `resources/` guides, 12 files.
**Category:** PDF generation from HTML (page breaks, margins, tables, images, headers and footers).
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

pdfnoodle/pdf-best-practices is a single skill of guidelines for creating HTML that renders cleanly as a PDF. It covers document setup, page breaks, tables, images, content density, colors, and headers and footers, with a default A4 configuration and a quick checklist run before every generation.

The skill is aimed at AI agents and developers generating PDFs through PDFNoodle, its MCP server, or any HTML-to-PDF tool using Puppeteer or Chromium. Start with SKILL.md, which routes to the right resource file by task.

## Installation

Install as an Agent Skill, or pull it from npm:

```bash
npx skills add pdfnoodle/pdf-best-practices
npm install pdf-best-practices
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pdf-best-practices | 172 | HTML that renders cleanly as PDF: page setup, breaks, tables, images, density, headers and footers. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

PDF generation fails in predictable, measurable ways: sparse pages, tables that split across pages, images with no dimensions, backgrounds that vanish, and fonts too small to read. This skill encodes those failure modes as rules, so an agent produces a consistent document instead of debugging a broken render after the fact.

The checklist is the working core: complete HTML structure, an @page rule at A4, print-color-adjust set to exact, explicit image sizes, thead and tbody on tables, page-break rules on content blocks and headings, and no page below 25 percent content. An agent that runs the checklist before rendering catches most layout defects up front.

The default configuration (A4, 40px margins, printBackground true) gives a stable starting point that works across PDFNoodle, its MCP server and Puppeteer or Chromium renderers.

## Usage

| You say | What happens |
|---|---|
| "Generate an invoice PDF from this HTML" | The skill applies A4 page rules, thead/tbody tables and print-color-adjust. |
| "Stop my table from splitting across pages" | page-break-inside rules keep rows and content blocks intact. |
| "Add page numbers and a header" | The headers-footers resource provides the page-number and header setup. |
| "Check my HTML before I render" | The quick checklist verifies structure, image sizes and font sizes. |
| "Format this as a certificate" | The document-types resource applies the right template for the document kind. |

## Verification

Confirm the skill file and a resource guide exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pdfnoodle/pdf-best-practices/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/pdfnoodle/pdf-best-practices/main/resources/page-breaks.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pdf-best-practices | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass and 0 Warn or Fail across the three scanners. It is a content-only skill with no runtime dependencies to audit.

## Limitations

- Snapshot data, verified 2026-12-27: 172 combined installs across 1 indexed listing; 2 GitHub stars; MIT; last pushed 2026-02-19. Counts drift over time.
- A single listing with 172 installs and 2 stars; it is a small, low-traction guide rather than a widely adopted suite.
- The guidance assumes an HTML-to-PDF path (PDFNoodle, its MCP server, or Puppeteer or Chromium); results vary by renderer.
- The repository has not been pushed since 2026-02-19, so the guidance may lag newer print-CSS behavior.

## Related

- [Adobe Skills - PDF, Document and Creative Suite Setup](/hermes/skills/catalog/adobe-skills-setup)
- [Kami - PDF, PNG and Editable PPTX Layout Skill Setup](/hermes/skills/catalog/kami-setup)
- [read-pdfs - Token-Efficient PDF Reading Setup](/hermes/skills/catalog/brainqub3-read-pdfs-setup)
- [MinerU Skill - PDF to Markdown Parser Setup](/hermes/skills/catalog/nebutra-mineru-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the quick checklist before every render: explicit image sizes, thead/tbody tables, font sizes 9pt or larger.
- Set printBackground true in pdfParams and print-color-adjust exact so backgrounds survive the render.
- Keep headings with their content via page-break-after avoid, and blocks intact with page-break-inside avoid.
- Start from SKILL.md, which routes to the right resource file by task rather than reading all eight guides.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
