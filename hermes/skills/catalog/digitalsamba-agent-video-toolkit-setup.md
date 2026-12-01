---
title: "Agent Video Toolkit - Video Pipeline Skills Setup"
description: "digitalsamba/agent-video-toolkit: 41.2K combined installs across 18 indexed listings. Script, AI voiceover, music, clips and render on open models."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "video", "remotion", "ffmpeg"]
---

# Agent Video Toolkit - Setup Guide

**Source:** [digitalsamba/agent-video-toolkit](https://www.skills.sh/digitalsamba/agent-video-toolkit) via skills.sh - 41.2K combined installs across 18 indexed listings; first seen 2026-12-01 (Dec 1 sweep)

**GitHub:** [digitalsamba/agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit), 2,902 stars, MIT license, branch main, last pushed 2026-11-30, not archived. Skills live in .claude/skills/<name>/SKILL.md, with the video_toolkit listing under skills/video-toolkit/SKILL.md.

**Category:** Video Production - agent-driven video pipeline

**Quality Tier:** 🟠 Orange tier. 18 of 18 sampled skills parsed; 39 Pass, 9 Warn, 3 Fail, 3 not parsed verdicts. Fail skills: ltx2, remotion-best-practices, runpod (Snyk); video_toolkit returned not parsed on all three scanners.

Agent Video Toolkit is digitalsamba's agent-driven video production suite on skills.sh, formerly named Claude Code Video Toolkit. It packs 18 indexed skills spanning the whole pipeline: ffmpeg encoding, Playwright screen recording, ElevenLabs voiceover, Remotion composition, MoviePy editing, LTX-2 and ACE-Step generation, RunPod GPU orchestration, and Ideogram 4 image work. The README positions it as "tell your agent what video you want, and it makes the whole thing," running in Claude Code, Codex, and OpenCode.

This repo is the renamed and expanded successor of digitalsamba/claude-code-video-toolkit, which remains documented separately in the catalog. Where the older repo is a 13-skill skill pack, agent-video-toolkit adds templates, brands, commands, and tools around the skills, plus a Blender 3D pipeline and an experimental brief-in/MP4-out job system. Two indexed listings (remotion-best-practices and frontend-design) have no matching directory in the current tree, and the underscore video_toolkit listing maps to a hyphenated skills/video-toolkit/SKILL.md.

## Installation

The repo is a workspace you clone and open in an agent, not a one-line skill install:

```bash
git clone https://github.com/digitalsamba/agent-video-toolkit.git
cd agent-video-toolkit
uv sync   # Optional: AI voiceover, image gen, music, moviepy examples
claude    # Open Claude Code in the toolkit
```

Then in Claude Code:

```
/setup    # Configure cloud GPU, storage, voice (~5 min, mostly free)
/video    # Create your first video
```

The README has no skills.sh marketplace command for the toolkit itself; installation is the git clone above. Requirements: Node.js 22+ (24 LTS recommended) and Claude Code; uv recommended for the AI tools; FFmpeg and Blender optional.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ffmpeg | 18,601 | Video and audio processing with FFmpeg |
| playwright-recording | 2,257 | Recording browser interactions as video |
| elevenlabs | 1,985 | AI voiceovers, sound effects, and music via ElevenLabs |
| moviepy | 1,917 | Python video composition and text overlays |
| remotion | 1,892 | Toolkit-specific Remotion patterns and components |
| video_toolkit | 1,683 | Brief-in, MP4-out video jobs (skills/video-toolkit) |
| qwen-edit | 1,601 | AI image editing prompts for Qwen-Image |
| ltx2 | 1,561 | AI video generation with LTX-2.3 |
| remotion-best-practices | 1,522 | Remotion production guidance (no tree counterpart) |
| acestep | 1,510 | AI music generation with ACE-Step |
| runpod | 1,485 | Cloud GPU processing via RunPod serverless |
| ideogram4 | 1,108 | Ideogram 4 text-to-image prompting |
| frontend-design | 1,054 | Anthropic design direction for interfaces (no tree counterpart) |
| video-design | 835 | Visual design rules for video scenes |
| synthetic-ui-demo | 773 | Product demo videos rebuilt from source |

The remaining 3 indexed listings range from 411 to 497 installs: youtube-stats (497), parody-short (462), and blender (411).

## Why This Matters for Hermes Agents

Agent Video Toolkit is a worked example of a full agent video pipeline rather than a bare skill pack. It models how to encode each craft (ffmpeg, Remotion, voice, music, image and video models, 3D) as a small reusable SKILL.md, then chain them through commands and templates so one agent produces a finished MP4 from a sentence. The skills live in .claude/skills/, the same layout a Hermes builder uses, so the suite is directly readable as reference material. The measured-cost framing (a 90-second video for $0.33 on open models running on the user's own GPU account) is a concrete reminder that agent skills can lean on open-source models instead of paid hosted APIs. The project also demonstrates a learning loop worth copying: when an agent works out a method, the method is written into the docs in the same change so the next agent starts from it. For a Hermes builder the main caution is index drift, since two indexed listings have no tree counterpart.

## Usage

| You say | What happens |
|---|---|
| "Make a release-notes video from our changelog" | synthetic-ui-demo rebuilds the product UI in Remotion and drives it with a scripted cursor |
| "Record this browser flow as video" | playwright-recording captures the walkthrough for a Remotion timeline |
| "Generate a voiceover for the script" | elevenlabs or Qwen3-TTS produces the narration |
| "Add a music bed and duck it under the voice" | acestep generates the track and qc.py checks loudness |
| "Convert this GIF to an MP4" | ffmpeg converts and compresses the asset |
| "Animate this photo into a scene" | qwen-edit edits the image and ltx2 animates it |
| "Render the final MP4" | npm run render outputs the finished video |

## Verification

After cloning, confirm the skill directories and commands landed in place:

```bash
ls .claude/skills/
ls .claude/commands/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/digitalsamba/agent-video-toolkit/main/.claude/skills/ffmpeg/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ffmpeg | Pass | Pass | Pass |
| playwright-recording | Pass | Pass | Warn |
| elevenlabs | Pass | Pass | Warn |
| moviepy | Pass | Pass | Pass |
| remotion | Pass | Pass | Warn |
| video_toolkit | not parsed | not parsed | not parsed |
| qwen-edit | Pass | Pass | Warn |
| ltx2 | Pass | Pass | Fail |
| remotion-best-practices | Pass | Pass | Fail |
| acestep | Pass | Pass | Warn |
| runpod | Pass | Pass | Fail |
| ideogram4 | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| video-design | Pass | Pass | Warn |
| synthetic-ui-demo | Pass | Pass | Warn |
| youtube-stats | Pass | Pass | Warn |
| parody-short | Pass | Pass | Warn |
| blender | Pass | Pass | Pass |

Three skills fail Snyk (ltx2, remotion-best-practices, runpod) and eight carry a Snyk Warn; video_toolkit was not parsed by any scanner.

## Limitations

- Snapshot data, verified 2026-12-01: 41,154 combined installs across 18 indexed listings; 2,902 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The install index does not fully match the tree: remotion-best-practices and frontend-design carry install counts but have no matching directory, and video_toolkit maps to the hyphenated skills/video-toolkit/SKILL.md.
- Voice, image, and video generation run on your own cloud GPU account (Modal or RunPod) with some paid services, so real costs apply beyond the open models.
- Requires Node.js 22+ and Claude Code; uv is recommended, and Blender and FFmpeg are optional components.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /setup first; it configures cloud GPU, storage, and voice interactively and is mostly free.
- Start from a template via /video, then edit VOICEOVER-SCRIPT.md to plan content before gathering assets.
- uv sync installs the Python AI tools in seconds; skip it only for the keyless hello-world example.
- Watch index drift: remotion-best-practices and frontend-design have no tree counterpart, so confirm a skill directory exists before depending on it.
- The toolkit learns as you work; write any method you work out into the docs in the same change.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
