---
title: "ComPDF Skills - PDF Processing for Agents Setup"
description: "compdfkit/compdf-skills: 1.3K combined installs across 17 listings; ComPDF skills for PDF parsing, OCR, conversion, editing and protection."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/compdfkit-compdf-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "pdf", "ocr", "document processing"]
---

# ComPDF Skills - Setup Guide

**Source:** [compdfkit/compdf-skills](https://www.skills.sh/compdfkit/compdf-skills) via skills.sh - 1.3K combined installs across 17 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 113 stars, no LICENSE file, `main` branch, last pushed 2026-08-12, skills under `skills/<name>/SKILL.md`, 63 files.
**Category:** PDF and document processing (OCR, conversion, editing, compression, watermarking, encryption and page management)
**Quality Tier:** 🟠 Orange. 17 of 17 sampled skills, 3 scanners each: 44 Pass, 1 Warn, 6 Fail.

ComPDF Skills are AI-agent-ready PDF processing skills from ComPDFKit for Claude Code, Cursor, Copilot, OpenCode and other coding agents. They cover parsing, OCR, data extraction and document conversion so an agent can preprocess unstructured files into structured data before model reasoning begins, which the README positions as a way to cut token usage and cost.

The repository indexes 17 listings, of which 14 have matching directories in the current tree. Three listings (pdf-to-word-docx, pdf-editor-compdf, pdf-tools-compdf) carry install counts but no counterpart in the tree, so they are treated as skills.sh-only listings. Most skills call the ComPDF Server API and need a free license key.

## Installation

The README recommends installing from the GitHub repository:

```bash
npx skills add https://github.com/ComPDFKit/compdf-skills -y
```

Option B is to clone the repository and copy a skill folder into the agent's skills location, keeping `SKILL.md` and its supporting files together:

```bash
git clone https://github.com/ComPDFKit/compdf-skills.git
```

After installing, sign up for a free ComPDF license and pass the API key to the agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| compdf-ocr | 89 | OCR scanned PDFs and images into searchable, extractable text. |
| pdf-converter | 89 | Bidirectional conversion between PDF and Word, Excel, PPT, HTML, RTF, images, CSV, TXT, JSON and Markdown. |
| compdf-pdf-to-word | 88 | Convert PDFs into editable Word documents preserving layout. |
| compdf-documents-to-pdf | 88 | Convert Office, HTML, TXT, CSV, RTF and image files into PDF. |
| compdf-convert-images-to-documents | 88 | Convert screenshots, scans and photos into editable or structured documents. |
| compdf-pdf-to-markdown | 87 | Convert PDFs into Markdown for knowledge bases and docs. |
| compdf-pdf-to-json | 87 | Convert PDF text, tables and images into structured JSON. |
| compdf-page-editor | 87 | Merge, split, rotate, insert, delete and extract PDF pages. |
| compdf-word-to-pdf | 86 | Convert Word documents into polished, fixed-layout PDFs. |
| compdf-add-watermark-remover-watermark | 86 | Add or remove text and image watermarks for branding and control. |
| compdf-toolkit | 85 | All-in-one workflow for conversion, OCR, extraction, editing, protection and compression. |
| compdf-pdf-to-html | 85 | Convert PDFs into reusable HTML for web publishing and portals. |
| compdf-encryt-pdf-decrypt-pdf | 85 | Encrypt PDFs with AES and decrypt authorized documents. |
| compdf-compress-pdf | 84 | Compress PDFs while balancing file size and visual quality. |
| pdf-to-word-docx | 22 | PDF to Word conversion, listed on skills.sh with no counterpart in the current tree. |
| pdf-editor-compdf | 12 | PDF editing, listed on skills.sh with no counterpart in the current tree. |

The remaining 1 indexed listing is pdf-tools-compdf (11 installs).

## Why This Matters for Hermes Agents

Unstructured documents are a common front-door cost for agents: an agent that reads a whole PDF into context spends tokens on layout it does not need. ComPDF Skills move that parsing upstream, so the agent reasons over extracted text, tables and structured JSON instead of raw file bytes, which directly lowers token usage and improves answer quality.

The skill set is shaped as a conversion matrix rather than a single catch-all, so an agent picks the right transform for the job (Word, Markdown, JSON, HTML, images) instead of forcing one output. For Hermes builders, that means a reliable preprocessing layer that slots in ahead of any summarization, ingestion or data-entry step.

The suite is also explicit that preprocessing and reasoning are separate stages, which keeps document handling deterministic and reviewable before the model touches the content.

## Usage

| You say | What happens |
|---|---|
| "Convert this PDF to Word" | Loads compdf-pdf-to-word and returns an editable document with layout preserved. |
| "Extract the tables from this PDF as CSV" | Loads a conversion skill and outputs structured table data. |
| "OCR this scanned invoice" | Loads compdf-ocr and returns searchable, extractable text. |
| "Merge these PDFs and add a watermark" | Loads compdf-page-editor and compdf-add-watermark-remover-watermark in sequence. |
| "Turn this report into Markdown and summarize it" | Converts to Markdown first, then hands the structured text to the model. |
| "Compress this PDF for email" | Loads compdf-compress-pdf and balances size against readability. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ComPDFKit/compdf-skills/main/skills/compdf-ocr/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ComPDFKit/compdf-skills/main/skills/pdf-converter/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| compdf-ocr | Pass | Pass | Fail |
| pdf-converter | Pass | Pass | Pass |
| compdf-pdf-to-word | Pass | Pass | Pass |
| compdf-documents-to-pdf | Pass | Pass | Fail |
| compdf-convert-images-to-documents | Pass | Pass | Pass |
| compdf-pdf-to-markdown | Pass | Pass | Fail |
| compdf-pdf-to-json | Pass | Pass | Pass |
| compdf-page-editor | Pass | Pass | Pass |
| compdf-word-to-pdf | Pass | Pass | Pass |
| compdf-add-watermark-remover-watermark | Pass | Pass | Fail |
| compdf-toolkit | Pass | Pass | Pass |
| compdf-pdf-to-html | Pass | Pass | Pass |
| compdf-encryt-pdf-decrypt-pdf | Pass | Pass | Pass |
| compdf-compress-pdf | Pass | Pass | Fail |
| pdf-to-word-docx | Pass | Pass | Pass |
| pdf-editor-compdf | Pass | Pass | Warn |
| pdf-tools-compdf | Pass | Pass | Fail |

The sample covers all 17 indexed listings, with 44 Pass, 1 Warn and 6 Fail across the three scanners. The six Fail cells (all Snyk) land in compdf-ocr, compdf-documents-to-pdf, compdf-pdf-to-markdown, compdf-add-watermark-remover-watermark, compdf-compress-pdf and pdf-tools-compdf; pdf-editor-compdf carries the single Warn.

## Limitations

- Snapshot data, verified 2026-12-28: 1,259 combined installs across 17 indexed listings; 113 GitHub stars; no LICENSE file; last pushed 2026-08-12. Counts drift over time.
- The repository has no LICENSE file; access is free to start via a ComPDF API key license rather than an OSI license.
- Three listings (pdf-to-word-docx, pdf-editor-compdf, pdf-tools-compdf) have no counterpart in the current tree, so their behavior is known only from the skills.sh listing.
- Most skills call the ComPDF Server API, so they need a license key and network access to function.
- Six of the 17 listings carry a Snyk Fail; review those before production use.

## Related

- [AppAutomaton Document Skills - PDF and Office Setup](/hermes/skills/catalog/appautomaton-document-skills-setup)
- [MinerU Skill - PDF to Markdown Parser Setup](/hermes/skills/catalog/nebutra-mineru-skill-setup)
- [read-pdfs - Token-Efficient PDF Reading Setup](/hermes/skills/catalog/brainqub3-read-pdfs-setup)
- [Adobe Skills - PDF, Document and Creative Suite Setup](/hermes/skills/catalog/adobe-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run preprocessing (parse, convert, extract) before reasoning so only the necessary content reaches the model.
- Use compdf-toolkit for one-off mixed jobs, and the specific converters for repeatable single-format work.
- Keep the full skill folder intact, including `references/` and `agents/`, when copying manually.
- Verify the three tree-absent listings on skills.sh before relying on them, since their behavior is not in the repository.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
