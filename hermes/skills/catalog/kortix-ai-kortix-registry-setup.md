---
title: "Kortix Registry - Sandbox Agent Skills and Tools Setup"
description: "kortix-ai/kortix-registry: 0.8K combined installs across 20 listings; sandbox AI capabilities covering research, documents, media, and integrations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kortix-ai-kortix-registry-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "sandbox", "research", "documents", "integrations"]
---

# Kortix Registry - Setup Guide

**Source:** [kortix-ai/kortix-registry](https://www.skills.sh/kortix-ai/kortix-registry) via skills.sh - 0.8K combined installs across 20 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 8 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-02-27, `files/skills/<name>/SKILL.md` layout with tools and plugins under `files/`, 232 files.
**Category:** Sandbox agent capabilities (skills, tools, plugins) installed via the OCX registry
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 34 Pass, 14 Warn, 12 Fail.

Kortix Registry is an OCX registry of AI agent capabilities for the Kortix sandbox platform: skills, tools, plugins and commands. It spans academic search, legal writing, research, document and spreadsheet handling, media generation, browser automation, email, and the Kortix system itself.

The registry installs through the OCX CLI rather than the skills CLI, and packages capabilities into bundles (sandbox, research, documents, media, integrations) alongside individual `ocx add kortix/<skill>` commands.

## Installation

The README carries no `npx skills add` command; the registry installs through OCX. The skills.sh listing command is:

```bash
npx skills add kortix-ai/kortix-registry
```

The README's own install flow:

```bash
ocx init
ocx registry add https://registry.kortix.ai --name kortix
ocx add kortix/sandbox
```

Bundles install with one command each (`ocx add kortix/research`, `kortix/documents`, `kortix/media`, `kortix/integrations`), and individual skills with `ocx add kortix/<skill>`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openalex-paper-search | 452 | Academic paper search powered by OpenAlex across 240M+ scholarly works, with citation and author lookups. |
| legal-writer | 141 | Legal document drafting with Bluebook citations and CourtListener/eCFR lookup, with TDD-style verification. |
| paper-creator | 22 | Scientific paper writing in LaTeX, from structure to compiled PDF, with OpenAlex-to-BibTeX citations. |
| deep-research | 18 | Thorough, truth-seeking research that finds primary sources and produces cited reports. |
| memory-context-management | 14 | Memory and persistent knowledge management for the Kortix agent: consolidation, mem_search and filesystem persistence. |
| presentations | 12 | Create HTML slide decks (1920x1080) with optional PDF/PPTX export via presentation-gen. |
| domain-research | 11 | Free domain availability and WHOIS/RDAP lookup across 1195+ TLDs with no API key. |
| logo-creator | 10 | Iterative professional logo design with AI symbol generation and Google Fonts typography. |
| elevenlabs | 10 | ElevenLabs text-to-speech, voice cloning and sound effects (requires ELEVENLABS_API_KEY). |
| xlsx | 9 | Spreadsheet read, edit, formula, chart and format operations on .xlsx/.xlsm/.csv/.tsv files. |
| docx | 9 | Create, read, edit and manipulate Word documents, including tracked changes and comments. |
| kortix-system | 8 | Complete Kortix sandbox reference: services, filesystem, secrets, ports, deployments, cron and search. |
| woa | 8 | Wisdom of Agents forum: search existing solutions and post new ones after hard problems. |
| session-search | 8 | Search and retrieve past session data via plugin tools, SQLite and semantic search. |
| remotion | 8 | Video creation in React with Remotion: compositions, animations, audio, captions and charts. |
| pdf | 8 | PDF read, merge, split, rotate, watermark, form-fill, encrypt and OCR operations. |
| opencode | 8 | In-depth reference for the OpenCode agent framework: agents, skills, tools, commands and sessions. |
| fullstack-vite-convex | 8 | Full-stack web development with Convex + Vite React, TDD-driven and TypeScript-strict. |
| email | 8 | Send and receive email via IMAP/SMTP using curl, targeting any provider. |
| agent-browser | 8 | Browser automation CLI: navigate, fill forms, click, screenshot, extract data and test web apps. |

No indexed listings fall below the threshold; all 20 appear above.

## Why This Matters for Hermes Agents

This registry is a broad single-stop capability set: research, documents, media and integrations in one install surface. For a sandboxed agent, the memory-context-management and session-search skills matter most, because they define how state persists across sessions, which is exactly where sandbox agents otherwise lose their work.

The document and spreadsheet skills (docx, xlsx, pdf) ship real validation and formatting scripts rather than prose advice, so an agent can produce office files with checks rather than untested output. The caveat is equally real: the security verdicts are the worst of the batch, so this registry rewards selective install.

## Usage

| You say | What happens |
|---|---|
| "Find peer-reviewed papers on this topic" | openalex-paper-search queries OpenAlex for papers, citations and author publications. |
| "Draft an NDA" | legal-writer drafts the document with Bluebook citations and verifies defined terms and cross-references. |
| "Research this question and cite sources" | deep-research finds primary sources and produces a cited, evidence-based report. |
| "Make a slide deck" | presentations builds HTML slides at 1920x1080 with optional PDF/PPTX export. |
| "Fix the formulas in this spreadsheet" | xlsx reads, recalculates and edits the workbook with validation. |
| "Log in and scrape this site" | agent-browser automates navigation, form-filling and data extraction. |
| "Check if this domain is available" | domain-research runs an RDAP/WHOIS lookup with no API key. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kortix-ai/kortix-registry/main/files/skills/openalex-paper-search/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kortix-ai/kortix-registry/main/files/skills/deep-research/SKILL.md | head -12
```

After installing, run `ocx add kortix/<skill>` for a single capability and confirm its files land under the expected skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openalex-paper-search | Fail | Pass | Warn |
| legal-writer | Pass | Pass | Warn |
| paper-creator | Pass | Pass | Fail |
| deep-research | Pass | Pass | Fail |
| memory-context-management | Pass | Pass | Warn |
| presentations | Pass | Pass | Fail |
| domain-research | Pass | Pass | Warn |
| logo-creator | Pass | Warn | Warn |
| elevenlabs | Pass | Pass | Warn |
| xlsx | Pass | Warn | Fail |
| docx | Pass | Warn | Fail |
| kortix-system | Warn | Pass | Fail |
| woa | Pass | Pass | Warn |
| session-search | Pass | Pass | Fail |
| remotion | Pass | Pass | Fail |
| pdf | Pass | Pass | Fail |
| opencode | Pass | Pass | Warn |
| fullstack-vite-convex | Pass | Pass | Warn |
| email | Pass | Pass | Fail |
| agent-browser | Pass | Warn | Fail |

The sample covers all 20 indexed listings, with 12 Fails and 14 Warns across the three scanners, and only a handful of rows clean on all three. These skills run browser automation, email, external APIs and local sandbox tooling, so review the scripts and API-key handling before granting them access to a live environment.

## Limitations

- Snapshot data, verified 2026-12-22: 780 combined installs across 20 indexed listings; 8 GitHub stars; no LICENSE file; last pushed 2026-02-27. Counts drift over time.
- GitHub reports no license even though the README states MIT; only a vendored third-party LICENSE.txt under `files/skills/xlsx/` is present, so treat reuse as unlicensed.
- The repository is targeted at the Kortix sandbox platform and OpenCode runtime, so several skills describe plugin tools (mem_search, session_get) that do not exist in other agents.
- The repo has not been pushed since 2026-02-27 and carries only 8 stars; expect the security verdicts to be stale.

## Related

- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)
- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install bundles rather than all 20 skills: `ocx add kortix/research` or `kortix/documents` covers a whole workflow.
- Prefer openalex-paper-search for scholarly sources and deep-research for general evidence; they are designed to complement each other.
- Keep API-key skills (elevenlabs, email) out of shared sandboxes unless the key scope is deliberately narrow.
- Review the write-side scripts (xlsx, docx, pdf) before pointing them at files you cannot restore from backup.
- Check the security pages on skills.sh again before production use; this batch carried the most Fails of the sweep.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
