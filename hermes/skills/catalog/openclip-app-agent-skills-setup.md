---
title: "OpenClip Agent Skills - AI Video Editing Setup"
description: "openclip-app/agent-skills: 1.0K combined installs across 10 listings; AI video editing for clipping, captions, transcription, and conversion."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openclip-app-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "video editing", "short form"]
---

# OpenClip Agent Skills - Setup Guide

**Source:** [openclip-app/agent-skills](https://www.skills.sh/openclip-app/agent-skills) via skills.sh - 1.0K combined installs across 10 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-08-07, one skill per folder under `skills/<name>/SKILL.md`, 18 files.
**Category:** AI video editing (clipping long videos into shorts, captions, transcription, conversion, thumbnails, background removal, UGC ads)
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 27 Pass, 2 Warn, 1 Fail.

OpenClip App ships agent skills that teach any SKILL.md-compatible agent to edit video for real, driving a hosted MCP server so the agent operates a real video editor instead of handing back instructions to follow by hand. The ten skills cover clipping long videos into ranked shorts, burning in captions, transcription, format conversion, thumbnails, background removal, and UGC-style ad generation.

Five of the ten skills are free: transcription, video editing, format conversion, thumbnails and background removal need an OpenClip account but no subscription and no credits. The clipping pipeline requires a subscription, and UGC ad generation includes one free generation per day. Behind the skills is the OpenClip MCP server with 31 tools, one public URL, OAuth 2.1 sign-in, and no API key to copy.

## Installation

Install every skill with the skills CLI:

```bash
npx skills add OpenClip-App/agent-skills
```

To install the skills together with the hosted OpenClip MCP server and its OAuth sign-in as one managed install, use the Claude Code plugin from a shell:

```bash
claude plugin marketplace add OpenClip-App/agent-skills
claude plugin install openclip@openclip
```

Or inside Claude Code: `/plugin marketplace add OpenClip-App/agent-skills`, then `/plugin install openclip@openclip`. The skills.sh installer covers Codex, Cursor, OpenClaw and other Agent Skills-compatible agents. To connect the MCP server directly: `claude mcp add --transport http openclip https://openclip.app/mcp`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openclip-clipping | 116 | Long video to short vertical clips ranked by a virality score, with hooks and social copy. |
| openclip-video-editing | 108 | Trim, crop, reframe to 9:16 or 1:1, resize, rotate, compress to a target size, and mute. |
| openclip-repurpose | 103 | End to end: one long video to a batch of posting-ready shorts for TikTok, Reels, and Shorts. |
| openclip-captions | 101 | Burn styled, animated captions into a clip using presets (beast, pop, kendrick and more) or custom styling. |
| openclip | 100 | The umbrella skill: setup, all 31 tools, and routing to the focused skills. |
| openclip-transcription | 100 | Transcripts as JSON, SRT, and VTT with speaker diarization and time codes. |
| openclip-thumbnails | 98 | Pull still frames out of video as thumbnails, then compress, resize, crop, or reformat to jpg, png, or webp. |
| openclip-convert | 96 | Convert and compress media: video to mp4, webm, mov, mkv, or gif, and audio to mp3, aac, wav, or flac. |
| openclip-ugc-ads | 93 | Short vertical UGC-style ad clips from a structured brief, one free generation per day. |
| openclip-remove-background | 93 | Cut out the subject and get back a transparent PNG. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Video editing is easy to ask for and hard to do well, and most agents stop at writing instructions instead of producing a file. OpenClip's skills wire the agent to a hosted MCP server, so a Hermes agent actually runs the editor: it clips, captions, transcribes, converts, and renders rather than describing how you might.

The free-before-paid split matters for builders who pay per generation. Transcription, video editing, conversion, thumbnails and background removal work on any account with no subscription and no credits, so an agent can do most daily video work at zero marginal cost and only reach for the subscription-backed clipping pipeline when a job needs it.

Because the server uses OAuth sign-in and a single public URL, there is no API key to store or rotate, which removes a common source of credential mistakes in agent workflows.

## Usage

| You say | What happens |
|---|---|
| "Clip this hour-long talk into shorts" | Loads openclip-clipping and returns short vertical clips ranked by virality score with hooks and copy. |
| "Add captions to this short" | Loads openclip-captions and burns styled, animated captions with presets or custom styling. |
| "Transcribe this video" | Loads openclip-transcription and returns JSON, SRT, and VTT with speaker diarization and time codes. |
| "Convert this to mp4" | Loads openclip-convert and converts or compresses to the requested video or audio format. |
| "Make a thumbnail from this video" | Loads openclip-thumbnails and pulls, compresses, and reformats a still frame. |
| "Remove the background from this shot" | Loads openclip-remove-background and returns a transparent PNG. |
| "Make a UGC ad from this brief" | Loads openclip-ugc-ads and generates a vertical UGC-style ad from the brief. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/OpenClip-App/agent-skills/main/skills/openclip/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/OpenClip-App/agent-skills/main/skills/openclip-captions/SKILL.md | head -8
```

After installing, confirm the OpenClip MCP server is connected (`/mcp` in Claude Code) and read a skill's SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openclip-clipping | Pass | Pass | Warn |
| openclip-video-editing | Pass | Pass | Pass |
| openclip-repurpose | Pass | Pass | Fail |
| openclip-captions | Pass | Pass | Pass |
| openclip | Pass | Pass | Warn |
| openclip-transcription | Pass | Pass | Pass |
| openclip-thumbnails | Pass | Pass | Pass |
| openclip-convert | Pass | Pass | Pass |
| openclip-ugc-ads | Pass | Pass | Pass |
| openclip-remove-background | Pass | Pass | Pass |

The sample covers all 10 indexed listings, with 27 Pass, 2 Warn and 1 Fail across the three scanners. The single Fail cell is openclip-repurpose (Snyk); the two Warn cells are openclip-clipping and openclip (both Snyk).

## Limitations

- Snapshot data, verified 2026-12-27: 1,008 combined installs across 10 indexed listings; 6 GitHub stars; MIT; last pushed 2026-08-07. Counts drift over time.
- Processing requires an OpenClip account; the clipping pipeline requires a subscription, while the free media utilities work on any account.
- The skills drive a hosted MCP server, so video processing happens on OpenClip's servers rather than locally.
- Six GitHub stars at snapshot time: the project is young and lightly adopted.

## Related

- [Vidmoat Skills - Video Editing Craft Suite Setup](/hermes/skills/catalog/vidmoat-skills-setup)
- [Agent Video Editing Skills - AI Video Workflows Setup](/hermes/skills/catalog/iamaanahmad-agents-video-editing-skills-setup)
- [CapCut CLI - Agent-Driven Video Editing Setup](/hermes/skills/catalog/capcut-cli-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the result, not the skill name: the agent picks the right skill from its description.
- Use the Claude Code plugin when you want the skills and the MCP server wired up in one step.
- Use the skills.sh installer for Codex, Cursor, OpenClaw and other Agent Skills-compatible agents.
- Approve a still frame or preview before a batch render to keep spend predictable.
- Five skills are free with just an account; reserve the clipping pipeline for jobs that need it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
