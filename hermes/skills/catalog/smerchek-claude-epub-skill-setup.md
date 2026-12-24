---
title: "Markdown to EPUB - Claude EPUB Converter Skill Setup"
description: "smerchek/claude-epub-skill: 0.8K combined installs across 1 listing; converts markdown and chat summaries into EPUB3 ebooks for Kindle and e-readers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/smerchek-claude-epub-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "epub", "ebook", "markdown", "document conversion"]
---

# Markdown to EPUB - Setup Guide

**Source:** [smerchek/claude-epub-skill](https://www.skills.sh/smerchek/claude-epub-skill) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 177 stars, MIT license, `main` branch, last pushed 2025-10-18, a single skill under `markdown-to-epub/` with SKILL.md, scripts and REFERENCE.md, 18 files.
**Category:** Document conversion / ebook generation (markdown to EPUB3)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Markdown to EPUB (smerchek/claude-epub-skill) is a single Claude agent skill that converts markdown documents, chat summaries and research reports into EPUB3 ebooks readable on Apple Books, Amazon Kindle, Google Play Books, Kobo and any standard EPUB reader. It is built in Python on ebooklib and markdown2.

The skill detects chapters from H1 headers and sections from H2 through H6, preserves full markdown formatting, styles code blocks and tables, and extracts metadata from YAML frontmatter. It ships a test suite and a reference document, and the README positions it as production-ready for turning conversation output into portable ebooks.

## Installation

The README documents a pip install and a test run; it carries no `npx skills add` line. The skills.sh listing command is `npx skills add smerchek/claude-epub-skill`.

Install the Python dependencies and verify:

```bash
pip install -r markdown-to-epub/requirements.txt
python test_epub_skill.py
```

When registered as a Claude skill, you can then just ask Claude to convert markdown to an EPUB, either from pasted text or a file path.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| markdown-to-epub-converter | 790 | Convert markdown documents, chat summaries and research reports into styled EPUB3 ebooks. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Long research output and conversation summaries rarely need to stay in a chat window; people read them as documents. A single-purpose EPUB conversion skill closes that gap, turning an agent's markdown output into a portable, device-agnostic ebook without a heavyweight pipeline.

The chapter and section detection is the useful contract: H1 headers become chapters and H2 through H6 become sections, so the source document's structure maps directly into the ebook's navigation. Metadata flows from YAML frontmatter, which means the same header a builder already writes can drive the book's title and author.

For builders shipping reading products, the EPUB3 structure with proper NCX and NAV navigation is a working reference for a compliant, responsive ebook, with the edge cases (empty content, special characters, long documents) already handled.

## Usage

| You say | What happens |
|---|---|
| "Convert this markdown to an EPUB ebook" | The skill parses the markdown and returns an EPUB3 file. |
| "Convert research_notes.md to an EPUB" | Reads the file path and generates the ebook from its content. |
| "Make an ebook of our chat summary" | Treats the conversation summary as markdown and builds the book. |
| "Add a title and author to this book" | Pulls the fields from YAML frontmatter into the EPUB metadata. |
| "Check the skill works before I use it" | Runs the test suite to confirm markdown and EPUB generation pass. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/smerchek/claude-epub-skill/main/markdown-to-epub/SKILL.md | head -20
```

After installing, run `python test_epub_skill.py` to confirm markdown processing, EPUB generation and edge cases pass, then inspect the generated `.epub` in a reader.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| markdown-to-epub-converter | Pass | Pass | Pass |

The single sampled skill passes all three scanners with no warnings or failures. It is a local Python tool with pinned dependencies (ebooklib and markdown2), so the risk surface is small, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 790 combined installs across 1 indexed listing; 177 GitHub stars; MIT; last pushed 2025-10-18. Counts drift over time.
- The README states the skill "follows the same license as the Claude Cookbooks project" while the repository metadata and LICENSE file report MIT; confirm before redistributing.
- Conversion runs locally in Python, so an agent needs a Python runtime and the pip dependencies installed to use it.
- Kindle-specific formats (.mobi, .azw3) and direct Kindle upload are listed as future enhancements, not current features.
- EPUB readers apply their own fonts and styling, so rendered output will vary from reader to reader.

## Related

- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [LLM Council - Five Advisor Decision Skill Setup](/hermes/skills/catalog/aiwithremy-claude-skills-llm-council-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Put title, author, language and date in YAML frontmatter so the ebook metadata fills in automatically.
- Use H1 headers for chapter boundaries and H2 through H6 for sections to get a clean table of contents.
- Run the test suite once after install to confirm the environment before generating real ebooks.
- Keep an eye on file size if you embed large content, and compress externally when needed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
