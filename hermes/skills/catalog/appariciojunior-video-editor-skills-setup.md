---
title: "Video Editor Skills - DaVinci Resolve Edit Suite Setup"
description: "appariciojunior/video-editor-skills: 2.1K combined installs across 12 listings; teaches Claude Code video editing in DaVinci Resolve Studio."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/appariciojunior-video-editor-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "davinci resolve", "youtube"]
---

# Video Editor Skills - Setup Guide

**Source:** [appariciojunior/video-editor-skills](https://www.skills.sh/appariciojunior/video-editor-skills) via skills.sh - 2.1K combined installs across 12 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 564 stars, NOASSERTION license (CC BY-NC 4.0 per the LICENSE file), `main` branch, last pushed 2026-10-23, one skill per folder under `skills/<name>/SKILL.md` plus a template config, 18 files.
**Category:** Video editing and post-production (DaVinci Resolve Studio transcript cuts, pacing, B-roll, captions, motion graphics and YouTube export)
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 35 Pass, 1 Warn, 0 Fail.

appariciojunior/video-editor-skills teaches Claude Code to act as a first-pass video editor for YouTube vlogs and classes in DaVinci Resolve Studio. The creator films and makes the taste calls; the agent imports footage, cuts retakes and dead air, keeps B-roll, scores the video, writes clean captions, adds brand motion graphics and helps export.

These are skills only: the method, the numbers, the rules and the traps learned on real edits. There is no shipped code, so the agent reads the skills and builds the small scripts with you for your setup. A LEARNINGS.md records what went wrong and how it was fixed, and the suite is CC BY-NC 4.0 (no commercial use without asking the author).

## Installation

Install from the skills.sh listing (the README does not carry an npx skills command):

```bash
npx skills add appariciojunior/video-editor-skills
```

As a Claude Code plugin (keeps the skills together), run `/plugin install <path-or-git-url-to-this-folder>`. Or copy the skills by hand with `cp -R skills/* ~/.claude/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vlog-pacing | 214 | The numbers and rules that make a transcript cut feel natural: silence detection, pads, pause rules and jump-cut zoom. |
| music-and-sound | 188 | Score a vlog with Epidemic Sound: one cue per section, a ducking envelope and tasteful transition sound. |
| motion-overlays | 188 | Brand motion graphics from a Remotion kit timed to the creator's words, face-safe and caption-safe. |
| resolve-scripting | 185 | Practical DaVinci Resolve Studio scripting knowledge, including the traps that fail or crash Resolve 21. |
| captions | 177 | Clean burned-in captions from the verbatim transcript, with fillers removed and names checked. |
| rough-cut | 176 | Editorial rules for what to keep in talking-head footage and the keep-list formats that drive cuts. |
| broll | 175 | Find, watch and cut B-roll by action and story rather than fixed length. |
| voice-and-audio | 174 | Voice treatment: loudness normalization, muffled-voice diagnosis and an EQ recipe. |
| edit-video | 172 | The one-command first-pass edit from raw footage to a timeline in the open Resolve project. |
| video-editor-setup | 168 | Set up the AI first-pass editing workspace: folders, tools, safe key handling and the Resolve template. |
| youtube-export | 168 | DaVinci Resolve Deliver settings for great YouTube quality without 25 GB files. |
| figma-roundtrip | 160 | Keep the motion-graphics kit and its editable Figma boards in sync with the Remotion components. |

No indexed listings fall below the cutoff; all 12 appear above.

## Why This Matters for Hermes Agents

Video editing is full of tacit rules (silence detection thresholds, word pads, ducking envelopes, bitrate choices) that are expensive to relearn per project. This suite encodes those as skills, so an agent gets proven defaults instead of inventing them, and LEARNINGS.md gives it the failure history too.

The safety model is worth copying: raw footage is never modified, the agent only adds to Resolve (new timelines, new clips) and never touches the template or existing projects, and API keys are never printed. That makes the agent a safe pair of hands on a creator's real media.

## Usage

| You say | What happens |
|---|---|
| "set up my video editor" | video-editor-setup asks about the camera, Resolve project and brand, then builds the workspace. |
| "edit the new video" | edit-video ingests raw footage, cuts retakes and dead air, keeps B-roll and builds the timeline. |
| "too choppy, music louder on B-roll" | The agent applies pacing and music rules and records the lesson in CLAUDE.md. |
| "add captions" | captions produces clean, corrected, one-line-at-a-time captions from the transcript. |
| "make it interesting with graphics" | motion-overlays renders timed brand graphics placed safe of faces and captions. |
| "export this for YouTube" | youtube-export applies Deliver settings for quality without oversized files. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/appariciojunior/video-editor-skills/main/skills/vlog-pacing/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/appariciojunior/video-editor-skills/main/skills/edit-video/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vlog-pacing | Pass | Pass | Pass |
| music-and-sound | Pass | Pass | Pass |
| motion-overlays | Pass | Pass | Pass |
| resolve-scripting | Pass | Pass | Pass |
| captions | Pass | Pass | Warn |
| rough-cut | Pass | Pass | Pass |
| broll | Pass | Pass | Pass |
| voice-and-audio | Pass | Pass | Pass |
| edit-video | Pass | Pass | Pass |
| video-editor-setup | Pass | Pass | Pass |
| youtube-export | Pass | Pass | Pass |
| figma-roundtrip | Pass | Pass | Pass |

All 12 indexed listings were sampled. Every Gen Agent Trust Hub and Socket verdict is Pass, and Snyk raises a single Warn on captions, for 35 Pass, 1 Warn and 0 Fail overall.

## Limitations

- Snapshot data, verified 2026-12-24: 2,145 combined installs across 12 indexed listings; 564 GitHub stars; NOASSERTION (CC BY-NC 4.0); last pushed 2026-10-23. Counts drift over time.
- CC BY-NC 4.0: free to use, share and adapt with credit, but not for sale; you may not sell these skills or a modified version, or use them in anything sold.
- The package is skills only with no code; the agent builds the supporting scripts with you, so the first edit needs a workspace setup.
- Requires DaVinci Resolve Studio (external scripting), ffmpeg, Python 3.9+, and a speech-to-text API with word timestamps; Epidemic Sound, Figma and Remotion are optional.
- The security sample covers all 12 listings; still re-check the skills.sh pages before production use.

## Related

- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [Motion Graphics Skills - B-roll and Explainer Video](/hermes/skills/catalog/barty-motion-graphics-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [ComfyUI Expert Skills - Video Production Setup](/hermes/skills/catalog/comfyui-expert-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run video-editor-setup before the first edit so the workspace and Resolve template exist.
- Keep the speech-to-text key in system/keys.env; the agent never reads or prints it.
- Give feedback in plain words; every lesson lands in CLAUDE.md for the next video.
- Read LEARNINGS.md before a complex edit for the known failure modes.
- Let resolve-scripting handle anything that talks to the Resolve API; it documents the silent failures.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
