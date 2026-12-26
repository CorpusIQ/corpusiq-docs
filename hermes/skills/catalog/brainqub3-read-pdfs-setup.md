---
title: "read-pdfs - Token-Efficient PDF Reading Setup"
description: "brainqub3/read-pdfs: 0.1K combined installs across 1 listing; read, search and quote PDFs without loading whole files into context."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/brainqub3-read-pdfs-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "pdf", "document parsing", "token efficiency"]
---

# read-pdfs - Setup Guide

**Source:** [brainqub3/read-pdfs](https://www.skills.sh/brainqub3/read-pdfs) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-05-29, one skill under `skills/read-pdfs/` with scripts and references, 14 files.
**Category:** PDF reading (token-efficient conversion, search, quoting and table extraction)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

brainqub3/read-pdfs is a Claude agent skill for reading PDFs without loading the whole file into context. It converts a PDF once into a token-efficient Markdown workspace with page-anchored placeholders for images, then renders only the pages whose visuals actually matter. The goal is to stop burning quota and tokens on dumping PDFs into the model.

The skill reads PDFs that already exist; it does not create, generate, fill, sign or export them. Token cost scales with what you look at, not with the size of the PDF.

## Installation

Install into any Agent Skills-compatible tool via the skills.sh CLI:

```bash
npx skills add brainqub3/read-pdfs
```

This copies the skill into the agent's skills directory. The scripts need `pymupdf4llm` and `pymupdf` (Python 3.8+), installed with `pip install -r requirements.txt`. Or clone the repo and run the scripts directly: convert with `python skills/read-pdfs/scripts/pdf_to_markdown.py path/to/report.pdf`, then render a page with `python skills/read-pdfs/scripts/render_page.py path/to/report 4`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| read-pdfs | 116 | Convert a PDF to a token-efficient Markdown workspace and render only the pages whose visuals matter. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Dropping a PDF straight into context is the expensive default: a long or scanned document is mostly images, and the model pays for every page whether it reads it or not. read-pdfs changes that with a three-step loop: ingest the PDF once into a Markdown workspace, read the cheap text and tables, then render only the specific page whose figure, chart or scan the task actually needs. For a Hermes agent working through a contract, report or slide deck, this keeps context small and citations precise, since answers come from the Markdown with page numbers instead of a raw dump. The placeholders preserve the structure of images and tables, so the agent knows what is there before deciding whether to spend a render on it.

## Usage

| You say | What happens |
|---|---|
| "Summarize this 200-page contract" | Converts the PDF to a Markdown workspace and summarizes from the text with page citations. |
| "What does the chart on page 12 show?" | Renders only page 12 to a PNG so the agent can read the visual. |
| "Extract the tables from this report" | Reads the tables already rendered as Markdown in the converted workspace. |
| "Quote the paragraph about cancellation" | Searches the Markdown and quotes the passage with its page number. |
| "Read this scanned PDF" | Renders the image-only pages and reads them as images. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/brainqub3/read-pdfs/main/skills/read-pdfs/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| read-pdfs | Pass | Pass | Pass |

The single sampled listing, read-pdfs, carries 3 Pass, 0 Warn and 0 Fail across the three scanners. Note that its dependency PyMuPDF is licensed AGPL-3.0 or commercial; review that before redistributing.

## Limitations

- Snapshot data, verified 2026-12-25: 116 combined installs across 1 indexed listing; 5 GitHub stars; MIT; last pushed 2026-05-29. Counts drift over time.
- The PyMuPDF dependency is AGPL-3.0 or commercial; review its license before redistribution.
- The skill reads existing PDFs only; it does not create, generate, fill, sign or export them.
- Only 1 of 1 listings was sampled, so the security picture is thin.
- Last pushed 2026-05-29, so the skill has not changed in several months.

## Related

- [MinerU - Document Parsing Skill Setup](/hermes/skills/catalog/mineru-setup)
- [MinerU Skill - PDF to Markdown Parser Setup](/hermes/skills/catalog/nebutra-mineru-skill-setup)
- [Claude Resources - EPUB and PDF Skills Setup](/hermes/skills/catalog/aliceisjustplaying-claude-resources-monorepo-setup)
- [Adobe Skills - PDF, Document and Creative Suite Setup](/hermes/skills/catalog/adobe-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Convert once, then work from the Markdown and targeted renders; never re-dump the original PDF into context.
- For fine print or dense charts, re-render the page at `--dpi 220` or `300` instead of squinting.
- Grep the converted Markdown for `[[fig:` to list every visual before deciding which pages to render.
- If a workspace already exists from a previous run, read the existing `.md` instead of re-converting.
- Treat the front-matter render command in each converted file as the source of truth; it has the absolute paths filled in.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
