---
title: "Pi Skills - Search, Media and Google Tools"
description: "badlogic/pi-skills: 4.5K combined installs. Web search, YouTube transcripts, transcription, browser tools and Google CLIs for the pi coding agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pi-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "web search", "youtube transcript", "google cli"]
---

# Pi Skills - Setup Guide

**Source:** [badlogic/pi-skills](https://www.skills.sh/badlogic/pi-skills) via skills.sh - 4.5K combined installs across 8 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** [badlogic/pi-skills](https://github.com/badlogic/pi-skills), 2,682 stars, MIT license, branch main, last pushed 2026-06-06, not archived. Each skill is a directory at the repo root holding a SKILL.md plus its helper scripts.

**Category:** Agent Tooling - web search (Brave), YouTube transcripts, transcription, browser tools, Google Calendar/Drive/Gmail CLIs, VS Code

**Quality Tier:** 🟡 seven of eight sampled listings warn on Snyk, and browser-tools also warns on Gen Agent Trust Hub and Socket.

pi-skills is a collection of eight skills published by badlogic (Mario Zechner) for the pi coding agent, and compatible with Claude Code, Codex CLI, Amp and Droid. The suite spans web search via the Brave Search API, YouTube transcript fetching, speech-to-text transcription on Apple Silicon macOS, Chrome DevTools Protocol browser automation, Google Calendar, Drive and Gmail command-line tools, and VS Code diff viewing.

The Google CLIs (gccli, gdcli, gmcli) install as global npm packages from the @mariozechner scope, while brave-search, browser-tools and youtube-transcript are Node.js skills that need an npm install inside their own directory. transcribe needs curl and a Groq API key. Every skill follows the pi/Claude Code format: a SKILL.md frontmatter with a name and description, then instructions, with a {baseDir} placeholder the agent resolves at runtime.

## Installation

For the pi coding agent, clone the repo to the agent's skills directory:

```bash
# User-level (available in all projects)
git clone https://github.com/badlogic/pi-skills ~/.pi/agent/skills/pi-skills

# Or project-level
git clone https://github.com/badlogic/pi-skills .pi/skills/pi-skills
```

Claude Code only looks one level deep for SKILL.md files, so each skill folder must sit directly under the skills directory. Clone the repo, then symlink individual skills:

```bash
git clone https://github.com/badlogic/pi-skills ~/pi-skills
mkdir -p ~/.claude/skills
ln -s ~/pi-skills/brave-search ~/.claude/skills/brave-search
ln -s ~/pi-skills/browser-tools ~/.claude/skills/browser-tools
ln -s ~/pi-skills/gccli ~/.claude/skills/gccli
ln -s ~/pi-skills/gdcli ~/.claude/skills/gdcli
ln -s ~/pi-skills/gmcli ~/.claude/skills/gmcli
ln -s ~/pi-skills/transcribe ~/.claude/skills/transcribe
ln -s ~/pi-skills/vscode ~/.claude/skills/vscode
ln -s ~/pi-skills/youtube-transcript ~/.claude/skills/youtube-transcript
```

For Codex CLI:

```bash
git clone https://github.com/badlogic/pi-skills ~/.codex/skills/pi-skills
```

Requirements from the README: brave-search, browser-tools and youtube-transcript need Node.js with `npm install` run in the skill directory; gccli, gdcli and gmcli install globally with `npm install -g @mariozechner/<name>`; transcribe needs curl and a Groq API key; vscode needs the `code` CLI in PATH.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| brave-search | 1,392 | Web search and content extraction via the Brave Search API |
| youtube-transcript | 1,020 | Fetching YouTube video transcripts for summarization and analysis |
| transcribe | 937 | Speech-to-text transcription on Apple Silicon macOS |
| browser-tools | 483 | Interactive browser automation via Chrome DevTools Protocol |
| gccli | 178 | Google Calendar events, calendars and availability |
| gdcli | 171 | Google Drive file listing, search, upload, download and sharing |
| gmcli | 161 | Gmail search, reading, sending, drafts and labels |
| vscode | 158 | Viewing diffs and comparing files in VS Code |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

pi-skills is a clean example of packaging everyday agent capabilities as small, single-purpose skills: one for Brave search, one for YouTube transcripts, one for transcription, one for CDP browser automation, three Google Workspace CLIs and one VS Code diff helper. Each skill is a directory with a SKILL.md and minimal helper scripts, so the boundary between skills is obvious and each can be installed or omitted independently. The Google CLIs are the highest-leverage pieces for a builder: they wrap the full Calendar, Drive and Gmail surfaces behind a small command set an agent can call without a browser or a dedicated API client. browser-tools shows the CDP-driven pattern for automation when a visible browser is required, distinct from the lightweight, browser-free brave-search skill. For a Hermes agent builder the repo is also a reference for how to document per-skill runtime requirements and how to ship one skill body across several agent runtimes. The transcribe skill is the one to verify first, since its SKILL.md describes local Apple Silicon transcription while the README requirements name curl and a Groq API key.

## Usage

| You say | What happens |
|---|---|
| Search the web for current documentation | brave-search calls the Brave Search API and extracts content, no browser needed |
| Summarize this YouTube video | youtube-transcript fetches the transcript for summarization and analysis |
| Transcribe this audio file | transcribe runs speech-to-text on Apple Silicon macOS, via ffmpeg for non-wav formats |
| Open a browser and test my frontend | browser-tools drives Chrome over the DevTools Protocol for interactive testing |
| Check my calendar for next week | gccli lists calendars and events and checks availability |
| Find and share a file on my Drive | gdcli lists, searches, uploads, downloads and shares Drive files and folders |
| Show me the diff of my change | vscode opens VS Code to show diffs and compare files |

## Verification

Confirm the skill directories landed in place:

```bash
ls ~/.pi/agent/skills/pi-skills
ls ~/.claude/skills/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/badlogic/pi-skills/main/brave-search/SKILL.md
```

The repo is small and human-readable: each skill is a directory at the root with a SKILL.md, plus JavaScript helpers (brave-search, browser-tools, youtube-transcript) or a shell script (transcribe).

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| brave-search | Pass | Pass | Warn |
| youtube-transcript | Pass | Pass | Warn |
| transcribe | Pass | Warn | Warn |
| browser-tools | Warn | Warn | Warn |
| gccli | Pass | Pass | Warn |
| gdcli | Pass | Pass | Warn |
| gmcli | Pass | Pass | Warn |
| vscode | Pass | Pass | Pass |

Across the eight sampled skills the three scanners returned 14 Pass, 10 Warn and 0 Fail.

## Limitations

- Snapshot data, verified 2026-11-30: 4,500 combined installs across 8 indexed listings; 2,682 GitHub stars; MIT license; last pushed 2026-06-06. Counts drift over time.
- The skills target the pi coding agent first. Claude Code only looks one level deep for SKILL.md files, so it needs each skill symlinked individually rather than the repo cloned as a single entry.
- brave-search, browser-tools and youtube-transcript need Node.js and an npm install in their skill directory; gccli, gdcli and gmcli install globally instead.
- transcribe targets Apple Silicon macOS and needs curl plus a Groq API key. Its SKILL.md describes local transcription while the README names the Groq Whisper API, so confirm which backend you are using.
- Install counts are skills.sh metrics and may not reflect actual repository usage.
- Security verdicts are a point-in-time sample of eight skills; re-check the skills.sh security pages before production use.

## Related

- [Tavily Search - Official LLM-Optimized Web Search CLI Setup](/hermes/skills/catalog/tavily-search-setup)
- [YouTube Skills - Transcript API Suite for Agents](/hermes/skills/catalog/youtube-skills-setup)
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- For Claude Code, symlink each skill individually: the agent only looks one level deep for SKILL.md files, so the cloned repo root alone will not register any skill.
- Install the Google CLIs globally with `npm install -g @mariozechner/gccli`, `@mariozechner/gdcli` and `@mariozechner/gmcli` rather than copying their folders.
- Run `npm install` inside brave-search, browser-tools and youtube-transcript before first use.
- Set a Groq API key before using transcribe, and note it targets Apple Silicon macOS.
- Start with brave-search and youtube-transcript for read-only, no-browser research; reach for browser-tools only when a visible browser is required.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
