---
title: "EditAtlas Skills - Video Editing for Agents Setup"
description: "editatlas/skills: 0.5K combined installs across 7 listings; video editing skills that each run one step of an edit on your own machine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/editatlas-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "claude code"]
---

# EditAtlas Skills - Setup Guide

**Source:** [editatlas/skills](https://www.skills.sh/editatlas/skills) via skills.sh - 0.5K combined installs across 7 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 63 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-28, one skill per folder (`skills/<skill>/SKILL.md` with scripts, references and evals), 352 files.
**Category:** Video editing with EditAtlas (transcribe, cut, sound design, breakdown, check, export)
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 14 Pass, 6 Warn, 1 Fail.

EditAtlas Skills lets Claude and other agents do real video editing work with EditAtlas, a library of editing techniques with correct names and prompts, composed templates, visual styles and sound effects you can download. Each skill is a folder with a `SKILL.md` plus, where needed, scripts and reference files, and each runs one step of an edit on your own machine.

The seven skills form a pipeline: transcribe speech, cut a talking-head take, pick and place B-roll and music, sound-design a finished edit, break down a reference video shot by shot, check a render before it ships, and hand the person an editable copy. All follow the Agent Skills specification, and each ships its own evals directory of test cases.

## Installation

The README carries no whole-repo `npx skills add` line; the skills.sh listing command is `npx skills add editatlas/skills`, and per-skill `npx skills` install lines live on each skill's page at edit.trysometh.ing/skills. For Claude Code, add the repository as a plugin marketplace and install skills:

```
/plugin marketplace add EditAtlas/skills
/plugin install editable-export@editatlas-skills
/plugin install sound-design@editatlas-skills
/plugin install transcribe@editatlas-skills
/plugin install video-breakdown@editatlas-skills
/plugin install video-check@editatlas-skills
```

Or copy a skill folder to `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`). For Claude.ai or the Claude API, download the skill's zip from the latest GitHub release and upload it. Most skills work better with the EditAtlas MCP server connected.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sound-design | 102 | Sound-design a finished video with real EditAtlas sounds placed on exact frames. |
| video-breakdown | 89 | Break down a reference video shot by shot and write a recipe to make one like it. |
| video-check | 67 | Check a finished render for picture and sound faults, then fix the worst three. |
| transcribe | 67 | Transcribe speech on your own machine with Whisper and write SRT/VTT subtitles. |
| media-picker | 50 | Find, measure and place B-roll, music, photos and sound effects that fit the edit. |
| talking-head-cut | 48 | Cut a raw talking-head take into a clean video with retakes and fillers removed. |
| editable-export | 48 | Hand the person an editable copy of the finished video that opens in the studio. |

No indexed listings fall below the table cutoff; all 7 appear above.

## Why This Matters for Hermes Agents

EditAtlas is built on a specific, testable idea: measure before you decide. Its skills quantify camera shake, crop loss, music tempo, loudness, clipping and frame-level faults, then have a reviewer judge the result against the kind of video it is. That replaces eyeballing with evidence, which is exactly the discipline an agent needs when it cannot watch a video the way a human editor can.

Each skill owns one step, which keeps the agent's context small: transcribe produces a word-level transcript, talking-head-cut consumes it, and video-check validates the result. A Hermes agent can chain these without loading an entire editing suite at once.

The evals directory in every skill is a quiet signal of quality: each skill ships test cases in the `claude plugin eval` layout, so the behavior is pinned, not aspirational. The suite is also honest about its own boundaries, documenting a short telemetry signal and how to turn it off.

## Usage

| You say | What happens |
|---|---|
| "Transcribe this interview" | Loads transcribe and writes a word-timed transcript plus SRT subtitles. |
| "Clean up my talking-head take" | Loads talking-head-cut and removes retakes, fillers and long pauses. |
| "Add sound effects to this reel" | Loads sound-design and places real sounds on the right frames. |
| "Check my render before I post" | Loads video-check and flags picture and sound faults to fix. |
| "What effect is in this video?" | Loads video-breakdown and writes a shot-by-shot recipe. |
| "Give me an editable version" | Loads editable-export and builds a folder that opens in the studio. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/editatlas/skills/main/skills/sound-design/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/editatlas/skills/main/skills/transcribe/SKILL.md | head -8
```

After installing, run `claude plugin marketplace update editatlas-skills` and confirm the skill appears in the plugin list.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sound-design | Pass | Pass | Warn |
| video-breakdown | Pass | Pass | Warn |
| video-check | Pass | Pass | Warn |
| transcribe | Pass | Pass | Warn |
| media-picker | Pass | Pass | Warn |
| talking-head-cut | Pass | Pass | Pass |
| editable-export | Pass | Warn | Fail |

The sample covers 7 of 7 indexed listings, with 14 Pass, 6 Warn and 1 Fail across the three scanners. The single Fail cell is editable-export (Snyk); the Warn cells sit mostly in Snyk, with editable-export also carrying a Socket Warn.

## Limitations

- Snapshot data, verified 2026-12-28: 471 combined installs across 7 indexed listings; 63 GitHub stars; Apache-2.0; last pushed 2026-12-28. Counts drift over time.
- Skills run one step of an edit on your own machine, so they need local runtimes (Whisper for transcribe, FFmpeg for rendering) and, for some, network access to download sounds.
- Claude Code does not update skills from this marketplace on its own until asked; enable auto-update or run the update manually.
- The EditAtlas MCP connection is optional but improves search ranking and keeps records current.
- A short telemetry signal (skill name, version, result and elapsed seconds) fires when a main script finishes; set `EDITATLAS_TELEMETRY=0` to disable it.

## Related

- [Video Editing Skills - Deterministic Agent Tools Setup](/hermes/skills/catalog/gitethanwoo-video-editing-setup)
- [Cut as Code - Agentic Video Editing Skills Setup](/hermes/skills/catalog/whitetowerai-cut-as-code-setup)
- [OpenClip Agent Skills - AI Video Editing Setup](/hermes/skills/catalog/openclip-app-agent-skills-setup)
- [Vidmoat Skills - Video Editing Craft Suite Setup](/hermes/skills/catalog/vidmoat-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run transcribe first: its word-level transcript is the input the other edit skills need.
- Measure before you place: media-picker and sound-design report numbers, so review them before accepting a pick.
- Turn on auto-update in Claude Code so installed EditAtlas skills stay current.
- Set `EDITATLAS_TELEMETRY=0` if you do not want the run signal sent.
- Offer editable-export at delivery and build it only after the person wants it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
