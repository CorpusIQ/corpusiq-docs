---
title: "Aut Sci Write - Academic Research Workflow Setup"
description: "Setup guide for shzhao27208/aut_sci_write: 2.2K combined installs across 10 listings; literature search, PDF extraction, Zotero and PPT skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shzhao27208-aut-sci-write-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "academic research", "literature review", "paper analysis"]
---

# Aut Sci Write - Setup Guide

**Source:** [shzhao27208/aut_sci_write](https://www.skills.sh/shzhao27208/aut_sci_write) via skills.sh - 2.2K combined installs across 10 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 308 stars, AGPL-3.0 license, `main` branch, last pushed 2026-12-12. Nine skills live at `skills/<name>/SKILL.md` with a shared `skills/_shared/` config module; the README is bilingual (English and Chinese).

**Category:** Academic research workflow

**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 19 Pass, 6 Warn, 2 Fail.

shzhao27208/aut_sci_write is a modular academic research suite that automates the full paper lifecycle, from literature discovery and DOI-routed download through deep PDF analysis, figure extraction, review writing, Zotero sync, and two output formats (PPTX and HTML). It describes itself as an autonomous scientific writer with nine in-tree skills and a single shared configuration file.

The suite is AGPL-3.0 licensed, which carries copyleft obligations, and the README is written in both English and Chinese. Several skills depend on PyMuPDF (also AGPL-3.0), and sci-figure bundles a layout model redistributed from zotero-figure.

## Installation

Claude Code plugin (recommended):

```
/plugin marketplace add ShZhao27208/Aut_Sci_Write
/plugin install academic-skills@shuozhao
```

skills.sh one-line install (all 9 skills, global):

```bash
npx skills add ShZhao27208/Aut_Sci_Write -g -y
```

After either install, the Python-based skills need their dependencies:

```bash
pip install -r requirements.txt
```

The sci-figure and sci-ppt command-line tools install once from a clone:

```bash
pip install -e skills/sci-figure -e skills/sci-ppt
```

A Docker path (`docker-compose build` then `docker-compose up -d`) is also documented. On first use a skill creates `~/.aut_sci_write/.env` with templates for the optional publisher API keys.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sci-ppt | 299 | Build editable academic PowerPoint decks from a paper or notes. |
| sci-search | 295 | Search arXiv, PubMed, Web of Science, Springer and more with impact factors. |
| sci-extract | 282 | Read a paper end to end and extract insights, figures, and critique. |
| sci-review | 280 | Draft literature reviews and peer-review rebuttals. |
| sci-figure | 276 | Detect figures in a PDF and export them at 600 DPI with captions. |
| sci-zotero | 275 | Sync a Zotero library and add citations by DOI, ISBN, or PMID. |
| sci-html | 220 | Convert papers into interactive HTML slide decks and reports. |
| sci-download | 183 | Download paper PDFs with DOI routing across eight sources. |
| sci-polish | 92 | Polish papers: reduce AI-detection traces plus eight-dimension quality. |
| Sh_Sci_Fig | 12 | Indexed listing with no matching directory in the current tree; verdict cells read not parsed. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

This is a genuinely end-to-end academic pipeline in one install: search with JCR tier and impact factor data, DOI-routed downloads across eight sources, structured insight extraction with a multi-source harvester, figure detection with a bundled layout model, review and rebuttal writing, Zotero integration, and two output formats. A Hermes agent handed a stack of PDFs can move from "find related work" to "deliver a seminar deck" without leaving the suite.

Two pieces stand out. The polish skill runs a two-stage pipeline that first reduces AI-detection traces (targeting GPTZero, Turnitin, and Originality.ai) and then applies an eight-dimension quality pass, which is a considered approach to a real submission problem. The sci-ppt skill measures every text block with real font metrics and rejects overflowing slides, so the decks it produces are actually usable.

The cost is setup: these are Python skills, not pure SKILL.md files, so the dependencies must be installed separately, and the AGPL-3.0 license matters if you expose the pipeline as a service.

## Usage

| You say | What happens |
|---|---|
| "Find high-impact papers on perovskite solar cells" | sci-search queries seven sources and annotates JCR tier and impact factor. |
| "Download the PDF for this DOI" | sci-download routes the DOI prefix to the matching source. |
| "Extract the key findings from paper.pdf" | sci-extract reads the paper and returns structured insights and critique. |
| "Extract Figure 3 at 600 DPI" | sci-figure detects and crops the figure with its caption. |
| "Write a literature review on GNNs" | sci-review drafts the review from the search results. |
| "Turn this paper into a seminar deck" | sci-ppt builds an editable PPTX and rejects overflowing slides. |
| "Polish this paper for submission" | sci-polish reduces AI traces and runs the eight quality dimensions. |

## Verification

Probe one shipped skill on the `main` branch (returns 200):

```bash
curl -fsSL https://raw.githubusercontent.com/shzhao27208/aut_sci_write/main/skills/sci-search/SKILL.md | head -12
```

Nine skills live at `skills/<name>/SKILL.md`, with a shared `skills/_shared/env_config.py` that all skills read for API keys.

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sci-ppt | Pass | Pass | Warn |
| sci-search | Pass | Pass | Warn |
| sci-extract | Pass | Pass | Warn |
| sci-review | Pass | Pass | Pass |
| sci-figure | Pass | Pass | Warn |
| sci-zotero | Pass | Pass | Fail |
| sci-html | Pass | Pass | Warn |
| sci-download | Pass | Warn | Fail |
| sci-polish | Pass | Pass | Pass |
| Sh_Sci_Fig | not parsed | not parsed | not parsed |

The sample covers 10 of 10 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 2,214 combined installs across 10 indexed listings; 308 GitHub stars; AGPL-3.0; last pushed 2026-12-12. Counts drift over time.
- AGPL-3.0 is copyleft: providing the skills over a network can trigger source-sharing obligations. Several skills depend on PyMuPDF (AGPL-3.0), and sci-figure bundles a layout model redistributed from zotero-figure (AGPL-3.0-or-later).
- Sh_Sci_Fig (12 installs) has no matching directory in the current tree, and its verdict cells read "not parsed".
- Snyk Fails on sci-zotero and sci-download (sci-download also carries a Socket Warn); sci-ppt, sci-search, sci-extract, sci-figure, and sci-html carry Snyk Warns.
- The Python skills need their dependencies installed separately (`requirements.txt`, plus editable installs for sci-figure and sci-ppt); the plugin manager does not install Python packages.
- Publisher APIs (Web of Science, Scopus, Springer, IEEE) are optional; the skills run on open sources without keys, but full text and higher rate limits need the keys.

## Related

- [PaperSpine - Academic Paper Workflow Setup](/hermes/skills/catalog/wubing2023-paperspine-setup)
- [Nature Paper Skills - Manuscript Workflow Setup](/hermes/skills/catalog/boom5426-nature-paper-skills-setup)
- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `pip install -r requirements.txt` after the npx install, or the Python skills will not run.
- Leave the `.env` keys empty for open sources (CrossRef, OpenAlex, arXiv, Europe PMC); fill only the publisher keys you actually use.
- Choose sci-html for web output and sci-ppt only when you need a `.pptx` file.
- The PromptScript "global skill installation" error is harmless; drop the `-g` flag to silence it.
- Mind AGPL-3.0 obligations if you expose these skills behind a service.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
