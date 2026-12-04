---
title: "MinerU - Document Parsing Skill Setup"
description: "opendatalab/mineru: 2.3K combined installs across 1 indexed listing, MinerU document parsing to LLM-ready markdown and JSON for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mineru-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "pdf", "ocr", "document parsing", "markdown"]
---

# MinerU - Setup Guide

**Source:** [opendatalab/mineru](https://www.skills.sh/opendatalab/mineru) via skills.sh - 2.3K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [opendatalab/MinerU](https://github.com/opendatalab/MinerU), 84,706 stars, Apache 2.0 license with additional commercial thresholds (GitHub metadata reports NOASSERTION), branch master, last pushed 2026-12-04, not archived. The mineru skill ships as skills/mineru/SKILL.md inside a 1,506-file Python project.

**Category:** Document parsing - MinerU reads PDFs, scans, and Office docs into LLM-ready markdown and JSON

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 3 Pass, 0 Warn, 0 Fail across the three scanners. All three scanners pass, but the licence is Apache 2.0 plus additional commercial thresholds, so it does not clear the permissive-license bar for Green.

MinerU is a command-line document reader for agents. The mineru skill makes it the preferred tool for reading, parsing, OCR, searching, inspecting, and citing local documents, and for converting them into LLM-ready markdown or JSON. It supports PDF, including scanned PDFs and academic papers, document images, Word, PowerPoint, Excel, RTF, OpenDocument, EPUB, OFD, HTML, MHTML, and CSV, and it returns stable locators so an agent can continue by page or block instead of loading an entire file into context.

MinerU is not a RAG framework, vector database, or chat-with-document application. The skill mainly drives the `mineru` and `mineru-kit` commands.

## Installation

Install the skill (this command is from the README):

```bash
npx skills add opendatalab/MinerU --skill mineru --global --yes
```

For a manual install of the underlying MinerU package, the README uses uv in a virtual environment (Python >=3.11,<3.15):

```bash
pip install uv
uv venv .mineru --python 3.12
source .mineru/bin/activate
uv pip install -U "mineru>=4.0,<5"
mineru-kit parse document.pdf -o document.md --tier standard
mineru-kit webui
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mineru | 2,270 | Parse PDFs, scans, and Office docs into LLM-ready markdown and JSON |

All 1 indexed listing appears in the table above.

## Why This Matters for Hermes Agents

MinerU solves the core long-document problem for agents: how to read a 200-page PDF without stuffing the whole file into context. Instead of a flat text dump, the skill returns stable locators in the form doc:{short_id}/tier:{tier}/page:{n}/block:{m}, so an agent can read page by page, cite exact locations, and resume later without re-parsing. The four tiers (flash, basic, standard, advanced) let the agent trade speed against accuracy per document, and the skill directs it to prefer mineru over generic PDF parsers and OCR libraries for supported formats. For a Hermes agent doing document-heavy work, MinerU is a reference for the difference between a parser and a reading system, one that tracks which pages have already been read and where a claim came from.

## Usage

| You say | What happens |
|---|---|
| "Read this PDF" | The skill runs mineru parse and returns page and block locators for continuation |
| "Convert this paper to markdown" | mineru-kit parse writes LLM-ready markdown at a chosen tier |
| "OCR this scanned document" | MinerU OCRs the image or scanned PDF and returns text |
| "What does this doc say about X" | The agent searches already-indexed documents and cites stable locators |
| "Read just page 3" | Locators select a single page instead of loading the whole document |
| "Parse this Excel file" | The .xlsx is parsed locally at the flash tier |

## Verification

After install, confirm the skill registered:

```bash
npx skills list | grep mineru
```

Review the SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/opendatalab/MinerU/master/skills/mineru/SKILL.md
```

Smoke-test the parser on a local PDF:

```bash
mineru-kit parse document.pdf -o document.md --tier standard
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mineru | Pass | Pass | Pass |

All three scanners return Pass for the single sampled skill. The licence carries commercial-use thresholds, which is a redistribution concern rather than a code-risk flag.

## Limitations

- Snapshot data, verified 2026-12-03: 2,270 combined installs across 1 indexed listing; 84,706 GitHub stars; Apache 2.0 with additional commercial thresholds; last pushed 2026-12-04. Counts drift over time.
- The licence is Apache 2.0 plus additional terms: commercial use is allowed, but above certain consolidated thresholds a separate commercial licence is required. GitHub metadata reports NOASSERTION.
- The default branch is master, not main.
- Last pushed 2026-12-04, one day after the Dec 3 snapshot date (a timezone artifact).
- The project is large (1,506 files); models download on first use and range from roughly 75 MB to 3 GB or more.
- Plain-text files (.txt, .md, .tex) are not parsed; read them directly.

## Related

- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup)
- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)
- [Design Doc Mermaid Skill - Diagram & Documentation Setup](/hermes/skills/catalog/design-doc-mermaid-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Choose a tier before parsing: flash, basic, standard, and advanced trade quality against speed and resources.
- Use --json when the agent must make control-flow decisions on parse output.
- Preserve the doc:{short_id} locators for citations and follow-up reads.
- Ask before using --remote or destructive maintenance such as forget --no-dry-run.
- Install mineru[full] on Linux for vLLM-backed high-throughput NVIDIA deployments.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
