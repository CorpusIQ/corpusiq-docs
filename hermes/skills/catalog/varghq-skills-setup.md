---
title: "Varg AI Video Skills - 85 Video Skills Suite Setup"
description: "varghq/skills: 19.4K combined installs across 87 listings; AI video skills for UGC ads, product videos, captions, motion graphics and FFmpeg edits."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/varghq-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "ugc ads", "motion graphics", "ffmpeg"]
---

# Varg AI Video Skills - Setup Guide

**Source:** [varghq/skills](https://www.skills.sh/varghq/skills) via skills.sh - 19.4K combined installs across 87 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 132 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill per top-level folder (`<skill>/SKILL.md` with a README, references and preset assets), 1,207 files.
**Category:** AI video generation and editing (UGC ads, product videos, music videos, consistent characters, captions, motion graphics, FFmpeg edits)
**Quality Tier:** 🟠 Orange. 20 of 87 sampled skills, 3 scanners each: 44 Pass, 12 Warn, 4 Fail.

vargHQ/skills is a large open-source catalog of AI video skills for Claude Code, Codex, Grok, Cursor and Gemini CLI. The indexed listings cover UGC ads, product videos, music videos, consistent characters, talking avatars, captions, motion graphics and FFmpeg edits. Generation runs on Seedance 2.5, Kling 4, Veo 3.1, GPT Image 2.6 and ElevenLabs v4 on one varg key, or free and local with HyperFrames, Remotion and FFmpeg.

The README counts 85 open-source skills; skills.sh indexes 87 listings. Many skills need no key at all, while the generation and character skills sign in to the varg MCP with OAuth or a `VARG_API_KEY` from varg.ai.

## Installation

Install every skill with the skills CLI, or one skill by name:

```bash
npx skills add vargHQ/skills
npx skills add vargHQ/skills --skill ai-ugc-ad-video
```

As a Claude Code plugin, run `claude plugin marketplace add vargHQ/skills` then `claude plugin install varg@varg`, which adds all 85 skills plus the varg MCP. Other installers: Codex (`codex plugin marketplace add vargHQ/skills`), Grok (`grok plugin install vargHQ/skills --trust`), GitHub Copilot (`gh skill install vargHQ/skills ai-ugc-ad-video --agent github-copilot --scope user`), Gemini CLI and ClawHub. Install only the skills a job needs; all 85 at once make a long skill list and some agents shorten long lists. Cloud mode needs only curl; local rendering needs Bun and ffmpeg.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| caption-styles | 481 | Seventeen animated caption looks for talking heads, podcasts, ads and short-form video with exact per-format presets. |
| short-form-ffmpeg-cookbook | 419 | Copyable FFmpeg commands that crop to vertical 9:16, burn SRT or ASS captions, trim, join and duck music under voice. |
| edit-footage-with-code | 356 | Turn raw takes into a clean cut with captions, B-roll and motion graphics, then check the result before handoff. |
| media-judge | 338 | Judge a finished AI video, image or track by measuring every frame and writing timestamped facts, then rank takes. |
| video-script | 332 | Write the script for any video before generation, sized to the clock and the video model, with hooks and a pace check. |
| varg-ai | 327 | Generate AI videos, images, voiceovers and music with one varg key across Seedance, Kling, Veo, GPT Image and ElevenLabs. |
| paper-shaders | 319 | Turn Paper Shaders WebGL shaders into frame-exact backgrounds, textures and logo stings for HyperFrames or Remotion. |
| varg-video-edit-library | 315 | A library of named edits (cuts, transitions, titles, mockups, charts) with FFmpeg, HyperFrames, Remotion and CapCut recipes. |
| kinetic-type-art | 306 | Seventeen art-directed kinetic typography templates with exact presets for intros, manifestos and wordmark animations. |
| transition-craft | 303 | Six transitions with exact presets and the editing rules behind them, from photo collage bursts to shake cuts. |
| video-asset-sources | 295 | Find B-roll, stock footage, music, SFX, fonts and LUTs an agent can really fetch and legally use, from 97 tested databases. |
| video-sound | 292 | Make the sound of any video feel real: AI voices, dialogue written for the ear, SFX on the right frame and a measured mix. |
| title-design | 290 | Nine broadcast-grade title templates: lower thirds, speaker plates, show opens and glitch, CRT and chrome reveals. |
| footage-effects | 268 | Eight effects for footage you already have as tested FFmpeg filter chains plus HyperFrames and Remotion equivalents. |
| blender-code-film | 265 | Make a short 3D film in Blender written entirely in Python by an agent, from procedural world to final render. |
| stickman-video | 263 | Make a viral stickman video in code with a jointed SVG figure, word-timed captions and procedural sound. |

The remaining 71 indexed listings range from 16 to 255 installs.

## Why This Matters for Hermes Agents

Video is easy to ask for and hard to make well, and the failure modes are measurable: flat fades, generic captions, renders nobody checked. This catalog packages the craft as small, task-scoped skills an agent picks per job, so a Hermes agent gets exact presets (caption timing, safe boxes, title scales, transition lengths) instead of inventing them per project.

The cheap-before-expensive rule matters for builders who pay per generation: skills that generate show stills or a storyboard for approval first and call an estimate before a batch or a long render, which keeps spend predictable. The QA skill (media-judge) closes the loop by measuring a finished render and writing timestamped facts before anyone posts it.

For agents running locally, the no-key list is large: captions, edits, titles, transitions, footage effects and the Blender film skill render with HyperFrames, Remotion or FFmpeg and spend no varg credits. That makes the suite useful even without a varg account.

## Usage

| You say | What happens |
|---|---|
| "Make a UGC ad for my serum" | Loads ai-ugc-ad-video and takes the product through a script, references, stills first and a finished MP4. |
| "Add Hormozi-style captions to my talking head" | Loads caption-styles and applies animated word-by-word captions with per-format presets. |
| "Edit my raw takes into a clean cut" | Loads edit-footage-with-code, removes dead air and stumbles, and hands back a reviewed cut. |
| "Make a music video for this song" | Loads varg-music-video and builds a beat-synced clip on the varg API. |
| "Review my render before I post" | Loads media-judge and writes timestamped defects so the agent can fix them. |
| "Crop this to vertical and burn subtitles" | Loads short-form-ffmpeg-cookbook and returns tested FFmpeg commands. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vargHQ/skills/main/caption-styles/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/vargHQ/skills/main/varg-ai/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| caption-styles | Pass | Pass | Pass |
| short-form-ffmpeg-cookbook | Pass | Pass | Pass |
| edit-footage-with-code | Fail | Pass | Warn |
| media-judge | Pass | Pass | Warn |
| video-script | Pass | Pass | Warn |
| varg-ai | Pass | Pass | Fail |
| paper-shaders | Pass | Pass | Pass |
| varg-video-edit-library | Pass | Pass | Fail |
| kinetic-type-art | Pass | Pass | Warn |
| transition-craft | Pass | Pass | Fail |
| video-asset-sources | Pass | Pass | Warn |
| video-sound | Pass | Pass | Pass |
| title-design | Pass | Pass | Warn |
| footage-effects | Pass | Pass | Pass |
| blender-code-film | Pass | Warn | Pass |
| stickman-video | Pass | Warn | Warn |
| social-overlays | Pass | Pass | Pass |
| product-video-hooks | Pass | Pass | Warn |
| motion-formats | Pass | Pass | Warn |
| varg-video-editing | Pass | Pass | Warn |

The sample covers 20 of 87 indexed listings, with 44 Pass, 12 Warn and 4 Fail across the three scanners. The four Fail cells land in edit-footage-with-code (Gen Agent Trust Hub) and varg-ai, varg-video-edit-library and transition-craft (Snyk). The other 67 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-24: 19,391 combined installs across 87 indexed listings; 132 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- Only 20 of the 87 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Generation skills need a varg account or `VARG_API_KEY`; local rendering needs Bun and ffmpeg, and HyperFrames recipes need Node 22.
- The README counts 85 skills while skills.sh indexes 87 listings, so the exact catalog size differs by source.
- Install commands use the vargHQ casing; the skills.sh source and URL use lowercase varghq.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Motion Video Director - Motion Graphics Skill Setup](/hermes/skills/catalog/mattypark-motion-graphics-skill-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Creative Strategy Skills - Paid Social Ads Suite Setup](/hermes/skills/catalog/creative-strategy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Ask for the result, not the skill name: the agent picks the right skill from its description.
- Approve stills before video and read the cost estimate before a batch or a long render.
- Pair media-judge with any generation skill so every render is measured before it ships.
- Keep the varg MCP connected only when a job needs generation; the no-key skills render locally.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
