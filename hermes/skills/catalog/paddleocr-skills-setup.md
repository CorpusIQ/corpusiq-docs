---
title: "PaddleOCR Skills - Document OCR and Parsing Setup"
description: "Setup guide for aidenwu0209/paddleocr-skills: 4.5K combined installs across 6 listings; OCR text recognition and document parsing skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/paddleocr-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "ocr", "document parsing", "text recognition"]
---

# PaddleOCR Skills - Document OCR and Parsing Setup

**Source:** [aidenwu0209/paddleocr-skills](https://www.skills.sh/aidenwu0209/paddleocr-skills) via skills.sh - 4.5K combined installs across 6 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 36 stars, Apache-2.0 license, `master` branch, last pushed 2026-08-15. Two skills live under `skills/<name>/SKILL.md`, each with a `references/` folder and a `scripts/` folder.

**Category:** Document OCR and parsing

**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 8 Pass, 2 Warn, 3 Fail.

aidenwu0209/paddleocr-skills ships two PaddleOCR agent skills: paddleocr-text-recognition for pulling text out of images, photos, scans and screenshots, and paddleocr-doc-parsing for turning complex PDFs into structured Markdown or JSON. The README is bilingual (English and Simplified Chinese), and the repo documents the PaddleOCR official API as the backend.

Each skill runs two ways: the bundled Python scripts (the default path, offline-friendly via uv with PEP 723 inline metadata) or the upstream `paddleocr` CLI. The mirror intentionally keeps the script-based version after upstream refactored to the CLI in mid-2026, so both paths are documented.

## Installation

Any agent via the skills CLI:

```bash
npx skills add Aidenwu0209/PaddleOCR-Skills
```

Or a single skill:

```bash
npx skills add Aidenwu0209/PaddleOCR-Skills --skill paddleocr-text-recognition
```

The bundled scripts need Python 3.9 or later, uv and PaddleOCR API credentials from paddleocr.com. Each skill reads its own endpoint and token variables: `PADDLEOCR_OCR_API_URL` for text recognition and `PADDLEOCR_DOC_PARSING_API_URL` for doc parsing, both alongside `PADDLEOCR_ACCESS_TOKEN`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| paddleocr-text-recognition | 4,036 | Extracting text from images, photos, scans, screenshots and scanned PDFs with line-level output and bbox coordinates. |
| paddleocr-doc-parsing | 413 | Parsing PDFs and document images into structured Markdown/JSON with tables, formulas, figures and correct reading order. |
| ppocrv5 | 3 | OCR workflow for ppocrv5. |
| paddleocr-vl | 2 | PaddleOCR-VL workflow for paddleocr-vl. |
| paddleocr-vl-1.5 | 2 | PaddleOCR-VL workflow for paddleocr-vl-1.5. |
| pp-ocrv5 | 1 | OCR workflow for pp-ocrv5. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Document OCR is usually a heavy, multi-tool job: separate libraries for text, tables, formulas and layout, each with its own output format. These skills collapse that into two named entry points an agent can reach for directly. An agent asked to read a scan reaches for paddleocr-text-recognition; asked to reconstruct a complex PDF it reaches for paddleocr-doc-parsing, which returns Markdown/JSON with cell-level table accuracy and formulas as LaTeX.

For operators, the bundled-script path matters: it runs with only uv and the PaddleOCR API, no separate model weights or GPU, so a worker can run it in a sandbox or offline-friendly setup. The CLI path exists for environments that already ship paddleocr. Because the two paths return different output shapes and read different environment variables, teams should pick one per workflow and standardize on it.

## Usage

| You say | What happens |
|---|---|
| "Extract the text from this screenshot" | paddleocr-text-recognition returns machine-readable strings with line-level text and optional bbox coordinates. |
| "Turn this scanned PDF into Markdown" | paddleocr-doc-parsing reconstructs the document into structured Markdown/JSON with tables, formulas and reading order. |
| "Read the CJK text in this photo" | paddleocr-text-recognition handles CJK, small print and handwritten text with strong accuracy. |
| "Extract the tables and formulas from this invoice PDF" | paddleocr-doc-parsing emits tables with cell-level precision and formulas as LaTeX. |
| "Get the bbox coordinates for each line" | paddleocr-text-recognition returns detection boxes alongside the recognized text. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `master` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/aidenwu0209/paddleocr-skills/master/skills/paddleocr-text-recognition/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| paddleocr-text-recognition | Pass | Pass | Warn |
| paddleocr-doc-parsing | Pass | Pass | Warn |
| ppocrv5 | Fail | Pass | Fail |
| paddleocr-vl | Pass | Pass | Fail |
| paddleocr-vl-1.5 | not parsed | not parsed | not parsed |
| pp-ocrv5 | None | Pass | None |

The sample covers 6 of 6 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 4,457 combined installs across 6 indexed listings; 36 GitHub stars; Apache-2.0; last pushed 2026-08-15. Counts drift over time.
- The repo's default branch is `master` (not `main`); the raw URLs in this guide use `master`.
- Security verdicts cover all 6 listings, but two of them (paddleocr-vl-1.5 and pp-ocrv5) carry not parsed or None scanner results rather than clean verdicts.
- Only two of the six listings (paddleocr-text-recognition and paddleocr-doc-parsing) are documented in this mirror's README; the other four have little description beyond their names.
- Install counts are concentrated on paddleocr-text-recognition (4,036 of 4,457), so the remaining skills carry little community signal on their own.

## Related

- [MinerU - Document Parsing Skill Setup](/hermes/skills/catalog/mineru-setup)
- [LlamaParse Skills - Document Parsing for Agents](/hermes/skills/catalog/llamaparse-agent-skills-setup)
- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick one execution path per workflow: the bundled scripts and the paddleocr CLI return different output shapes and read different environment variables.
- Install a single skill first (paddleocr-text-recognition) and add doc-parsing when structured-document jobs surface, rather than pulling everything at once.
- The bundled scripts resolve dependencies from PEP 723 inline metadata, so there is no requirements.txt to install beyond uv and Python 3.9+.
- Set the per-skill endpoint variables (PADDLEOCR_OCR_API_URL and PADDLEOCR_DOC_PARSING_API_URL) plus PADDLEOCR_ACCESS_TOKEN before the first run; the scripts will not guess them.
- For PDFs, pre-split with scripts/split_pdf.py on the script path; the CLI alternative handles page ranges natively with --page_ranges.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
