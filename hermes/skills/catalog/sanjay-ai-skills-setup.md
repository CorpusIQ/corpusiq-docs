---
title: "AI Skills - Hosted Services and Database Setup"
description: "sanjay3290/ai-skills: 10,147 combined installs across 25 indexed listings; 25 skills for hosted AI services, databases and Google Workspace."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sanjay-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "google workspace", "text to speech", "databases"]
---

# sanjay3290 - Setup Guide

**Source:** [sanjay3290/ai-skills](https://www.skills.sh/sanjay3290/ai-skills) via skills.sh - 10,147 combined installs across 25 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [sanjay3290/ai-skills](https://github.com/sanjay3290/ai-skills), 465 stars, Apache-2.0 license, branch main, last pushed 2026-11-02, not archived. 25 SKILL.md files, one per directory under skills/, most paired with a scripts/ folder and a requirements.txt.

**Category:** Hosted AI services and integrations - skills that drive Manus, ElevenLabs, Google TTS and similar services from a skill.

**Quality Tier:** 🟡 Yellow. 10 of 25 skills sampled: 15 Pass, 15 Warn, 0 Fail verdicts across the three scanners. Snyk returned Warn on eight of the ten sampled skills, Socket on six, and Gen Agent Trust Hub on one (gmail).

This repository packages a wide set of hosted services as portable agent skills that follow the Agent Skills Standard, so they run in Claude Code, Cursor, Codex, Gemini CLI and the other agents the README lists. The collection spans three groups: read-only database clients (postgres, mysql, mssql), Google Workspace integrations (gmail, calendar, docs, sheets, slides, drive, chat), and a set of hosted-AI and messaging skills that delegate work outward (manus, jules, grok-build, elevenlabs, google-tts, deep-research, notebooklm, telegram, whatsapp, apple-container).

The mechanism that keeps the pack credible is that the safety property is written into the skill text, not just promised. Each of the three database skills states that it blocks write operations such as INSERT, UPDATE, DELETE and DROP, and the Google Workspace skills use standalone OAuth with tokens stored in the system keyring rather than a plaintext file. Every skill is a small SKILL.md plus a scripts/ folder, there is no build step, and the README installs the whole set with a single CLI command.

## Installation

The README's primary path is the skills CLI, which installs one, several, or all 25 skills into your agent's skills directory:

```bash
npx skills add sanjay3290/ai-skills --skill postgres
npx skills add sanjay3290/ai-skills --skill postgres --skill mysql --skill mssql
npx skills add sanjay3290/ai-skills --all
```

Claude Code users can instead register the plugin marketplace and install the whole bundle:

```bash
/plugin marketplace add sanjay3290/ai-skills
/plugin install ai-skills@ai-skills
```

Several skills need a credential or dependency before first use: the database skills read a connections.json (a connections.example.json template ships in each), Google Workspace skills authenticate with a browser login, and ElevenLabs and Google TTS need an API key plus ffmpeg for multi-chunk output.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-drive | 855 | Search, list, download, upload, move and organize Drive files with standalone OAuth. |
| deep-research | 762 | Autonomous multi-step research via the Gemini Deep Research Agent; cited report in 2-10 minutes. |
| postgres | 662 | Read-only SQL queries against PostgreSQL; blocks INSERT, UPDATE, DELETE and DROP. |
| imagen | 637 | Image generation through Google Gemini. |
| mssql | 569 | Read-only SQL queries against SQL Server databases; blocks write operations. |
| google-calendar | 560 | List calendars, view events, schedule meetings and find free time. |
| google-docs | 533 | Create, read and edit Google Docs. |
| gmail | 496 | Search, read, send, draft and label email. |
| google-sheets | 492 | Read and write spreadsheet cells, ranges and metadata. |
| mysql | 435 | Read-only SQL queries against MySQL; blocks write operations. |
| google-slides | 405 | Read presentations, text and metadata. |
| manus | 400 | Delegate complex tasks to the Manus AI agent and return its report. |

The table lists the top 12 by installs; the other 13 indexed skills (jules, outline, notebooklm, elevenlabs, azure-devops, google-tts, google-chat, atlassian, grok-build, telegram, apple-container, whatsapp and gemini-api) ship in the same bundle.

## Why This Matters for Hermes Agents

These skills give a Hermes agent a set of single-purpose tools where it would otherwise guess at an API. The three database skills are the cleanest fit for Hermes's deterministic local lane: each runs read-only SQL against a configured connection and blocks INSERT, UPDATE, DELETE and DROP, so a query against a live database cannot mutate state and stays verifiable against the same source a human would check. The Google Workspace skills are a lighter alternative to the full Google Workspace MCP server, using standalone OAuth with keyring-stored tokens, so a Hermes agent can read and write Drive, Docs, Sheets, Calendar and Gmail without standing up a separate MCP process. The hosted-AI skills (Manus, ElevenLabs, Google TTS, Deep Research, NotebookLM) are API-backed and belong in the escalated lane, because they cost money per call and return vendor output rather than a locally checkable fact. What makes the collection credible is the tree itself: every skill is a short SKILL.md plus a scripts/ folder with no build step. For a Hermes agent the recurring win is removing a manual step, reading a database, fetching a calendar, or turning a document into audio, without writing a bespoke integration for each service.

## Usage

| You say | What happens |
|---|---|
| "Query the orders table for last week's signups" | The postgres skill runs a read-only SELECT and returns rows; write operations are blocked. |
| "Search my Gmail for invoices from last month" | The gmail skill authenticates via OAuth, searches, and returns matching threads. |
| "Narrate this PDF as audio" | The elevenlabs skill extracts the text and calls the ElevenLabs API, returning an audio file. |
| "Research the competitive landscape of EV batteries" | The deep-research skill runs a Gemini Deep Research job and returns a cited report in 2-10 minutes. |
| "Delegate a bug fix to Manus" | The manus skill sends the task to the Manus AI agent and returns its report. |
| "Schedule a meeting on Thursday" | The google-calendar skill finds free time and creates the event on your calendar. |

## Verification

```bash
# Install and confirm the skill landed in your agent's skills dir
npx skills add sanjay3290/ai-skills --skill postgres
ls ~/.claude/skills/postgres/SKILL.md

# Read the raw SKILL.md at the exact branch path
curl -sL https://raw.githubusercontent.com/sanjay3290/ai-skills/main/skills/postgres/SKILL.md | head -5

# Confirm the safety claim is present before you ever run a script
grep -i "read-only" ~/.claude/skills/postgres/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-drive | Pass | Warn | Warn |
| deep-research | Pass | Pass | Warn |
| postgres | Pass | Pass | Warn |
| imagen | Pass | Pass | Pass |
| mssql | Pass | Pass | Pass |
| google-calendar | Pass | Warn | Warn |
| google-docs | Pass | Warn | Warn |
| gmail | Warn | Warn | Warn |
| google-sheets | Pass | Warn | Warn |
| mysql | Pass | Warn | Warn |

Across the 30 sampled cells there are 15 Pass, 15 Warn and 0 Fail verdicts; Snyk and Socket flag the Google Workspace and messaging skills, while the database and image skills are the cleanest.

## Limitations

- Snapshot data, verified 2026-12-04: 10,147 combined installs across 25 indexed listings; 465 GitHub stars; Apache-2.0 license; last pushed 2026-11-02. Counts drift over time.
- The Google Workspace skills require a Google Workspace account; the README notes personal Gmail accounts are not supported.
- The hosted-AI skills make outbound API calls and several are metered: Deep Research runs $2-5 per task, and ElevenLabs and Google TTS need API keys plus ffmpeg for multi-chunk output.
- whatsapp is an unofficial client (pywhat) rather than the WhatsApp Business/Cloud API.
- Most skills carry a requirements.txt and per-skill auth scripts, so configuration is per-skill rather than one global setup.

## Related

- [Google Skills - Official Google Agent Skills](/hermes/skills/catalog/google-skills-setup) - overlapping Google-hosted API and Workspace territory.
- [Neon Postgres Skills - Database Design and Performance](/hermes/skills/catalog/neon-postgres-skills-setup) - matches the read-only postgres client here.
- [PlanetScale Database Skills - MySQL & Postgres](/hermes/skills/catalog/planetscale-database-skills-setup) - the same read-only database query pattern.

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the three read-only database skills; they are the cheapest to verify and their write-blocking is asserted in the SKILL.md text.
- Install one skill at a time with --skill rather than --all; 25 skills compete for the same task descriptions and most need their own credentials.
- The cheapest verification is grep on the installed SKILL.md for the safety claim (read-only or standalone OAuth), before you ever run a script.
- Expect a browser-based OAuth login on first use of any Google Workspace skill; tokens land in the system keyring, not in plaintext.
- Keep database credentials in connections.json and never commit it; the tree ships only connections.example.json for that reason.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
