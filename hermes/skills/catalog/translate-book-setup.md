---
title: "Translate Book - Whole-Book Translation Setup"
description: "deusyu/translate-book: 2.2K combined installs across 1 indexed listing, whole-book translation of PDF, DOCX, and EPUB into any language in parallel."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/translate-book-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "translation", "ebook", "pdf"]
---

# Translate Book - Setup Guide

**Source:** [deusyu/translate-book](https://www.skills.sh/deusyu/translate-book) via skills.sh - 2.2K combined installs across 1 indexed listing

**GitHub:** [deusyu/translate-book](https://github.com/deusyu/translate-book), 2,521 stars, MIT license, branch main, last pushed 2026-12-01, not archived. The SKILL.md sits at the repository root and drives a pipeline of Python scripts under scripts/.

**Category:** Translation - whole-book translation of PDF, DOCX, and EPUB into any language

**Quality Tier:** 🟢 Green. 1 of 1 skills sampled: 3 Pass, 0 Warn, 0 Fail verdicts across the three scanners.

deusyu/translate-book turns a whole book into a translation pipeline an agent can drive: convert the source to Markdown, split it into chunks, translate each chunk in parallel, validate the result, and rebuild HTML, DOCX, EPUB, and PDF. It accepts PDF, DOCX, EPUB, and Markdown input and targets any language code, with zh as the default.

The skill is built around integrity checks rather than raw speed. A manifest records the SHA-256 hash of each source chunk, every output is validated for a one-to-one match with its source, and runs resume from where they stopped instead of restarting. A glossary pins canonical translations for recurring names and terms so parallel workers do not drift on the same proper noun.

## Installation

```bash
npx skills add deusyu/translate-book
```

The command asks which agents to install for. To install globally for a single agent, pass `-a <agent> -g`; for example `npx skills add deusyu/translate-book -a cursor -g`.

Manual install into the shared skills directory:

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/deusyu/translate-book.git ~/.agents/skills/translate-book
```

Claude Code plugin install:

```
/plugin marketplace add deusyu/translate-book
/plugin install translate-book@translate-book
```

Prerequisites: macOS or Linux (native Windows is not supported; use WSL), Calibre with `ebook-convert` on PATH, Pandoc, and Python 3.

## What It Provides

skills.sh publishes a single indexed listing for this suite.

| Skill | Installs | Use For |
|---|---|---|
| translate-book | 2,155 | Whole-book translation: convert, chunk, translate in parallel, validate, and build HTML, DOCX, EPUB, and PDF |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

translate-book is a worked reference for a problem that defeats naive translation: a full book does not fit one context window, and translating it in a single session drifts and truncates. The skill solves it with a pipeline of small, deterministic steps. Each chunk goes to a separate worker with a fresh context, so no single translation accumulates context and the output never truncates mid-book. A manifest of SHA-256 hashes ties every chunk to its source, and the merge refuses empty, blank, or mismatched chunks rather than silently dropping content. Resumability means an interrupted run continues from the last valid chunk instead of starting over, and a glossary keeps recurring names and terms consistent across the whole book. The result is a repeatable, verifiable book build rather than an agent's best-effort translation.

## Usage

| You say | What happens |
|---|---|
| "Translate /path/to/book.pdf to Chinese" | the skill converts, chunks, translates in parallel, validates, and builds HTML, DOCX, EPUB, and PDF |
| "Translate this EPUB to Japanese" | convert.py splits the EPUB into roughly 6,000-character chunks and translates each with a fresh context |
| "Resume the translation that stopped" | the run re-plans and skips chunks that already have valid, current output |
| "This technical PDF's formulas broke" | set the parser (MinerU, Marker, or docling) to pre-extract the PDF to Markdown before conversion |
| "A few passages need fixing after the build" | edit the affected output_chunkNNNN.md and re-run merge_and_build.py |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/deusyu/translate-book/main/SKILL.md
```

Confirm the tools the pipeline needs are present:

```bash
ebook-convert --version
pandoc --version
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| translate-book | Pass | Pass | Pass |

The single sampled skill returned Pass from all three scanners.

## Limitations

- Snapshot data, verified 2026-12-02: 2,155 combined installs across 1 indexed listing; 2,521 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- Native Windows is not supported; the scripts stop on Windows and require WSL or a macOS/Linux host.
- The skill needs Calibre (ebook-convert) and Pandoc installed, plus Python 3; it installs none of them.
- It requires an agent runtime that can launch parallel worker agents, one per chunk; runtimes that cannot do this are refused rather than translating in a single context.
- Translation quality is bounded by the source extraction: formula-heavy or multi-column PDFs should be pre-extracted with a layout-aware parser, or their structure degrades.
- Calibre's DOCX output cannot typeset MathML, so formulas appear there as flattened text followed by their TeX source.

## Related

- [Adobe Skills - PDF, Document and Creative Suite Setup](/hermes/skills/catalog/adobe-skills-setup)
- [Kami - PDF, PNG and Editable PPTX Layout Skill](/hermes/skills/catalog/kami-setup)
- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup)
- [Pilio Skills - Image and PDF Utility API Skills Setup](/hermes/skills/catalog/pilioai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as either a plugin or into a skills directory, never both; an agent that finds both copies loads both.
- Let the skill's own scripts read and write the book path and title; they pass book text through files so a hostile filename cannot run a shell command.
- For formula- or table-heavy PDFs, pre-extract to Markdown with MinerU or Marker before converting.
- Re-run the skill to resume; it skips chunks that already have valid, current output instead of re-translating the whole book.
- Fix small issues by editing the affected output_chunkNNNN.md and re-running merge_and_build.py rather than editing output.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
