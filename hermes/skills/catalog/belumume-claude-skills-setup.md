---
title: "Belumume Claude Skills - Documents and Obsidian Setup"
description: "belumume/claude-skills: 0.5K combined installs across 11 listings; DOCX document, RTL translation, Obsidian and workflow skills for Claude."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/belumume-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "docx", "obsidian", "rtl translation", "workflow"]
---

# Belumume Claude Skills - Setup Guide

**Source:** [belumume/claude-skills](https://www.skills.sh/belumume/claude-skills) via skills.sh - 0.5K combined installs across 11 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 47 stars, no LICENSE file, `main` branch, last pushed 2026-12-28, skills at the repo top level (`<skill>/SKILL.md`) plus a `plugins/pdf-guard` plugin and `web-desktop-exports/`, 63 files.
**Category:** Documents, Obsidian and workflow (DOCX patterns, RTL translation, brainstorming, retrospectives, compaction)
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 27 Pass, 3 Warn, 3 Fail.

belumume/claude-skills is a personal collection of Claude skills and plugins, growing as the author discovers patterns and solves real-world problems. The 11 indexed listings span document processing (DOCX patterns, template filling, RTL translation), knowledge management (Obsidian vaults) and workflow automation (brainstorming, retrospectives, autonomous loops, compaction checks).

The repository also ships a pdf-guard plugin that blocks direct PDF reads to prevent context crashes, and web-desktop export ZIPs for the document skills. Two indexed listings (obsidian-study-vault-builder and rlm-orchestrator) carry installs and verdicts but have no directory in the current tree.

## Installation

The README installs skills by copying and plugins via the Claude plugin command:

```bash
cp -r claude-skills/skill-name ~/.claude/skills/
claude plugin install plugin-name@belumume/claude-skills
```

The skills.sh listing command is `npx skills add belumume/claude-skills`; the README itself carries no `npx skills add` line. For the web or desktop client, upload the ZIPs from `web-desktop-exports/` through Settings, Capabilities.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ralph-loop | 220 | Activate an autonomous loop mode for iterative task completion with clear criteria. |
| rtl-document-translation | 82 | Translate DOCX documents to Arabic, Hebrew and Urdu while preserving formatting and tables. |
| obsidian-study-vault-builder | 41 | Deprecated companion skill; its academic study vault patterns were folded into obsidian-vault-builder. |
| docx-advanced-patterns | 39 | Advanced python-docx patterns for nested tables and complex cell structures. |
| document-quality-standards | 36 | Quality patterns for professional DOCX, PDF, XLSX and PPTX output. |
| obsidian-vault-builder | 26 | Operate an Obsidian vault from Claude Code with capture, plugin and query patterns. |
| docx-template-filling | 22 | Fill DOCX template forms while preserving the original structure. |
| rlm-orchestrator | 20 | No counterpart in the current tree; not described in the README. |
| deep-brainstorming | 13 | Research-hardened brainstorming for high-stakes architecture decisions. |
| project-retrospective | 5 | Multi-agent retrospective across sessions with decision logs and mistake patterns. |
| compaction-check | 2 | Answer whether a session is ready to compact by re-deriving the answer. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Document work is where agents most often corrupt what matters: a filled template that loses its footer, an RTL translation that breaks a table, a PDF that blows up the context window. This suite attacks exactly those failure modes, with skills that preserve structure rather than paste text.

For builders running long sessions, the workflow skills earn their place. compaction-check answers the operator's compaction question by re-deriving it instead of recalling it, and project-retrospective pulls structured findings from session exports, so context and decisions survive across sessions rather than evaporating.

The Obsidian skills give a Hermes agent a maintained path into a knowledge base, with plugin selection, Local REST API integration and the rendering pitfalls (Mermaid, LaTeX, wikilinks) documented ahead of time.

## Usage

| You say | What happens |
|---|---|
| "Translate this DOCX to Arabic" | Loads rtl-document-translation and returns the document with formatting, tables and layout preserved. |
| "Fill this DOCX template form" | Loads docx-template-filling and inserts values without altering the original structure. |
| "Set up an Obsidian vault for my studies" | Loads obsidian-vault-builder and applies the capture, plugin and query patterns. |
| "Brainstorm this architecture decision with research" | Loads deep-brainstorming and runs a multi-round, bias-audited evaluation. |
| "Run a retrospective on this project" | Loads project-retrospective and synthesizes decision logs and mistake patterns from exports. |
| "Am I ready to compact this session?" | Loads compaction-check and re-derives whether everything is compounded and non-stale. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/belumume/claude-skills/main/ralph-loop/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording. Note the skills live at the repository top level rather than under a `skills/` directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ralph-loop | Pass | Pass | Pass |
| rtl-document-translation | Pass | Pass | Pass |
| obsidian-study-vault-builder | Pass | Pass | Pass |
| docx-advanced-patterns | Pass | Pass | Warn |
| document-quality-standards | Pass | Pass | Pass |
| obsidian-vault-builder | Pass | Pass | Pass |
| docx-template-filling | Pass | Pass | Fail |
| rlm-orchestrator | Fail | Pass | Pass |
| deep-brainstorming | Pass | Pass | Warn |
| project-retrospective | Pass | Pass | Fail |
| compaction-check | Pass | Pass | Warn |

All 11 indexed listings are sampled, with 27 Pass, 3 Warn and 3 Fail across the three scanners. The three Fail cells land on docx-template-filling and project-retrospective (Snyk) and rlm-orchestrator (Gen Agent Trust Hub). The three Warn cells are all Snyk, on docx-advanced-patterns, deep-brainstorming and compaction-check.

## Limitations

- Snapshot data, verified 2026-12-29: 506 combined installs across 11 indexed listings; 47 GitHub stars; no LICENSE file; last pushed 2026-12-28. Counts drift over time.
- The repository has no LICENSE file, although the README's License section states MIT; treat licensing as unclear until a file lands.
- obsidian-study-vault-builder and rlm-orchestrator carry installs and verdicts but have no directory in the current tree.
- Skills live at the repository top level; the README's copy command uses a `claude-skills/skill-name` prefix that matches the README's own structure diagram.
- ralph-loop is Claude Code only and drives autonomous execution through Stop hooks; project-retrospective needs session exports via `/export`.

## Related

- [Obsidian Agent Skills - Markdown, Bases and Canvas](/hermes/skills/catalog/obsidian-skills-setup)
- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup)
- [Vibe Study Skills - Obsidian Study Notes Setup](/hermes/skills/catalog/szeyu-vibe-study-skills-setup)
- [Second Brain - Obsidian Vault Maintained by Agents Setup](/hermes/skills/catalog/second-brain-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let rtl-document-translation and docx-template-filling own the structure; ask for the result file, not the extracted text.
- Use compaction-check before any planned compaction so you compact only when the session is actually ready.
- Keep the pdf-guard plugin installed if your agent reads PDFs often; it blocks large reads before they crash the context.
- Set up document-quality-standards once as the baseline for all professional DOCX, PDF, XLSX and PPTX output.
- Treat obsidian-vault-builder's academic study patterns as the replacement for the deprecated obsidian-study-vault-builder listing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
