---
title: "Prompts - Coding Agent Skill Library Setup"
description: "jr2804/prompts: 1.3K combined installs across 62 listings; a curated library of skills, commands and prompts for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jr2804-prompts-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "coding standards", "document automation", "standards drafting"]
---

# Prompts - Setup Guide

**Source:** [jr2804/prompts](https://www.skills.sh/jr2804/prompts) via skills.sh - 1.3K combined installs across 62 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-10, skills grouped by family under `skills/<family>/<skill>/SKILL.md`, plus `commands/` and prompt templates (461 files).
**Category:** Coding agent skills library
**Quality Tier:** 🟡 Yellow. 20 of 62 sampled skills, 3 scanners each: 53 Pass, 7 Warn, 0 Fail.

`prompts` is jr2804's curated, agent-neutral collection of skills, commands, and prompt templates for AI coding assistants. Rather than hand-writing the same guardrails in every repository, developers install a versioned, spec-validated library where a prompt improvement lands once and every project that installs it gets the fix.

The collection spans coding standards and discipline, document automation for Office and PDF, and a large standards-drafting family for 3GPP, ETSI, and ITU-T. Skills are grouped by family under `skills/`, with a binding `skills/AGENTS.md` contract that enforces agent neutrality and spec compliance.

## Installation

The README installs individual skills through the skills CLI (run via bunx), and the whole library through saddle-cli:

```bash
bunx skills add jr2804/prompts -a universal -y -s python-ultimate -s pdf
```

The equivalent npx form of the skills.sh listing is `npx skills add jr2804/prompts`. For the whole library, the README uses saddle-cli after a mise setup:

```bash
git clone https://github.com/jr2804/prompts.git
cd prompts
mise install
bunx saddle-cli --dry-run
bunx saddle-cli
```

The repo targets Python 3.14+ and validates skills against the Agent Skills Specification in CI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| python-ultimate | 259 | Comprehensive Python development: standards, CLI, linting, testing, refactoring, and uv. |
| scientific-figures | 103 | Create and export publication-quality scientific and technical figures. |
| docling-document-intelligence | 87 | Parse, convert, chunk, and analyze documents with Docling. |
| docx | 60 | Create, read, edit, and manipulate Word documents. |
| sdo-docx-formatting | 53 | Apply reusable .docx formatting conventions for standards documents. |
| docx-svg | 49 | Insert SVG images into Word .docx files. |
| pptx | 37 | Create, read, edit, and convert PowerPoint decks. |
| pdf | 37 | Read, merge, split, fill, and OCR PDF files. |
| xlsx | 36 | Open, read, edit, and create spreadsheet files. |
| sdo-writing-style | 36 | General writing principles for formal standards documents. |
| sdo-docx-operations | 36 | Operational guardrails for OOXML edits on .docx files. |
| sdo-writing-conventions | 35 | Mechanical writing conventions for SDO standards text. |
| output-quality | 32 | Detect and eliminate generic low-quality output patterns. |
| itut-recommendations | 32 | ITU-T Recommendation structure and approval processes. |
| coding-discipline | 32 | Behavioral guidelines to reduce common LLM coding mistakes. |
| itut-drafting | 31 | Draft ITU-T contribution .docx files. |
| itut-contributions | 31 | ITU-T contribution and TDoc submission procedures. |
| itut-basics | 31 | ITU-T structure, document types, and meeting procedures. |

The remaining 44 indexed listings range from 1 to 30 installs.

## Why This Matters for Hermes Agents

This repository is a maintained prompt library rather than a one-off skill, which matters for anyone who has hand-copied the same coding rules across repositories. Versioning the library means a single improvement propagates everywhere it is installed, instead of each project drifting its own copy.

The document family is a practical asset: docx, xlsx, pptx, and pdf skills cover the Office and PDF formats that show up in almost every business workflow, while docling-document-intelligence adds structured extraction and chunking for RAG pipelines.

The standards family is the deep differentiator. Skills for 3GPP, ETSI, and ITU-T draft formal standards documents with the correct structure, templates, and submission rules, with shared sdo-docx-formatting and sdo-writing-conventions skills underneath.

## Usage

| You say | What happens |
|---|---|
| "Write clean Python for this CLI" | python-ultimate applies standards, linting, and uv project conventions. |
| "Make a journal-quality figure from this data" | scientific-figures styles and exports a publication-grade plot. |
| "Convert this PDF to Markdown and chunk it" | docling-document-intelligence parses and chunks for RAG ingestion. |
| "Format this standards document" | sdo-docx-formatting applies the reusable .docx conventions. |
| "Draft an ITU-T contribution" | itut-drafting produces a template-structured contribution .docx. |
| "Clean up this AI-sounding text" | output-quality flags generic patterns and tightens the writing. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jr2804/prompts/main/skills/development/python-ultimate/SKILL.md | head -12
```

The README validates a skill against the Agent Skills Specification with `uvx --from skills-ref agentskills validate skills/development/python-ultimate`, which prints `Valid skill` when the skill conforms.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| python-ultimate | Pass | Pass | Warn |
| scientific-figures | Pass | Pass | Pass |
| docling-document-intelligence | Pass | Pass | Warn |
| docx | Warn | Pass | Warn |
| sdo-docx-formatting | Pass | Pass | Pass |
| docx-svg | Pass | Pass | Pass |
| pptx | Warn | Pass | Pass |
| pdf | Pass | Pass | Pass |
| xlsx | Warn | Pass | Warn |
| sdo-writing-style | Pass | Pass | Pass |
| sdo-docx-operations | Pass | Pass | Pass |
| sdo-writing-conventions | Pass | Pass | Pass |
| output-quality | Pass | Pass | Pass |
| itut-recommendations | Pass | Pass | Pass |
| coding-discipline | Pass | Pass | Pass |
| itut-drafting | Pass | Pass | Pass |
| itut-contributions | Pass | Pass | Pass |
| itut-basics | Pass | Pass | Pass |
| itut-patents | Pass | Pass | Pass |
| code-deduplication | Pass | Pass | Pass |

The sample covers 20 of 62 indexed listings, for 53 Pass, 7 Warn, and no Fail across the three scanners. The seven Warn verdicts sit on python-ultimate, docling-document-intelligence, docx, pptx, and xlsx.

## Limitations

- Snapshot data, verified 2026-12-21: 1,289 combined installs across 62 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-12-10. Counts drift over time.
- Only 20 of 62 listings are sampled for security verdicts; the remaining 42 are unverified by the scanners.
- Individual skills may carry their own license frontmatter, and the README notes the pdf skill declares proprietary terms in its LICENSE.txt, so check each skill before redistributing.
- The whole-library install path depends on mise and saddle-cli, which is more moving parts than a plain skills.sh install.
- The standards skills are specialized for 3GPP, ETSI, and ITU-T workflows and are less useful outside those standardization contexts.

## Related

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Marimo Pair - Notebook Agent Skill Setup](/hermes/skills/catalog/marimo-team-marimo-pair-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need by name with `-s` rather than pulling the whole 62-listing library.
- Keep `skills/AGENTS.md` in view when adding or changing a skill; it is the binding contract for spec compliance and agent neutrality.
- Use the family directories as a map: development, documents, standards, database, tools, mcp-servers, skill-tools, documentation, and misc.
- Validate any new or changed skill with `uvx --from skills-ref agentskills validate <path>` before committing.
- Prefer saddle-cli when you want the curated default set installed and kept in sync with a single command.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
