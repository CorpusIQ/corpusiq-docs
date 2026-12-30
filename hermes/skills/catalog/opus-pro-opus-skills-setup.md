---
title: "OpusClip Skills - Video Clipping Suite Setup"
description: "opus-pro/opus-skills: 0.7K combined installs across 3 listings; OpusClip video clipping, social posting and media generation for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/opus-pro-opus-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "video", "opusclip", "social posting"]
---

# OpusClip Skills - Setup Guide

**Source:** [opus-pro/opus-skills](https://www.skills.sh/opus-pro/opus-skills) via skills.sh - 0.7K combined installs across 3 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 44 stars, MIT license, `main` branch, last pushed 2026-12-07, skills under `skills/opusclip/` with a bundled bash CLI and two nested skills, 25 files.
**Category:** AI video clipping, social publishing and media generation (short clips, reference-style editing, voiceover and music)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 1 Warn, 2 Fail.

opus-pro/opus-skills is the official OpusClip skill marketplace for AI coding agents: it clips long-form video into shorts, posts to social, edits footage in the style of a reference, and generates voiceovers, music and short clips. It runs in Claude Code, Codex, OpenClaw and Claude.ai.

The suite ships three skills in one package: opusclip for clipping and publishing through a bundled bash CLI, copy-video-style for reference-driven local editing, and opusclip-media-generation for paid generation through the OpusClip MCP server. Clipping and generation need an OpusClip API key and MCP connection respectively, while local editing uses FFmpeg.

## Installation

```bash
npx skills add opus-pro/opus-skills
```

For a direct per-skill install (Node.js and the agent must be available):

```bash
npx --yes skills add opus-pro/opus-skills --skill opusclip copy-video-style opusclip-media-generation --agent codex --global --yes
```

For Claude Code use `/plugin marketplace add opus-pro/opus-skills` then `/plugin install opusclip@opus-skills`; for OpenClaw use `openclaw plugins install github:opus-pro/opus-skills/skills/opusclip`. Export the clipping key in the shell that launches the agent, then connect the MCP server separately for generation:

```bash
export OPUSCLIP_API_KEY=sk_...
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| opusclip | 372 | Turn long-form videos into short clips and post them to social through the OpusClip API and bundled bash CLI. |
| copy-video-style | 174 | Edit local footage in the style of a reference video or link, borrowing pacing, captions, framing, color, transitions and sound. |
| opusclip-media-generation | 139 | Generate a voiceover, narration, music track or short AI clip through OpusClip MCP, quoting each cost before any paid call. |

No indexed listings fall below the table cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Video post-production is expensive and the failure modes are measurable: a clip cut at the wrong moment, captions out of sync, or a paid generation run without an approved cost. This suite packages clipping, style matching and generation as separate, task-scoped skills a Hermes agent can pick per job.

The clipping skill ships a real bash CLI wrapping the OpusClip REST API plus ffmpeg utilities, so a Hermes agent can run the pipeline locally without a separate video tool. copy-video-style is the local-first option: it scans a reference's frames, cuts and loudness, shows what defines the style, and edits the footage with FFmpeg.

For builders who pay per generation, the cost discipline matters: the media-generation skill quotes every request for free, gets approval before any paid call, and records each job in generation.json, so spend stays predictable. The suite also ships anonymous telemetry that can be turned off with an environment variable.

## Usage

| You say | What happens |
|---|---|
| "Clip this YouTube video into shorts" | The opusclip skill calls the bundled CLI to create clips and schedule social posts. |
| "Edit my footage in the style of this reference" | copy-video-style scans the reference locally and produces a matching edit with FFmpeg. |
| "Make a 30-second instrumental bed for my product video" | opusclip-media-generation quotes the cost, then generates the music track on approval. |
| "Post these clips to YouTube and schedule posts" | The opusclip skill handles publishing and scheduling through the API. |
| "Add a voiceover to my clip" | opusclip-media-generation generates the narration and hands back a playable link. |
| "Borrow the caption treatment and pacing from this ad" | copy-video-style extracts the style and applies it, keeping the message intact. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/opus-pro/opus-skills/main/skills/opusclip/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/opus-pro/opus-skills/main/skills/opusclip/skills/copy-video-style/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| opusclip | Pass | Pass | Fail |
| copy-video-style | Pass | Pass | Fail |
| opusclip-media-generation | Pass | Pass | Warn |

The sample carries 6 Pass, 1 Warn and 2 Fail across the three scanners; both Fail cells land in Snyk for opusclip and copy-video-style, and the Warn lands in Snyk for opusclip-media-generation. The skill also ships telemetry that reports run events to OpusClip, off by default in CI and development and disabled with `OPUSCLIP_NO_TELEMETRY=1`.

## Limitations

- Snapshot data, verified 2026-12-29: 685 combined installs across 3 indexed listings; 44 GitHub stars; MIT; last pushed 2026-12-07. Counts drift over time.
- The package is marked BETA; features and pricing are subject to change, and API pricing may diverge from web pricing.
- Clipping needs an OpusClip API key on an Enterprise, Pro or Max plan; generation needs the MCP connection and a plan with API access.
- copy-video-style needs a local renderer (FFmpeg); styled captions need an FFmpeg build with libass and freetype, and linked references need yt-dlp.

## Related

- [EditAtlas Skills - Video Editing for Agents Setup](/hermes/skills/catalog/editatlas-skills-setup)
- [Universal Video Skills - AI Video Production Setup](/hermes/skills/catalog/svenkatreddy-universal-video-skills-setup)
- [SeaArt Skills - Image and Video Prompt Planning Setup](/hermes/skills/catalog/seaartpublic-skills-setup)
- [Postiz Agent Skill - Social Media Scheduling CLI Setup](/hermes/skills/catalog/gitroomhq-postiz-agent-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one or two skills with `--skill` rather than the whole package when the job only needs clipping or editing.
- Export `OPUSCLIP_API_KEY` in the shell that launches the agent; the clipping CLI reads it from there.
- Approve the cost estimate before any media-generation call; the skill quotes first and records each job.
- Connect the MCP server separately from the plugin install; an API key does not authenticate the MCP connection.
- Turn off telemetry in CI or anywhere you want silence with `OPUSCLIP_NO_TELEMETRY=1`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
