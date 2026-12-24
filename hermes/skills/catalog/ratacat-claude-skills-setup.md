---
title: "Ratacat Claude Skills - Curated Coding Skills Setup"
description: "ratacat/claude-skills: 4.2K combined installs across 96 listings; curated Claude Code skills for search, clean code, design, docs, and databases."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ratacat-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "code quality", "search tools"]
---

# Ratacat Claude Skills - Setup Guide

**Source:** [ratacat/claude-skills](https://www.skills.sh/ratacat/claude-skills) via skills.sh - 4.2K combined installs across 96 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 62 stars, no LICENSE file, main branch, last pushed 2026-02-11, skills under skills/ with a shared .system/ helper set, 364 files.
**Category:** Coding skills library / Claude Code knowledge (search, code quality, design, docs, databases)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 49 Pass, 8 Warn, 3 Fail.

Ratacat Claude Skills is a curated collection of reusable Claude Code skills that load automatically when relevant. The 96 indexed listings span a wide surface: search and retrieval (ripgrep, brave-search, annas-archive-ebooks), code quality (clean-code, design-patterns, ts-morph-analyzer), documentation (writing-documentation, documentation-scraper, claude-md-authoring), and data (postgres-query-expert, data-systems-architecture).

The suite is notable for its long tail of reviewer and workflow skills: dozens of specialized reviewers (Kieran's Rails, TypeScript, and Python reviewers, design and code simplicity reviewers) plus a workflows-* family and a set of agent-native architecture and authoring skills. The README documents a smaller core subset, while the full skills/ tree carries roughly ninety skills including the .system/ skill-creator and skill-installer helpers.

## Installation

The README carries no npx skills add line. The skills.sh listing command is:

```bash
npx skills add ratacat/claude-skills
```

The README's own install path is a git clone plus a symlink into the Claude skills directory, with a copy option for single skills:

```bash
git clone https://github.com/jaredsmith/claude-skills.git ~/claude-skills
ln -s ~/claude-skills/skills ~/.claude/skills
cp -r skills/clean-code ~/.claude/skills/
```

Note the clone URL still points at jaredsmith/claude-skills, an upstream fork; the skills.sh listing and this guide follow ratacat/claude-skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ripgrep | 437 | Search text in files and codebases; find files by pattern when grep or find is too slow. |
| clean-code | 365 | Apply Clean Code principles (naming, functions, classes, errors, tests) when writing, reviewing, or refactoring. |
| annas-archive-ebooks | 331 | Look up book content and download ebooks by title or author from Anna's Archive. |
| brave-search | 275 | Search the web for current or cited answers, not for local code or files. |
| design-patterns | 136 | Apply GoF and enterprise architecture patterns when designing or refactoring code structure. |
| web-interface-design | 118 | Design or review web UI: forms, buttons, layouts, color systems, and accessibility. |
| ebook-extractor | 115 | Extract text from EPUB, MOBI, and PDF ebooks into plain text. |
| writing-documentation | 74 | Write concise technical docs (READMEs, guides, API docs) using Elements of Style. |
| postgres-query-expert | 68 | Construct and optimize PostgreSQL 16 queries, schema, and introspection. |
| data-systems-architecture | 68 | Design databases for data-heavy apps: schema, indexing, storage, and scale trade-offs. |
| documentation-scraper | 62 | Scrape documentation sites into markdown for AI context, sitemap first. |
| medium-paywall-bypass | 59 | Read paywalled Medium articles through free mirror services. |
| ts-morph-analyzer | 55 | Trace TypeScript and JavaScript call chains, signatures, and code smells. |
| claude-md-authoring | 51 | Create and review CLAUDE.md configuration files for Claude Code. |
| modern-web-app-architecture | 51 | Design modern JS and TypeScript web apps: rendering, state, performance, testing. |
| brainstorming | 49 | Explore intent, approaches, and design decisions before implementing a feature. |

The remaining 80 indexed listings range from 18 to 48 installs.

## Why This Matters for Hermes Agents

Most of this suite is plain knowledge files, which makes it cheap to borrow selectively. The search and retrieval skills map directly onto the kinds of tasks a Hermes agent already does, and clean-code plus design-patterns give a reusable bar for code review without building one from scratch.

The reviewer family is the most transferable asset: a dozen domain reviewers encode specific opinions (Rails style, Python, TypeScript, frontend races) as load-on-demand skills. An agent can attach the reviewer that matches the stack instead of carrying a single generic review prompt.

For builders authoring their own skills, the .system/ skill-creator and the creating-agent-skills reference set are a working template for the SKILL.md format, frontmatter triggers, and progressive disclosure.

## Usage

| You say | What happens |
|---|---|
| "Search my codebase for every call to this function" | Loads ripgrep and runs pattern search across files. |
| "Review this code before I merge it" | Loads clean-code and checks naming, functions, classes, and error handling. |
| "What is the current version of this library?" | Loads brave-search and fetches current web results with citations. |
| "Download the PDF of this book" | Loads annas-archive-ebooks and searches then downloads the matching ebook. |
| "Extract the text from this EPUB" | Loads ebook-extractor and converts the file to plain text. |
| "Why is this PostgreSQL query slow?" | Loads postgres-query-expert and analyzes the query plan and indexes. |
| "Write a CLAUDE.md for this repo" | Loads claude-md-authoring and drafts the configuration file. |

## Verification

Confirm two skill files exist on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ratacat/claude-skills/main/skills/ripgrep/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ratacat/claude-skills/main/skills/clean-code/SKILL.md | head -12
```

After installing, read a skill's frontmatter description to confirm the trigger wording, since that wording is what loads the skill automatically.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ripgrep | Pass | Pass | Pass |
| clean-code | Pass | Pass | Pass |
| annas-archive-ebooks | Warn | Warn | Warn |
| brave-search | Pass | Pass | Warn |
| design-patterns | Pass | Pass | Pass |
| web-interface-design | Pass | Pass | Pass |
| ebook-extractor | Pass | Pass | Pass |
| writing-documentation | Pass | Pass | Pass |
| postgres-query-expert | Pass | Pass | Pass |
| data-systems-architecture | Pass | Pass | Pass |
| documentation-scraper | Pass | Pass | Warn |
| medium-paywall-bypass | Fail | Warn | Fail |
| ts-morph-analyzer | Pass | Pass | Pass |
| claude-md-authoring | Pass | Pass | Pass |
| modern-web-app-architecture | Pass | Pass | Pass |
| brainstorming | Pass | Pass | Pass |
| terminal-ui-design | Pass | Pass | Pass |
| beautiful-mermaid-ascii | Warn | Pass | Pass |
| project-setup | Fail | Pass | Warn |
| rclone | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. 49 of 60 scanner cells pass, with 8 Warn and 3 Fail. The Fail flags sit on medium-paywall-bypass (which fetches external mirrors) and project-setup, both worth a manual look before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 4,227 combined installs across 96 indexed listings; 62 GitHub stars; no LICENSE file; last pushed 2026-02-11. Counts drift over time.
- The README states MIT but the tree has no root LICENSE file and GitHub reports no license; confirm licensing before redistributing.
- The README's skill table names some skills differently from the indexed listings (for example assembly-ai-streaming vs assemblyai-streaming, writing-claude-skills vs writing-skills).
- The README quick-start clone URL points at jaredsmith/claude-skills rather than ratacat/claude-skills.
- Most of the 96 listings are small reviewer or workflow skills with under 30 installs each.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)
- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install individual skills with the copy option rather than symlinking the whole tree.
- Use ripgrep and brave-search as lightweight replacements for larger search tooling.
- Attach the reviewer that matches your stack instead of a generic review prompt.
- Read the creating-agent-skills references before authoring your own SKILL.md files.
- Keep the .system/ skill-creator out of your agent context; it is authoring tooling, not runtime knowledge.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
