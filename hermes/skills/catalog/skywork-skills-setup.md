---
title: "Skywork Skills - AI Office Suite Setup"
description: "skyworkai/skywork-skills: 2.5K combined installs across 6 indexed listings of AI office skills for PPT, documents, Excel, images, search, and music."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skywork-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "office", "ppt", "excel", "music"]
---

# Skywork Skills - Setup Guide

**Source:** [skyworkai/skywork-skills](https://www.skills.sh/skyworkai/skywork-skills) via skills.sh - 2.5K combined installs across 6 indexed listings

**GitHub:** [SkyworkAI/Skywork-Skills](https://github.com/SkyworkAI/Skywork-Skills), 209 stars, MIT license, branch main, last pushed 2026-04-02, not archived. The 6 indexed skills live in skywork-<name>/SKILL.md folders; the document skill's directory is named skywork-doc while its listing is named skywork-document.

**Category:** Office Productivity - AI PPT, document, Excel, image design, search, and music generation skills

**Quality Tier:** 🟡 Yellow. 2 of 6 skills carry published verdicts: 4 Pass, 2 Warn, 0 Fail; the other four return no verdict cells.

SkyworkAI's Skywork Skills turn the Skywork AI office suite into procedures a coding agent can follow. The six skills cover generating and editing PowerPoint decks, writing professional documents (docx, pdf, html, markdown), AI spreadsheet work with formulas and charts, image generation and editing via the Skywork Image API, real-time web search through the Skywork Search API, and music creation through the Mureka AI API. Each skill loads by description match and ships its own scripts plus an API-key helper reference.

The suite is harness-agnostic: the README documents npx skills, Claude Code, Codex CLI, OpenCode, ClawHub, and OpenClaw install paths, and the skills work with any skills-compatible agent. The install index lists 6 skills; the table below shows all 6.

## Installation

Install the set from skills.sh:

```bash
npx skills add git@github.com:SkyworkAI/Skywork-Skills.git
```

Other documented install paths: add the repo contents to a `/.claude` folder for Claude Code; copy the `skills/` directory into `~/.codex/skills` for Codex CLI; clone the full repo into `~/.opencode/skills/skywork-skills` for OpenCode; or copy the six skill folders into `~/.openclaw/workspace/skills/` and run `openclaw gateway restart`. Individual skills are also published on ClawHub.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| skywork-ppt | 672 | Generate, imitate, and edit PowerPoint decks from a topic, template, or natural-language edits (Skywork PPT) |
| skywork-document | 383 | Generate professional documents (docx, pdf, html, markdown) with automatic web search (Skywork Document) |
| skywork-excel | 374 | Create Excel files with data, formulas, and charts; analyze existing files (Skywork Excel) |
| skywork-design | 362 | Generate and edit images via the Skywork Image API: posters, logos, illustrations (Skywork Design) |
| skywork-search | 358 | Real-time web search via the Skywork Search API for research and fact-checking (Skywork Search) |
| skywork-music-maker | 350 | Create music with the Mureka AI API: songs, instrumentals, lyrics, vocal cloning (Skywork Music Maker) |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This is a complete office suite packaged as six focused agent skills, and it is a good reference for how a vendor turns cloud APIs into composable procedures. Each skill names the phrasings a user actually types, across four languages in the PPT skill, so the right skill loads by description match rather than explicit naming. The six-skill surface stays cheap to browse in context, and adjacent work chains naturally: a search pass for current facts feeds a document draft, and a generated document can move into a deck. Because the skills call Skywork's hosted Image, Search, and Mureka APIs, the heavy lifting runs off-box while the agent keeps a small, reviewable procedure layer.

## Usage

| You say | What happens |
|---|---|
| "Generate a PPT about X" | skywork-ppt builds the deck from the topic |
| "Use this template" | skywork-ppt imitates an existing .pptx style or template |
| "Edit slide 3 and change the background" | skywork-ppt applies natural-language edits or local file operations |
| "Write a report with current data" | skywork-document generates docx/pdf/html/markdown with automatic web search |
| "Build a spreadsheet with charts" | skywork-excel creates the Excel file and can analyze existing ones |
| "Make a poster for my product" | skywork-design generates the image via the Skywork Image API |
| "Make me a chill lo-fi beat" | skywork-music-maker creates music via the Mureka API |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/SkyworkAI/Skywork-Skills/main/skywork-ppt/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| Skywork-ppt | Pass | Warn | Warn |
| Skywork Document | not parsed | not parsed | not parsed |
| Skywork Excel | not parsed | not parsed | not parsed |
| Skywork Design | not parsed | not parsed | not parsed |
| Skywork Search | not parsed | not parsed | not parsed |
| skywork-music-maker | Pass | Pass | Pass |

Only 2 of 6 skills carry published verdicts: skywork-ppt warns on Socket and Snyk, and skywork-music-maker passes all three. The other four (Skywork Document, Excel, Design, and Search) return no verdict cells from any scanner.

## Limitations

- Snapshot data, verified 2026-12-02: 2,499 combined installs across 6 indexed listings; 209 GitHub stars; MIT license; last pushed 2026-04-02. Counts drift over time.
- Only 2 of 6 skills have published security verdicts; the other four return no verdict cells from any scanner.
- The document skill's listing is named skywork-document but its repo directory is skywork-doc; install and probe it by the directory name.
- Each skill calls Skywork's hosted cloud APIs (Skywork Image, Search, PPT, and Mureka), so an account and API key are required and are not bundled.
- The repo was last pushed in April 2026, so the suite has been quiet for several months before this snapshot.

## Related

- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)
- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)
- [WPS Skills - Office Automation via MCP Tools](/hermes/skills/catalog/wps-skills-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Skills load by description match, so phrase the task and the right skill loads rather than naming one.
- To invoke a skill deliberately, name it: "use the skywork-ppt skill."
- Read each SKILL.md's trigger keywords; they list the exact phrasings a user types, including non-English ones.
- The API-key helper reference under each skill covers how the agent obtains and stores the key.
- Install the whole set and let composition work: search feeds documents, documents feed decks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
