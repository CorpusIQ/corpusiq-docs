---
title: "Remotion Superpowers - Full Video Studio Setup"
description: "dojocodinglabs/remotion-superpowers: 4.1K combined installs across 15 listings; a full Remotion video production studio for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dojocodinglabs-remotion-superpowers-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "video", "video generation", "media"]
---

# Remotion Superpowers - Setup Guide

**Source:** [dojocodinglabs/remotion-superpowers](https://www.skills.sh/dojocodinglabs/remotion-superpowers) via skills.sh - 4.1K combined installs across 15 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 224 stars, MIT license, `main` branch, last pushed 2026-12-18, 15 skills at `skills/<name>/SKILL.md` with 64 files.
**Category:** Video generation and Remotion media production
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 32 Pass, 5 Warn, 8 Fail.

Remotion Superpowers is a full video production studio built on top of Remotion's official Agent Skills, from Dojo Coding. It layers media sourcing, audio, captions, transitions and an AI review loop on top of the Remotion markup skills, so an agent can go from one text prompt to a finished MP4.

The 15 skills cover the whole pipeline: a setup wizard, full and short-form video creation, stock footage and AI image/clip generation, voiceover and music, word-level captions, transitions, transcription, footage analysis and an AI review loop. The plugin configures three MCP servers (Replicate, TwelveLabs, Pexels) and ships Claude Code, Codex and Gemini CLI manifests plus a portable `npx skills` install.

## Installation

The install varies by agent; all four paths appear in the README:

```bash
# Claude Code
/plugin marketplace add DojoCodingLabs/remotion-superpowers
/plugin install remotion-superpowers@remotion-superpowers

# Codex
codex plugin marketplace add DojoCodingLabs/remotion-superpowers
codex plugin add remotion-superpowers@remotion-superpowers

# Gemini CLI
gemini extensions install https://github.com/DojoCodingLabs/remotion-superpowers

# Cursor, Copilot and other agents
npx skills add DojoCodingLabs/remotion-superpowers
```

Requires Node.js 22.18+ (the TypeScript audio script runs directly). The plugin builds on the official skills, which `/setup` installs for you: Remotion's (`npx skills add remotion-dev/skills`) and ElevenLabs' (`npx skills add elevenlabs/skills`). Then run `/setup` to check dependencies, scaffold the project, configure API keys and verify the MCP servers.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remotion-production | 491 | Media orchestration: sources voiceover, music, stock footage, AI images and clips, hands them to Remotion's official skills. |
| setup-guide | 422 | Knowledge for setting up the plugin: API keys, dependencies and MCP troubleshooting. |
| add-captions | 258 | Adds TikTok-style, karaoke, YouTube or minimal captions from word-level Whisper or Scribe transcripts. |
| create-short | 256 | Creates 9:16 short-form vertical video with hook-first structure and auto-captions. |
| review-video | 252 | AI review of a render against a JSON rubric with timestamped fixes, then re-reviews. |
| create-video | 249 | Full pipeline from a text prompt to a live Studio preview with voiceover, music and footage. |
| find-footage | 248 | Searches and downloads Pexels stock footage for a Remotion project. |
| add-transitions | 247 | Adds scene transitions: fade, slide, wipe, flip, clock-wipe and light leaks. |
| add-voiceover | 245 | Generates per-scene ElevenLabs TTS narration and wires it into the composition. |
| transcribe | 242 | Transcribes audio or video to text with word-level timestamps plus an SRT export. |
| analyze-footage | 242 | Analyzes existing video with TwelveLabs: scene maps, moments and the best clips. |
| add-music | 240 | Generates a commercially licensed Eleven Music background track with fade in/out. |
| generate-image | 236 | Generates AI images from Replicate models for backgrounds, thumbnails and characters. |
| generate-clip | 235 | Generates AI video clips from text or animates still images, no stock footage needed. |
| setup | 233 | First-run wizard: checks dependencies, scaffolds a project, installs official skills and keys. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Programmatic video is one of the harder things to hand an agent: it has to reason across timing, audio, footage and rendering all at once, and most agents fail at the orchestration, not the markup. Remotion Superpowers splits the work the way a production team does, with a media-orchestration skill (`remotion-production`) that sources assets and hands them to Remotion's own skills for the actual markup.

The pipeline is agent-friendly by design: a `/create-video` command turns a prompt into a live Studio preview the builder can steer, and a `/review-video` loop renders, watches, lists fixes and re-renders. For a builder shipping generated video, that review step is the piece most toolchains lack, and it closes the quality loop without leaving the editor.

The dependency chain is also worth copying: the plugin deliberately sits on top of Remotion's and ElevenLabs' official skills instead of re-implementing them, so updates to the official layer flow through. The cost is Node.js 22.18+ and three API keys, which the setup wizard walks through.

## Usage

| You say | What happens |
|---|---|
| "Create a 30-second promo for a coffee shop" | Runs the create-video pipeline: script, voiceover, music, footage, captions, transitions, then a live preview. |
| "Make a vertical video for TikTok from this idea" | Runs create-short with a 9:16 hook-first structure and auto-captions. |
| "Add a voiceover to this composition" | Runs add-voiceover to generate per-scene ElevenLabs narration wired into the composition. |
| "Find some drone footage of a city" | Runs find-footage to search, preview and download Pexels clips. |
| "Review my render and fix what is wrong" | Runs review-video: renders stills, scores the full render against a rubric, applies fixes, re-reviews. |
| "Transcribe this video with timestamps" | Runs transcribe to produce word-level captions plus an SRT export. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/DojoCodingLabs/remotion-superpowers/main/skills/create-video/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/DojoCodingLabs/remotion-superpowers/main/skills/setup/SKILL.md | head -12
```

After installing, run `/setup` and confirm the three MCP servers connect; `scripts/setup-check.sh` and `scripts/check-mcp-server.sh` are the repo's own checks.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remotion-production | Pass | Pass | Fail |
| setup-guide | Pass | Pass | Fail |
| add-captions | Pass | Pass | Fail |
| create-short | Pass | Pass | Warn |
| review-video | Pass | Pass | Pass |
| create-video | Pass | Pass | Fail |
| find-footage | Pass | Pass | Warn |
| add-transitions | Pass | Pass | Pass |
| add-voiceover | Pass | Pass | Warn |
| transcribe | Pass | Pass | Warn |
| analyze-footage | Pass | Pass | Pass |
| add-music | Pass | Pass | Fail |
| generate-image | Pass | Pass | Fail |
| generate-clip | Pass | Pass | Warn |
| setup | Fail | Pass | Fail |

The sample covers 15 of 15 indexed listings. Across the three scanners, the Gen Agent Trust Hub carries 14 Pass and 1 Fail, Socket carries 15 Pass, and Snyk carries 3 Pass, 5 Warn and 7 Fail. The plugin wires three MCP servers and runs TypeScript scripts, so review `.mcp.json` and the scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 4,096 combined installs across 15 indexed listings; 224 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- Requires Node.js 22.18+ for the TypeScript audio script; without it the media-generating skills fail.
- Voice, music and sound effects route through the official ElevenLabs skills and one SDK script, while Replicate, TwelveLabs and Pexels need MCP servers plus API keys.
- The `setup` listing carries a Gen Agent Trust Hub Fail, and six listings carry a Snyk Fail; review the servers and scripts before production use.
- Slash commands and the three agents under `agents/` are Claude Code extras; other agents get the 15 skills and the MCP servers.

## Related

- [Remotion Ads - Instagram Reels and Carousel Ad Setup](/hermes/skills/catalog/maartenlouis-remotion-ads-setup)
- [Remotion Video Toolkit - Programmatic React Video Setup](/hermes/skills/catalog/shreefentsar-remotion-video-toolkit-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [Remotion Framework Skills - Programmatic Video Setup](/hermes/skills/catalog/remotion-framework-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/setup` first; it checks dependencies, scaffolds the project, installs Remotion's official skills and verifies the MCP connections.
- Start the agent from the Remotion project root so generated audio, images and clips land in that directory's `public/`.
- Use `/review-video` after a render to close the loop: cheap local still-frame checks, then a full TwelveLabs score with timestamped fixes.
- Keep `ELEVENLABS_API_KEY` in the shell or the project `.env`; Claude Code stores the other three keys in its keychain.
- The `remotion-production` skill ships 17 rules under `rules/` covering captions, CI rendering, music scoring and image generation; read them before relying on the defaults.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
