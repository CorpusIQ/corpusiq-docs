---
title: "Aimvgg Claude Video Editing Skills - Video Editing Setup"
description: "aimvgg/claude-video-editing-skills: 0.4K combined installs across 6 listings; clip finding, shot restyling, face swaps and render QC for AI video."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aimvgg-claude-video-editing-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "ai video", "clip finding"]
---

# Aimvgg Claude Video Editing Skills - Setup Guide

**Source:** [aimvgg/claude-video-editing-skills](https://www.skills.sh/aimvgg/claude-video-editing-skills) via skills.sh - 0.4K combined installs across 6 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 11 stars, Apache-2.0 license, `master` branch, last pushed 2026-10-20, one skill per top-level folder (skills/<skill>/SKILL.md with scripts, references and a recipe template), 39 files.
**Category:** Video editing for AI music videos and hype videos (clip finding, shot-for-shot restyling, face swap, cleanup, render QC, recipe writing)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 13 Pass, 5 Warn, 0 Fail.

aimvgg/claude-video-editing-skills is a six-skill set written while making real hype videos and AI music videos. Each skill was extracted from a video that shipped, and each covers one stage of the edit: finding the second someone said a line, restyling a reference video shot for shot, swapping a person in with video-to-video generation, cleaning up AI shots, gating the render, and writing the making-of recipe.

The skills are plain Agent Skills folders, so they install into Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode and roughly 70 more agents. Most videos start with find-youtube-clips-and-quotes, and the table in the README follows the order a real video is made. Each skill works when installed alone, and where one hands off to another it names it.

## Installation

Install all six skills with the skills CLI, or one by name:

```bash
npx skills add aimvgg/claude-video-editing-skills
npx skills add aimvgg/claude-video-editing-skills --skill restyle-reference-video
```

Add `--list` to see them first. As a Claude Code plugin, add the marketplace and install the `aimv` plugin:

```
claude plugin marketplace add aimvgg/claude-video-editing-skills
claude plugin install aimv@aimv
```

The skills then appear as `/aimv:<skill>`. The plugin also registers one optional MCP server, Arcmira, which the clip finder uses to search podcasts by speaker; sign in with `/mcp` when you want it, or leave it off.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| check-video-render | 77 | Gate a finished render before anyone watches it: frame count, audio to the last frame, silent tails, loudness, true peak, browser playback, plus eyes-and-ears checks. |
| restyle-reference-video | 72 | Restyle a reference video shot for shot around a new subject, keeping its cuts, timing, camera moves, look and song. |
| clean-up-ai-video | 72 | Finish AI-generated or real footage one shot at a time: paint out logos and signs, upscale, change frame rate, add a film look, grade and blur. |
| v2v-video-to-video-swap | 69 | Put a person into any clip with video-to-video generation, keeping the clip's motion, timing and camera. |
| find-youtube-clips-and-quotes | 68 | Find the moment someone says a line in a video or podcast, quote it with a timestamped link, and cut the span between words. |
| write-aimv-recipe | 67 | Look up how AI music videos were made on AIMV and write a recipe repo with an eight-section guide and storyboard page. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Video is easy to ask for and hard to make well, and AI video compounds the failure modes: generated shots look too clean, renders go silent at the end, and nobody checks before posting. This suite packages each failure as a named skill with a handoff to the next, so a Hermes agent runs a pipeline instead of improvising.

The cost discipline is the part builders should notice. Cutting, rendering and checks run locally, but swapping a person in bills the user's own provider account, so the skills name the price and wait for approval before any paid run. The three-gate pattern (show clips, approve, then generate) is embedded across the set.

The render gate closes the loop: check-video-render blocks a draft until frames, audio, loudness and browser playback pass, which is the step a model left to itself will skip.

## Usage

| You say | What happens |
|---|---|
| "Find three clips of Jensen Huang saying 'accelerated computing'" | Loads find-youtube-clips-and-quotes and returns quotes with timestamped links, then cuts each span between words. |
| "Make this hype video but about our founder" | Loads restyle-reference-video and remakes the reference shot for shot against its own clock. |
| "Put me in this clip" | Loads v2v-video-to-video-swap, builds a character sheet and runs video-to-video with the source clip as reference. |
| "Upscale this shot and give it a film look" | Loads clean-up-ai-video and finishes the shot to match the footage around it. |
| "Is the render ready to post" | Loads check-video-render and gates frames, audio and browser playback. |
| "Write up how we made it" | Loads write-aimv-recipe and writes the recipe repo and AIMV entry. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aimvgg/claude-video-editing-skills/master/skills/check-video-render/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/aimvgg/claude-video-editing-skills/master/skills/restyle-reference-video/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| check-video-render | Pass | Pass | Pass |
| restyle-reference-video | Pass | Warn | Warn |
| clean-up-ai-video | Pass | Pass | Pass |
| v2v-video-to-video-swap | Pass | Warn | Pass |
| find-youtube-clips-and-quotes | Pass | Pass | Warn |
| write-aimv-recipe | Pass | Pass | Warn |

The sample covers all 6 indexed listings with 13 Pass, 5 Warn and 0 Fail across the three scanners. The Warn cells land in restyle-reference-video (Socket and Snyk), v2v-video-to-video-swap (Socket) and find-youtube-clips-and-quotes and write-aimv-recipe (Snyk). No skill carries a Fail verdict.

## Limitations

- Snapshot data, verified 2027-01-01: 425 combined installs across 6 indexed listings; 11 GitHub stars; Apache-2.0; last pushed 2026-10-20. Counts drift over time.
- The repository uses the `master` branch, not main; keep it in any raw URL.
- The skills assume a local machine with ffmpeg, Node 20 or newer, uv, Python 3 and Chrome; a remake also needs librosa, demucs, opencv-python-headless, mediapipe, an R2 or S3 bucket and a Modal account.
- Swapping a real person into footage needs their consent, and the skills record it; reposting sports, film or music footage carries copyright risk.
- restyle-reference-video and find-youtube-clips-and-quotes share a byte-identical pull.mjs script, so change both copies together.

## Related

- [ChatGPT Video Editing Skills - Short-Form Editor Setup](/hermes/skills/catalog/jaycheng1103-chatgpt-video-editing-skills-setup)
- [EditAtlas Skills - Video Editing for Agents Setup](/hermes/skills/catalog/editatlas-skills-setup)
- [Video Motion Craft - Cinematic Video Editing Skill Setup](/hermes/skills/catalog/vibegameengine-video-motion-craft-setup)
- [FavStash AI Video Editing Skills - Video Studio Setup](/hermes/skills/catalog/alisadiq-ai-favstash-ai-video-editing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with --skill <name>; the whole flow needs them installed together, but a narrow job needs only one.
- Check the current leaders on aimv.gg/generators before choosing a generation model.
- The skills name the price and wait for your yes before any paid run; approve stills before a batch or long render.
- Arcmira is optional; without it the clip finder cuts by URL and searches YouTube by title.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
