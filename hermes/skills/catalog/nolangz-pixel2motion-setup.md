---
title: "Pixel2Motion - AI Logo Animation Skill Setup"
description: "nolangz/pixel2motion: 0.9K combined installs across 1 listing; turns raster logos into SVG motion, HTML demos and video previews."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nolangz-pixel2motion-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "logo animation", "svg", "motion design"]
---

# Pixel2Motion - Setup Guide

**Source:** [nolangz/pixel2motion](https://www.skills.sh/nolangz/pixel2motion) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 2,843 stars, MIT license, `main` branch, last pushed 2026-12-24, root `SKILL.md` with `references/`, `scripts/`, `assets/` and `docs/`, 125 files.
**Category:** Logo animation and motion design (SVG motion, HTML demos, GIF and video previews, motion QA)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

nolangz/pixel2motion is an open-source Codex and Claude skill for logo animation, SVG animation and AI-assisted brand motion. It turns PNG, JPG, WebP or screenshot logos into clean motion-ready SVG, then exports animated logo HTML, GIF/video previews and motion QA evidence.

Every animation is authored against a QA-verified static vector: the raster logo is traced and repeatedly compared until the mark, dot, wordmark and ink weight hold up, and only then is motion choreographed on top. A commercial Pixel2Motion service is coming online at pixel2motion.com beyond the open-source skill.

## Installation

The README carries no `npx skills add` command; the skills.sh listing command is:

```bash
npx skills add nolangz/pixel2motion
```

The skill runs from the repository's root `SKILL.md` plus `references/` and `scripts/`. Set up the local runtime, which needs Python 3.10 or later, Chrome or Chromium, and Playwright:

```bash
python3 -m venv .venv
.venv/bin/pip install pillow numpy playwright
.venv/bin/python -m playwright install chromium
```

ffmpeg is optional, for MP4 export and small MP3 audio in the page. If Chrome is not on the default path, set `CHROME_BIN` before running render checks.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pixel2motion | 905 | Turn a raster logo into a QA-verified SVG, choreograph its motion, and export animated HTML, GIF/video previews and motion QA evidence. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Logo animation is easy to ask for and hard to get right, because the vector has to match the source before any motion makes sense. Pixel2Motion enforces that order: the static SVG is fit and QA-checked against the raster first, and the clean semantic SVG becomes the final-frame contract for the animation, so a Hermes agent does not animate on top of a distorted trace.

The skill also makes the deliverable checkable. Deterministic frame capture, motion-continuity probes and overlay evidence turn "it looks animated" into measured QA output, which matters for builders who hand animations to clients or reviewers. Everything renders to a dependency-free HTML demo with replay and speed controls, so the result opens anywhere.

## Usage

| You say | What happens |
|---|---|
| "Animate my PNG logo into an SVG reveal" | Traces the raster to a clean motion-ready SVG, authors choreography, and emits the HTML demo. |
| "Add a brand tune to this logo animation" | Measures the animation and scores synced SFX and a motif via the host's sound route. |
| "Prove the vector matches my logo before animating" | Runs the fitting QA and writes overlay evidence comparing vector to raster. |
| "Export this animation as a video" | Renders the HTML and muxes sound into an MP4 with ffmpeg. |
| "Check the motion does not glitch in the middle" | Probes risky windows for continuity with deterministic frame capture. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nolangz/pixel2motion/main/SKILL.md | head -8
```

After installing, read SKILL.md and the relevant reference files before fitting or choreographing, and check the scripts directory for the helpers the workflow calls.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pixel2motion | Pass | Warn | Pass |

The single sampled listing scores Pass from Gen Agent Trust Hub and Snyk, with a Warn from Socket. This is the only indexed listing, so the verdict covers the whole suite.

## Limitations

- Snapshot data, verified 2026-12-29: 905 combined installs across 1 indexed listing; 2,843 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Local rendering needs Python 3.10+, Pillow, numpy, Chrome or Chromium, Playwright, and ffmpeg for video export.
- Sound behavior differs by host: Codex scores sound through its Sound plugin, while Claude and other hosts use the bundled CC0 local samples.
- The README mixes English and Chinese; the skill instructions are the source of truth for the workflow steps.

## Related

- [Iamsaipreetham Motion Design - Five Animation Styles Setup](/hermes/skills/catalog/iamsaipreetham-motion-design-skills-setup)
- [SVG Creator Skill - Illustration and Animation Setup](/hermes/skills/catalog/upbrew-tech-svg-creator-skill-setup)
- [Animate - Procedural Animation in Code Setup](/hermes/skills/catalog/cth9191-animate-setup)
- [Product Launch Video Skill - Remotion Launch Film Setup](/hermes/skills/catalog/memex-lab-product-launch-video-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read SKILL.md and the relevant reference files before fitting or choreographing.
- Approve the static vector overlay evidence before authoring motion on top of it.
- Keep generated deliverables, motion captures and local virtual environments out of git per the publishing checklist.
- Set `CHROME_BIN` if Chrome is not on the default path before running render checks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
