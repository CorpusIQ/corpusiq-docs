---
title: "DaVinci Resolve MCP - Video Editing Agent Suite Setup"
description: "samuelgursky/davinci-resolve-mcp: 1.4K combined installs across 14 listings; control DaVinci Resolve Studio editing, grading and delivery through MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/samuelgursky-davinci-resolve-mcp-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "mcp server", "davinci resolve"]
---

# DaVinci Resolve MCP - Setup Guide

**Source:** [samuelgursky/davinci-resolve-mcp](https://www.skills.sh/samuelgursky/davinci-resolve-mcp) via skills.sh - 1.4K combined installs across 14 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 4,901 stars, MIT license, `main` branch, last pushed 2026-12-21, 14 skills at `.agents/skills/<name>/SKILL.md` mirrored in `.claude/skills/` and `plugins/davinci-resolve-mcp/skills/` (1,738 files).
**Category:** Video editing / MCP server
**Quality Tier:** 🟡 Yellow. 14 of 14 sampled skills, 3 scanners each: 37 Pass, 5 Warn, 0 Fail.

A Model Context Protocol server that lets AI assistants control DaVinci Resolve Studio through the official Scripting API, plus guarded workflow helpers for editing, media pool organization, render setup, grading, Fusion, Fairlight, project lifecycle and source-safe media analysis. The domain skills split that surface into 14 task-sized skills that self-trigger on their own descriptions.

The skills cover color, edit, conform, delivery, fusion, audio, media analysis and media pool work, plus workflow skills for rough cuts, tightening a recording, starting a session, and two maintainer skills (house-style and release-check). Every skill routes to live tools in a running Resolve or to offline tools that read and edit `.drp`/`.drt`/`.drx` files with no Resolve open.

## Installation

The quick start installs a managed copy and runs the universal Python installer, which can configure Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Zed, Continue, Cline, Roo Code, OpenCode, Codex CLI and JetBrains IDEs:

```bash
npx davinci-resolve-mcp setup
```

Before connecting, open DaVinci Resolve Studio and set Preferences, General, External scripting using to Local. For a source install:

```bash
git clone https://github.com/samuelgursky/davinci-resolve-mcp.git
cd davinci-resolve-mcp
python install.py
```

For Claude Code and Codex as plugins, use the agent skills marketplace:

```bash
codex plugin marketplace add samuelgursky/davinci-resolve-mcp
codex plugin add davinci-resolve-mcp@davinci-resolve-mcp
```

The README carries no plain `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add samuelgursky/davinci-resolve-mcp
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| resolve-color | 142 | Color grading, shot matching, looks, LUTs, CDLs and DRX grades, live or offline. |
| resolve-mcp | 121 | Orientation map of the domain skills, live vs offline servers, and safety rules. |
| resolve-fusion | 118 | Fusion compositions: titles, motion graphics, VFX, merges, masks and trackers. |
| resolve-edit | 114 | Editing, trimming, pacing, variants and timeline restructuring. |
| resolve-audio | 113 | Fairlight audio: properties, sync, voice isolation, subtitles, track and bus layout. |
| resolve-media-analysis | 108 | Read-only FFprobe/FFmpeg/Whisper analysis of source media; never modifies footage. |
| resolve-delivery | 105 | Render jobs, settings validation, deliverable QC and render manifests. |
| resolve-rough-cut | 100 | Assemble a short-form social rough cut from raw BTS or vlog footage. |
| resolve-media-pool | 95 | Ingest, multicam, bin organization, metadata and relink in the media pool. |
| resolve-session | 92 | Start a Resolve session: connect, confirm the bridge and edition, open the project. |
| resolve-tighten-recording | 87 | Remove dead air from a long single-take recording. |
| resolve-conform | 84 | Conform, relink and finishing prep; conform QC against a reference. |
| house-style | 57 | Editorial and finishing preferences this project's work is judged against. |
| release-check | 49 | Walk through a version bump and release for the MCP server itself. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Video post-production is full of operations where "success" and "what actually happened" can disagree, and this project is built around that: every compound tool return carries an operation block with status, verification (keeping a contradiction distinct from a clean readback) and a changes delta. An agent gets one shape to read instead of a different key per tool.

The live-plus-offline split is the real differentiator. The Python server drives a running Resolve over the sanctioned scripting API, while a second optional server reads and edits Resolve files (`.drp`, `.drt`, `.drx`) with no Resolve running, so conform QC and grade transfer can run in cloud or local automation.

The skills are self-triggering and scoped by domain, so an agent loads resolve-color for grading, resolve-conform for relinking and resolve-delivery for renders, without pulling the whole surface into context. Media analysis is explicitly read-only, which is the right default for footage an agent should never transcode by surprise.

## Usage

| You say | What happens |
|---|---|
| "List all projects and open the one called My Film" | Loads resolve-session, connects, confirms the bridge and opens the project. |
| "Match this shot's grade to the reference still" | Loads resolve-color and routes to the live grading tools. |
| "Assemble a rough cut from this folder of BTS clips" | Loads resolve-rough-cut and builds a vertical social timeline. |
| "Tighten this podcast recording by removing dead air" | Loads resolve-tighten-recording and cuts the silences from the take. |
| "Build a ProRes 422 HQ render plan and validate it" | Loads resolve-delivery and queues the job after checking the settings. |
| "Conform this AAF and QC it frame by frame" | Loads resolve-conform and runs the offline conform QC engine. |

## Verification

Confirm a domain skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/samuelgursky/davinci-resolve-mcp/main/.agents/skills/resolve-color/SKILL.md | head -8
```

After installing, run the server and confirm the bridge connects, then check the control panel URL (which carries a per-launch access token) before driving any edits.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| resolve-color | Pass | Pass | Pass |
| resolve-mcp | Pass | Pass | Pass |
| resolve-fusion | Pass | Pass | Pass |
| resolve-edit | Pass | Pass | Warn |
| resolve-audio | Pass | Pass | Warn |
| resolve-media-analysis | Pass | Pass | Pass |
| resolve-delivery | Pass | Pass | Warn |
| resolve-rough-cut | Pass | Pass | Pass |
| resolve-media-pool | Pass | Pass | Pass |
| resolve-session | Pass | Pass | Pass |
| resolve-tighten-recording | Pass | Pass | Warn |
| resolve-conform | Pass | Pass | Warn |
| house-style | Pass | Pass | Pass |
| release-check | Pass | Pass | Pass |

The sample covers 14 of 14 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket scanners; on Snyk, five carry a Warn (resolve-edit, resolve-audio, resolve-delivery, resolve-tighten-recording, resolve-conform) and the rest pass. No Fail verdicts are recorded for this sample.

## Limitations

- Snapshot data, verified 2026-12-20: 1,385 combined installs across 14 indexed listings; 4,901 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The last-pushed date (2026-12-21) is one day after the snapshot date, likely a timezone artifact in the source metadata.
- External scripting is gated to Resolve Studio; on the free edition the server reaches Resolve through an in-app bridge that is a supported-until-it-is-not path.
- The advanced (offline) server has Node dependencies and a few features need user-installed tools (ffmpeg for audio, sharp and better-sqlite3 for some paths); run the capabilities tool for live status.
- Model weights for transcription and vision carry their own licenses separate from the MIT-licensed code; check them before commercial use.
- The install index and the skill descriptions name 14 listings; the repo also ships maintainer-only skills such as release-check that are excluded from some plugin copies.

## Related

- [Music Production Skills - Songwriting, Lyrics and Release](/hermes/skills/catalog/claude-ai-music-skills-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)
- [BMAD Labs Skills - Architecture and Delivery Toolkit](/hermes/skills/catalog/bmad-labs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx davinci-resolve-mcp setup` once and let the installer detect Resolve paths and write client config for you.
- Use the compound server (37 tools) unless you specifically need the granular one-tool-per-method surface.
- Check the operation block's verification field after every edit; a missing `changes` means no delta was reported, not that nothing changed.
- Treat media analysis as read-only by design; use resolve-delivery for deliverable-side media QC instead.
- Open the control panel with the exact per-launch URL; it refuses requests without the access token.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
