---
title: "MakeMyClip Editor - Agent Video Editing Setup"
description: "makemyclip/editor: 0.9K combined installs across 1 listing; local AI video editor for Claude Code and MCP clients over FFmpeg."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/makemyclip-editor-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "mcp", "ffmpeg"]
---

# MakeMyClip Editor - Setup Guide

**Source:** [makemyclip/editor](https://www.skills.sh/makemyclip/editor) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 116 stars, MIT license, `main` branch, last pushed 2026-12-17, one skill at `skills/editor/SKILL.md` with `references/` covering captions, delivery, effects, file edits, presets, and timeline (403 files).
**Category:** Video editing / MCP tools
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

MakeMyClip Editor is "FFmpeg you can talk to": an open-source, MIT-licensed video editor that AI agents drive. It removes silence and repeated takes, edits by transcript with local whisper.cpp, adds captions, and exports to Final Cut Pro, DaVinci Resolve, and Premiere Pro. It ships as a Claude Code skill, the `clip` CLI, an MCP server, and a browser timeline editor.

Everything runs locally with no API key, no cloud upload, and no generative AI. Under the hood sit 19 single-file FFmpeg tools plus a timeline layer with undo/redo, snapshots, and an append-only session log. Each edit is one undoable step on a non-destructive timeline that a human can open in the browser and take over.

## Installation

Install the skill for Claude Code (chat-driven, no global install):

```bash
npx skills add MakeMyClip/editor
```

The repo also ships a Claude Code plugin marketplace route, a Codex plugin, an npm CLI, a browser UI, and an MCP server:

```bash
/plugin marketplace add MakeMyClip/editor
/plugin install makemyclip-editor@makemyclip
npm i -g @makemyclip/editor
clip ui   # opens http://127.0.0.1:5573
npx -y @makemyclip/editor mcp   # MCP server over stdio
```

The `clip` CLI and Claude Code skill bundle FFmpeg via `ffmpeg-static`, so no separate FFmpeg install is needed. Optional local transcription (for editing by transcript, retake removal, and captions) needs whisper.cpp plus a model file in `MAKEMYCLIP_WHISPER_MODEL`. Node 24 or later is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| editor | 948 | Local, open-source video editor that agents drive with FFmpeg and whisper.cpp: cut silence and retakes, edit by transcript, add captions, reframe to 9:16 or square, normalize loudness, trim, split, join, add text and title cards, render mp4, and export to Final Cut Pro, DaVinci Resolve, or Premiere Pro. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The problem this solves is real: raw FFmpeg is deterministic but hostile to agents, with cryptic filter graphs and no session model, while desktop NLEs cannot be driven or scripted. MakeMyClip wraps FFmpeg in 19 named tools with typed Zod inputs, a non-destructive timeline, and an inspectable op log, which is exactly the surface an agent needs to edit video reliably.

The deterministic design matters for reproducibility. Every edit appends to `session.json`, every step can be undone, and the composition document is the source of truth shared by the skill, the CLI, the MCP server, and the browser UI. An agent and a human can hand the same edit back and forth without losing state.

For Hermes builders, this is also a clean reference for wrapping a legacy CLI behind an MCP server: typed tool schemas, a `doctor` setup check, a workspace confined by `MAKEMYCLIP_WORKSPACE`, and zero network calls. The editor itself never calls a language model; your agent does.

## Usage

| You say | What happens |
|---|---|
| "Cut the repeated takes and pauses out of talk.mp4, caption it, and export a Final Cut Pro project" | Transcribes locally, cuts retakes and silences, captions the speech, and writes an FCPXML project. |
| "Make this podcast into three vertical shorts" | Transcribes, cuts pauses, then turns three chosen word ranges into 9:16 shorts with captions and -14 LUFS. |
| "Clean up this screen recording into a product demo" | Ingests clips, trims each, adds title cards, concatenates, and renders to 1080p mp4. |
| "Is my setup OK?" | Runs `npx -y @makemyclip/editor doctor` and prints the fix for anything missing. |
| "Reframe this landscape video for TikTok" | Runs `clip timeline reframe 9:16 --x 0.4` to crop and fill the vertical frame. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/MakeMyClip/editor/main/skills/editor/SKILL.md | head -12
```

After installing, run `npx -y @makemyclip/editor doctor` (add `--json` for a machine-readable report) to confirm Node, FFmpeg, the workspace, and any caption fonts are in place.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| editor | Pass | Pass | Warn |

The single sampled listing carries Pass on the Gen Agent Trust Hub and Socket, and Warn on Snyk. The editor makes zero network calls and runs FFmpeg as a subprocess with args passed as an array (no shell), and media stays confined to `MAKEMYCLIP_WORKSPACE`.

## Limitations

- Snapshot data, verified 2026-12-18: 948 combined installs across 1 indexed listing; 116 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- The API surface is still pre-1.0, so tool schemas may change in minor ways before the 1.0 release; pin a version in CI.
- Local transcription needs a user-installed whisper.cpp and model file; the editor never downloads a model itself.
- The Claude Desktop extension ships no FFmpeg, so install FFmpeg first on that route, and the bundled FFmpeg build is GPLv3 on Intel Macs, Windows, and Linux.
- It is not tuned for hundreds of clips or runtimes above 30 minutes; drive the CLI directly for those projects.

## Related

- [CapCut CLI - Agent-Driven Video Editing Setup](/hermes/skills/catalog/capcut-cli-setup)
- [Video Use - Edit Videos With Coding Agents](/hermes/skills/catalog/video-use-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [RunComfy Agent Skills](/hermes/skills/catalog/runcomfy-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set `MAKEMYCLIP_WORKSPACE` to a folder you can version-control; the composition, op log, and snapshots all live there.
- Use `clip timeline check --sheet cuts.jpg` to flag cuts that may clip a word before you export.
- Keep `@latest` in the MCP server config when developing against the repo, or pin a version in CI.
- For a pro-editor finish, export FCPXML or Premiere XML and hand off instead of fighting the editor's reframe limits.
- Snapshot before risky operations; every edit is undoable, but a named snapshot is the fastest restore point.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
