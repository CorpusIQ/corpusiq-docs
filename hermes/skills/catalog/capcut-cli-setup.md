---
title: "CapCut CLI - Agent-Driven Video Editing Setup"
description: "renezander030/capcut-cli: 1.6K combined installs across 1 indexed listing, an unofficial CapCut and JianYing video editor for any LLM agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/capcut-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "capcut", "captions"]
---

# CapCut CLI - Setup Guide

**Source:** [renezander030/capcut-cli](https://www.skills.sh/renezander030/capcut-cli) via skills.sh - 1.6K combined installs across 1 indexed listing; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [renezander030/capcut-cli](https://github.com/renezander030/capcut-cli), 1,287 stars, MIT license, branch master, last pushed 2026-11-29, not archived. The single skill ships as skills/capcut-edit/SKILL.md.

**Category:** Video editing - an unofficial CLI that reads and writes CapCut and JianYing draft files directly, with no API or server

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 1 Pass, 2 Warn, 0 Fail cells across the three scanners.

capcut-cli by Rene Zander is an independent, unofficial CLI for editing CapCut and JianYing projects. It reads and writes the local draft store (draft_content.json and draft_info.json) directly, so edits are JSON in and JSON out with no upload, API, MCP server, or HTTP daemon. The one opt-in exception is caption --cloud, which uploads the audio it transcribes to ByteDance.

Every command opens the result in CapCut with every track still editable, and the publish click stays human. The single capcut-edit skill teaches an agent every command, the inspect-first habit, where the draft store lives, and deterministic scripts for fades, Ken Burns, and long-form to shorts cuts.

## Installation

Install the CLI globally (needs Node 18 or later; built-ins only, no native modules):

```bash
npm install -g capcut-cli
```

Optional tools unlock specific commands: Whisper for caption, FFmpeg for render, ffprobe for media metadata, and ANTHROPIC_API_KEY for translate. Then run a doctor check and build a first short:

```bash
capcut doctor
capcut quickstart my-first --video clip.mp4 --srt captions.srt
```

Give your agent the skill with the skills.sh installer:

```bash
npx skills add renezander030/capcut-cli
```

Claude Code can also load it as a plugin:

```
/plugin marketplace add renezander030/capcut-cli
/plugin install capcut-cli@capcut-cli
```

If you cannot install Node, use a portable archive from the releases page (tar.gz on Linux or macOS, zip on Windows), verify its .sha256 file, and extract it. Run any command without installing with npx capcut-cli <command>.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| capcut-edit | 1,636 | Edit CapCut and JianYing projects: subtitles, timing, speed, volume, templates, animations, and long-form to shorts cuts |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

capcut-cli gives an agent a deterministic boundary around video editing: JSON in and JSON out against the local draft store, with no MCP server or HTTP daemon to manage. Because it validates against a version-aware schema and writes atomically with a .bak, an agent can make bold edits and still roll back. The single skill folds in the operational habits that matter: inspect first, never dump a whole draft, and reuse deterministic scripts for fades, Ken Burns, and long-to-short cuts. Progressive disclosure keeps token costs down and prevents an agent from rewriting a project it has not read. The CLI doubles as a typed, zero-dependency library and a JSONL queue runner (capcut serve) for n8n, Make, and Coze, so the same commands work interactively or in a pipeline. An optional Wasm build exposes three read-only MCP tools with no filesystem or network access for a look-dont-touch review mode.

## Usage

| You say | What happens |
|---|---|
| "Cut this long video into shorts" | cut, detect-scenes, and detect-silence find break points and produce short clips |
| "Add captions to this draft" | caption transcribes audio with Whisper, or import-srt brings in an SRT or WebVTT file |
| "Translate the subtitles to Chinese" | translate clones the draft into another language (needs ANTHROPIC_API_KEY) |
| "Add a fade and a Ken Burns effect" | the fade-in, fade-out, and ken-burns scripts apply the effects deterministically |
| "What is inside this project" | capcut info -H lists tracks and segments as a human-readable table |
| "Make a low-res preview" | render produces an ffmpeg proxy, not CapCut's final render |

## Verification

Confirm the CLI works:

```bash
capcut --version
capcut describe --compact
```

Review the skill before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/renezander030/capcut-cli/master/skills/capcut-edit/SKILL.md
```

capcut describe --compact lists command names, summaries, usage, and write status; capcut doctor checks the environment.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| capcut-edit | Warn | Warn | Pass |

The single skill carries Warn verdicts from the Gen Agent Trust Hub and Socket; Snyk passes.

## Limitations

- Snapshot data, verified 2026-12-03: 1,636 combined installs across 1 indexed listing; 1,287 GitHub stars; MIT license; last pushed 2026-11-29. Counts drift over time.
- It is unofficial and not affiliated with ByteDance; CapCut and JianYing are ByteDance trademarks used only for interoperability.
- The single skill carries Warn verdicts from the Gen Agent Trust Hub and Socket, so re-check the security pages before production use.
- The only network call is the opt-in caption --cloud, which uploads the audio it transcribes to ByteDance.
- render is a low-resolution ffmpeg proxy, not CapCut's final render; final rendering and publishing stay in the CapCut desktop app.
- Versions before 0.18.0 contain known local command and filter injection paths; run npm install -g capcut-cli@latest and treat fixture bundles from 0.17.2 and earlier as unsanitised.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [YouTube Clipper - AI Chaptering and Bilingual Cuts](/hermes/skills/catalog/youtube-clipper-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run capcut describe --compact first to see every command name, summary, and write status before scripting.
- Pipe JSON output to jq, or add -H for human-readable tables.
- Inspect before editing and never dump a whole draft; the skill teaches progressive disclosure.
- Use the portable archive if you cannot install Node, and keep the whole extracted directory together.
- Stay on the latest release with npm install -g capcut-cli@latest to avoid the pre-0.18.0 injection paths.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
