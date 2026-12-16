---
title: "TextIn xParse Skills - Document Parsing Setup"
description: "intsig-textin/xparse-skills: 0.6K combined installs across 3 listings; xparse-cli document parsing, extraction and image skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/intsig-textin-xparse-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "document parsing", "ocr", "xparse"]
---

# TextIn xParse Skills - Setup Guide

**Source:** [intsig-textin/xparse-skills](https://www.skills.sh/intsig-textin/xparse-skills) via skills.sh - 0.6K combined installs across 3 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 35 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-10-30, `skills/xparse-parse/SKILL.md` with references under `skills/xparse-parse/references/`.
**Category:** Document parsing and OCR (PDF, Office, images via xparse-cli)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 1 Warn, 2 Fail.

`intsig-textin/xparse-skills` ships agent skills and the `xparse-cli` binary for document parsing powered by the TextIn xParse API. It turns PDFs, images, and Office documents into clean Markdown or structured JSON inside the agent.

The current tree holds one skill directory, `skills/xparse-parse`. The other two indexed listings (xparse-doc-tools and textinxparse) have no matching directory in the tree. The README may include Chinese text; this guide reflects only the English portions and the xparse-parse skill.

## Installation

The README documents a one-command install:

```bash
npx skills add intsig-textin/xparse-skills
```

The underlying binary can be installed standalone:

```bash
npm i -g xparse-cli
```

For users in China, use the npmmirror registry:

```bash
npm i -g xparse-cli --registry=https://registry.npmmirror.com
```

The skill drives xparse-cli and needs a TextIn API key; see `skills/xparse-parse/references/textin-key-setup.md`. Run `xparse-cli auth` to configure credentials interactively.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xparse-parse | 540 | Parse, read, search, navigate, extract, crop, enhance, dewarp, or check documents and images for manipulation via xparse-cli. |
| xparse-doc-tools | 16 | No counterpart in the current skills/ tree; indexed by skills.sh only. |
| textinxparse | 8 | No counterpart in the current skills/ tree; indexed by skills.sh only. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Document parsing is a recurring agent bottleneck: PDFs, scans, and Office files must become text before any downstream task can start. xparse-parse routes all of that through one durable CLI with Markdown or structured JSON output, and it prefers itself over raw PDF readers or custom OCR scripts.

The CLI's free and paid API selection keeps cost predictable while falling back to authenticated quota. Cropping, enhancing, dewarping, and manipulation detection extend the same tool to image workflows. The skill ships reference docs for routing, error handling, authentication, and task runtimes, so an agent can stay within the tool instead of improvising.

## Usage

| You say | What happens |
|---|---|
| "Parse report.pdf" | xparse-cli parse converts it to Markdown on stdout; add --view json for structured output. |
| "Turn this scanned page into text" | crop-enhance crops, dewarpes, and removes shadows before returning local files. |
| "Check this image for manipulation" | detect-manipulation returns risks as JSON with an optional heatmap. |
| "How much quota do I have left?" | xparse-cli quota prints the daily free and authenticated free-package allowance. |
| "Find the price in this 40-page contract" | get_doc_info plus search_text navigates the cached document by pattern. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/intsig-textin/xparse-skills/main/skills/xparse-parse/SKILL.md | head -12
```

The SKILL.md lives on the `main` branch under `skills/xparse-parse/`, with references for the API, authentication, CLI guidance, error handling, navigation, task runtime, and TextIn key setup.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xparse-parse | Pass | Pass | Pass |
| xparse-doc-tools | Fail | Pass | Fail |
| textinxparse | Pass | Pass | Warn |

The sample covers 3 of 3 indexed listings. xparse-doc-tools carries a Gen Agent Trust Hub Fail and a Snyk Fail; textinxparse carries a Snyk Warn. Both also have no matching directory in the current tree.

## Limitations

- Snapshot data, verified 2026-12-16: 564 combined installs across 3 indexed listings; 35 GitHub stars; no LICENSE file; last pushed 2026-10-30. Counts drift over time.
- The repo has no LICENSE file even though the README states MIT; treat it as source-available until confirmed.
- xparse-doc-tools and textinxparse are indexed by skills.sh but have no matching directory in the current tree (index-vs-tree drift).
- The skill needs a TextIn API key, and paid routes require user approval plus valid OAuth or AppKey credentials.
- The README is partly in Chinese; this guide reflects only the English portions and the xparse-parse skill.

## Related

- [PaddleOCR Skills - Document OCR and Parsing Setup](/hermes/skills/catalog/paddleocr-skills-setup)
- [MinerU - Document Parsing Skill Setup](/hermes/skills/catalog/mineru-setup)
- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup)
- [Adobe Skills - PDF, Document and Creative Suite Setup](/hermes/skills/catalog/adobe-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set the TextIn API key first and check xparse-cli quota before large jobs.
- Use --api auto so free quota is consumed before the authenticated free-package allowance.
- Prefer xparse-parse over raw PDF readers or custom OCR scripts.
- Confirm xparse-doc-tools and textinxparse exist before relying on them; they are absent from the current tree.
- Verify the license before redistributing, since the README's MIT claim is not backed by a LICENSE file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
