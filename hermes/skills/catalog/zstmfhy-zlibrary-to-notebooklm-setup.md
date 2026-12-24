---
title: "Z-Library to NotebookLM - Book Upload Setup"
description: "zstmfhy/zlibrary-to-notebooklm: 0.2K combined installs across 1 listing; a skill that downloads Z-Library books and uploads them to Google NotebookLM."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zstmfhy-zlibrary-to-notebooklm-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "notebooklm", "ebooks", "pdf"]
---

# Z-Library to NotebookLM - Setup Guide

**Source:** [zstmfhy/zlibrary-to-notebooklm](https://www.skills.sh/zstmfhy/zlibrary-to-notebooklm) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 1,804 stars, MIT license, `main` branch, last pushed 2026-01-17, SKILL.md at the repo root with helper scripts under `scripts/`, 14 files.
**Category:** Book download and NotebookLM ingestion for agents
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

zstmfhy/zlibrary-to-notebooklm downloads books from Z-Library and uploads them to Google NotebookLM with a single command, so an agent can turn a book link into a queryable notebook. The skill prioritizes PDF (to preserve formatting), falls back to EPUB converted to Markdown, and auto-chunks files over roughly 350,000 words to stay within NotebookLM CLI limits.

The SKILL.md lives at the repo root, and helper scripts under scripts/ handle login, download and upload. The repo carries a strong disclaimer restricting use to content the user has legal access to, such as public domain or open-licensed documents, and does not support copyright infringement.

## Installation

The README carries no `npx skills add` line; it installs by cloning into the Claude skills directory. The skills.sh listing command is `npx skills add zstmfhy/zlibrary-to-notebooklm`. The README's recommended path:

```bash
cd ~/.claude/skills   # Windows: %APPDATA%\Claude\skills
git clone https://github.com/zstmfhy/zlibrary-to-notebooklm.git zlib-to-notebooklm
cd zlib-to-notebooklm
python3 scripts/login.py
```

The login script opens a browser to Z-Library, saves the session, and only needs to run once. Dependencies are `pip install playwright ebooklib` plus `playwright install chromium`. After login, process a book with `python3 scripts/upload.py "<Z-Library URL>"`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zlibrary-to-notebooklm | 230 | Download a Z-Library book and upload it to Google NotebookLM for querying. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Turning a book into an AI-queryable notebook is a multi-step pipeline: authenticate, download in the best available format, convert if needed, chunk to stay under tool limits, then create and populate a notebook. This skill packages the whole flow behind one command, which is a clean template for a Hermes agent doing document ingestion.

The chunking logic is the reusable insight for builders: the project targets a tested 350,000-word safe limit rather than NotebookLM's documented 500,000-word ceiling, because CLI uploads time out near the official maximum. That kind of measured, real-world limit is exactly what a generic agent would not know.

The legal framing matters: the repo works only with Z-Library links, so a builder must gate use on the user's right to access each document and carry the same disclaimer rather than treating it as a general downloader.

## Usage

| You say | What happens |
|---|---|
| "Upload this Z-Library link to NotebookLM" | Logs in if needed, downloads the book, and returns the notebook ID. |
| "Process a 2.7 million word book" | Auto-splits the file into chunks under 350,000 words and uploads each. |
| "Check my Z-Library session" | Verifies the saved session state on disk. |
| "Ask questions about the uploaded book" | Hands the returned notebook ID to NotebookLM for querying. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zstmfhy/zlibrary-to-notebooklm/main/SKILL.md | head -12
```

After installing, confirm the session is saved by checking `ls -lh ~/.zlibrary/storage_state.json`, and only then run an upload against a document you have the right to access.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zlibrary-to-notebooklm | Pass | Pass | Fail |

The single sampled skill passes Gen Agent Trust Hub and Socket, with one Snyk Fail and zero Warn verdicts. The skill drives Playwright browser automation and local Python scripts, so the main concerns are dependency hygiene and the legality of the content being downloaded rather than remote code execution.

## Limitations

- Snapshot data, verified 2026-12-23: 230 combined installs across 1 indexed listing; 1,804 GitHub stars; MIT; last pushed 2026-01-17. Counts drift over time.
- The skill only works with Z-Library links, and use must be limited to content the user has the legal right to access.
- Requires a NotebookLM CLI and a one-time browser login that saves cookies to ~/.zlibrary/.
- The primary documentation is in Chinese (README.zh-CN.md and a Chinese SKILL.md), with an English README also provided.

## Related

- [NotebookLM - Unofficial Gemini Notebook CLI and Skill Setup](/hermes/skills/catalog/notebooklm-py-setup)
- [NotebookLM Skill - Archived Notebook Query Setup](/hermes/skills/catalog/notebooklm-skill-setup)
- [NotebookLM nblm Skill - Source-Grounded Answers](/hermes/skills/catalog/magicseek-nblm-setup)
- [Translate Book - Whole-Book Translation Setup](/hermes/skills/catalog/translate-book-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the one-time login first and keep the saved session so later uploads are hands-off.
- Prefer PDF output to preserve formatting, and let the EPUB-to-Markdown fallback handle the rest.
- Rely on the automatic chunking for books over 350,000 words so a single upload does not time out.
- Gate every upload on the user's right to access the document, and keep the project's disclaimer visible.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
