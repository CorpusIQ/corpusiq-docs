---
title: "Shot Director - Kling 4.0 AI Video Planning Setup"
description: "joshpocock/shot-director: 0.2K combined installs across 1 listing; a Claude Code skill that plans AI video shots as keyframes and grades each take."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/joshpocock-shot-director-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "kling", "video editing"]
---

# Shot Director - Setup Guide

**Source:** [joshpocock/shot-director](https://www.skills.sh/joshpocock/shot-director) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-10-27, a single skill under `skills/shot-director/SKILL.md` with references, scripts and worked examples, 53 files.
**Category:** AI video production (planning and grading Kling 4.0 video shots and edits)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

joshpocock/shot-director is a single Claude Code skill that plans multi-shot AI video scenes with dialogue and grades what comes back. It writes shot lists and Kling 4.0 References prompts, grades cuts, lines, lip sync and face consistency from the downloaded clip, plans single shots as keyframes and grades each attempt, and checks edited clips for drift. It is built for Kling 4.0 on Higgsfield; the keyframe tools work with any video model that takes keyframes.

## Installation

The skills.sh listing command is:

```bash
npx skills add joshpocock/shot-director
```

The README carries none; it installs by copying the skill folder. For every project:

```bash
cp -r skills/shot-director ~/.claude/skills/
```

Or for one project, copy into `<your-project>/.claude/skills/`. Requirements: Python 3.10 or newer, ffmpeg and ffprobe on PATH, and `pip install numpy pillow opencv-python`; Scene mode also needs faster-whisper.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shot-director | 158 | Plan and grade AI video scenes with dialogue, plan keyframed shots and check edits for drift on Kling 4.0. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

AI video generation spends credits per take, and the failure modes are measurable: lines that collide, faces that drift, cuts that miss the beat. This skill packages that craft as a plan-grade loop, so an agent writes a timed shot plan first and grades each take against it before spending more.

The grading is evidence based: scene_grade.py matches cuts, transcribes and fuzzy-matches lines, and exports face grids and lip-sync strips for a human to confirm. grade.py scores keyframes HIT, LATE, EARLY or MISS and proposes exactly one prompt change for the next attempt. drift.py catches edits that changed more than asked.

The script-first design matters for builders: the four Python scripts need no network (faster-whisper downloads its model once) and run on Windows, macOS and Linux, so the loop works without a browser or a cloud service.

## Usage

| You say | What happens |
|---|---|
| "Write the scene: a 30 s vertical micro-drama" | Writes scene.md and scene.json with a timed shot list and the Kling 4.0 References prompt. |
| "Grade this scene. Did every line land?" | Runs scene_grade.py and scores cuts, lines, lip sync and faces out of 4. |
| "Plan a 30-second ad as 4 keyframes" | Writes plan.md and plan.json with keyframes, image prompts and a consistency checklist. |
| "Grade attempt-1.mp4 against the plan" | Runs grade.py and calls each keyframe HIT, LATE, EARLY or MISS. |
| "The client wants it matte black. Check the edit" | Runs drift.py and reports what changed that was not asked for. |
| "Log 42 credits for attempt 2" | Updates the CSV ledger with tally.py. |
| "Which format should I use?" | Picks one of three proven 30 s formats and writes the scene on its beat timing. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/joshpocock/shot-director/main/skills/shot-director/SKILL.md | head -8
```

After installing, confirm the skill folder is present in `~/.claude/skills/` and that ffmpeg is on your PATH.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shot-director | Pass | Pass | Pass |

The single sampled listing passes all three scanners (Gen Agent Trust Hub, Socket and Snyk). There is only one listing to sample, so re-check its skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 158 combined installs across 1 indexed listing; 1 GitHub star; MIT; last pushed 2026-10-27. Counts drift over time.
- Scene grading cannot judge lip sync or faces by itself; it shows frames for a human to confirm.
- Similarity is pixel based, so heavy lighting or motion lowers scores even when a frame is right; always read the pair images.
- Requires Python 3.10+, ffmpeg/ffprobe and numpy/pillow/opencv-python; Scene mode adds faster-whisper.
- Higgsfield interface facts were checked on 2026-10-23 and can change.

## Related

- [AI Storyboard - Film Storyboarding Agent Skills Setup](/hermes/skills/catalog/rainlib-ai-storyboard-setup)
- [Seedance 2.0 API - AI Video Generation Skill Setup](/hermes/skills/catalog/seedance2-api-setup)
- [Stickman Video Director - Faceless Animated Video Setup](/hermes/skills/catalog/stickman-video-director-setup)
- [Motion Graphics Skills - Launch Video Suite](/hermes/skills/catalog/motion-graphics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve stills and keyframes before spending video credits; the skill quotes credits before running a take.
- Let the human make the final SYNC and SAME calls; the scripts only suggest.
- Generate keyframes from the plan's prompts, then run the consistency checklist before spending.
- Log every take with tally.py so you know credits per usable second.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
