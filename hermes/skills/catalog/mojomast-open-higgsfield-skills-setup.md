---
title: "Higgsfield Skills - AI Film Production Setup"
description: "Setup guide for mojomast/open-higgsfield-skills: 8.0K combined installs across 32 indexed listings; ComfyUI film, VFX and 3D pipelines."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mojomast-open-higgsfield-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "video", "comfyui", "ai film", "vfx"]
---

# Higgsfield Skills - AI Film Production Setup

**Source:** [mojomast/open-higgsfield-skills](https://www.skills.sh/mojomast/open-higgsfield-skills) via skills.sh - 8.0K combined installs across 32 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 171 stars, NOASSERTION, `main` branch, last pushed 2026-10-30. Thirty-seven skills live under `skills/<name>/SKILL.md`, each with stdlib-only Python scripts, ComfyUI API-format workflows and a per-skill requirements file.

**Category:** AI film production (ComfyUI, VFX, 3D, LoRA)

**Quality Tier:** 🟠 Orange. 20 of 32 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

mojomast/open-higgsfield-skills teaches a coding agent to act as a film crew, turning a one-line video idea into a finished short with open-weights ComfyUI workflows. The video-director orchestrator plans, renders, judges and assembles, routing 70 needs to sibling skills built on FLUX Klein, LTX-2.x, Qwen-Image-Edit, Wan, SeedVR2, ACE-Step, Chatterbox and Whisper.

Every skill is a plain SKILL.md plus stdlib-only Python scripts and ComfyUI API-format workflows, so any agent that reads Agent Skills can use them. No model weights are bundled; you bring a ComfyUI server (local GPU, Google Colab or hosted) and download the open weights yourself.

## Installation

Clone the repo and copy the skills into your agent's skills directory:

```bash
git clone https://github.com/mojomast/open-higgsfield-skills
cd open-higgsfield-skills
```

Codex, Cursor, OpenCode and Pi can share one install; Claude Code reads its own directory:

```bash
mkdir -p ~/.agents/skills && cp -r skills/* ~/.agents/skills/
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/
```

Hermes can tap the repo directly (untested against this layout):

```bash
hermes skills tap add mojomast/open-higgsfield-skills
```

video-director expects its sibling skills to sit next to it, so copy the whole `skills/` folder rather than a single skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-director | 259 | Top-level orchestrator turning a one-line idea into a finished short, recording a resumable manifest. |
| subtitles-captions | 259 | SRT/ASS captions from narration timing or Whisper ASR, burned in or shipped as sidecars. |
| story-bible | 257 | Story bible with logline, cast sheets, locations, props, style and voice. |
| shot-planning | 256 | Staged preproduction from a script to a locked shot list with human approval gates. |
| still-qa | 255 | Judge loop scoring generated stills and frames, then retrying once with a concrete fix. |
| film-assembly | 255 | Final cut with ffmpeg: normalize, join, narration over ducked music, export. |
| previs-control-passes | 253 | Block shots in 3D and export deterministic control passes for control-to-video. |
| video-upscale | 252 | Upscale and restore video or stills with open-weights SeedVR2. |
| shot-transitions | 252 | Bridging transition clips between two shots with LTX transition LoRAs. |
| ltx25-image-to-video | 252 | Animate a still into a shot with open-weights LTX-2.5, with native audio. |
| comfyui-preflight | 251 | Check a ComfyUI server has every node and weight file before submitting. |
| comfyui-connect | 251 | Submit ComfyUI API workflows, poll for completion and download outputs. |
| reframe-aspect | 250 | Reframe a finished clip to another aspect ratio by outpainting video. |
| camera-control | 250 | Animate a still with an explicit, repeatable camera move via Wan Fun Camera. |
| voiceover | 249 | Narration and voice-over with Chatterbox Multilingual TTS in 23 languages. |
| video-inpaint-remove | 249 | Remove or replace an object in a video using a mask. |

The remaining 16 indexed listings range from 241 to 248 installs.

## Why This Matters for Hermes Agents

This suite turns a coding agent into a film crew that runs entirely on open-weights models, which matters because hosted AI video products string closed models behind a paywall. The video-director skill encodes the whole production pipeline as a resumable JSON manifest, so every prompt, seed, model and cost is recorded rather than improvised. Approval gates sit on the bible, the shot plan, spend and stills, keeping a human in the loop where mistakes are expensive. For a Hermes agent the skills map to concrete, callable steps: ComfyUI connectivity, preflight checks, still QA judging, continuity checks and ffmpeg assembly, all reachable through stdlib-only Python. Because no skill calls a closed generation API, outputs stay auditable and self-hostable. That makes the suite a credible open alternative for film, ad and music-video work a single operator would otherwise outsource.

## Usage

| You say | What happens |
|---|---|
| "Use video-director to make a 30-second story short" | video-director runs intake, story bible, shot plan, stills, video, audio and assembly, producing a finished cut and a REPORT.md. |
| "Run comfyui-preflight for the standard tier" | comfyui-preflight lists the missing custom nodes and weight files without submitting anything. |
| "Remove the boom mic from shot_03.mp4, then upscale it" | video-inpaint-remove masks out the mic and video-upscale restores it with SeedVR2. |
| "Reframe final.mp4 to 9:16 and burn in captions" | reframe-aspect outpaints to the new aspect and subtitles-captions burns SRT text in. |
| "Make a 15-second vertical product spot for this photo" | The director picks a tier, flags weight-licence caveats for commercial use and assembles the spot. |
| "Run preflight against my Google Colab ComfyUI" | comfyui-preflight checks the server and reports what is missing for the chosen tier. |

## Verification

Confirm the skills copied into your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls ~/.agents/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/mojomast/open-higgsfield-skills/main/skills/audio-driven-motion/SKILL.md
```

Optionally dry-run the director without a GPU to confirm every route resolves:

```bash
cd skills/video-director
python3 scripts/direct.py routes
python3 scripts/direct.py run references/examples/story-short-30s.manifest.json --dry-run
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-director | Pass | Pass | Warn |
| subtitles-captions | Pass | Pass | Pass |
| story-bible | Pass | Pass | Pass |
| shot-planning | Pass | Pass | Pass |
| still-qa | Pass | Pass | Pass |
| film-assembly | Pass | Pass | Pass |
| previs-control-passes | Pass | Pass | Warn |
| video-upscale | Pass | Pass | Pass |
| shot-transitions | Pass | Pass | Pass |
| ltx25-image-to-video | Pass | Pass | Pass |
| comfyui-preflight | Pass | Pass | Pass |
| comfyui-connect | Pass | Pass | Pass |
| reframe-aspect | Fail | Pass | Pass |
| camera-control | Pass | Pass | Pass |
| voiceover | Warn | Pass | Pass |
| video-inpaint-remove | Pass | Pass | Pass |
| restyle | Pass | Pass | Warn |
| one-take-vfx | Pass | Pass | Pass |
| music-sfx | Pass | Pass | Pass |
| google-colab-runner | Pass | Warn | Pass |

The sample covers 20 of the 32 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 7,992 combined installs across 32 indexed listings; 171 GitHub stars; NOASSERTION; last pushed 2026-10-30. Counts drift over time.
- The repo tree carries 37 skill folders while the index covers 32 listings, so five skills are not yet indexed on skills.sh.
- The authors state no workflow has been run end to end on a GPU by the project; most routes were checked statically only.
- Model-weight licences are mostly unverified, and LTX-2 weights use a non-OSI community licence; check every model card before commercial use.
- The Google Colab runner is untested on a real Colab GPU, and its compute-unit rates are unverified placeholders.
- Hermes tap install and Pi project paths are untested against this layout.

## Related

- [ai-video-generation - AI Video Production (196K installs)](/hermes/skills/catalog/ai-video-generation-setup)
- [Ecliptic AI Skills - Beat-Synced Video Editing Setup](/hermes/skills/catalog/ecliptic-ai-skills-setup)
- [Brag - Launch Video Skill for Agents](/hermes/skills/catalog/brag-launch-video-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run comfyui-preflight before the first run on any new or changed server; it lists missing nodes and weights without spending anything.
- Use the draft tier (16 GB) for quick iterations and step up to standard or max only when the shot needs it.
- Keep the resumable JSON manifest in version control; it records every prompt, seed, model and cost for a re-run.
- Check the weight licence before commercial use; LTX-2 is non-OSI and FLUX.2 Klein 9B is believed non-commercial.
- Drive a local 16 GB+ GPU when available; Google Colab is the fallback and needs a compute-unit cap.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
