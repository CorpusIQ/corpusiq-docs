---
title: "Animation Skills - Code-Driven Motion Graphics Setup"
description: "hmzbo/animation-skills: 0.9K combined installs across 7 listings; code-driven motion graphics rendered to MP4."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hmzbo-animation-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "motion", "remotion"]
---

# Animation Skills - Setup Guide

**Source:** [hmzbo/animation-skills](https://www.skills.sh/hmzbo/animation-skills) via skills.sh - 0.9K combined installs across 7 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 14 stars, MIT license (repo scaffolding; each skill dir carries its own license note), `main` branch, last pushed 2026-10-08, `skills/<bucket>/<skill-name>/SKILL.md` layout with 67 files.
**Category:** Code-driven motion graphics rendered to MP4
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 13 Pass, 4 Warn, 3 Fail.

animation-skills is a monorepo of agent skills that turn an AI coding agent into an animation studio, published by hmzbo. Each skill plans, codes and renders a motion piece from source code to MP4 across six engines: Manim (math explainers), Motion Canvas (TypeScript), Three.js (GPU 3D), wgpu-shaders (Rust GPU shader art), Remotion (React video) and GSAP (web motion). A shared `shared/ffmpeg/` backend provides the encode and frame-review recipes every skill reuses.

The skills are bucketed by license: `oss/` for MIT and Apache-2.0 code, `source-available/` for Remotion, and `proprietary-free/` for GSAP. The top listings are threejs (178 installs), manim (171) and gsap-motion (163). The legacy single-skill name `manim-animator` is retained as a listing (1 install) and now points at the Manim skill.

## Installation

Install everything with the skills CLI, or a single skill, or list first:

```bash
npx skills add Hmzbo/animation-skills
npx skills add Hmzbo/animation-skills -s manim
npx skills add Hmzbo/animation-skills -l
```

Add `-g` for a global install. A manual fallback copies the same flat result without npx:

```bash
python scripts/install.py --list
python scripts/install.py --skill manim --target ~/.config/opencode/skills
python scripts/install.py --all --target ~/.claude/skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threejs | 178 | Plan, code and render GPU 3D motion graphics with Three.js, capturing deterministic time-driven scenes headlessly to MP4. |
| manim | 171 | Plan, code and render mathematical explainer videos with Manim Community Edition, provisioned through uv. |
| gsap-motion | 163 | Plan, code and render web motion graphics with GSAP, seeking paused timelines per frame to MP4 plus a live web page. |
| motion-canvas | 162 | Plan, code and render explanatory videos with Motion Canvas v3 (TypeScript generators rendered to MP4). |
| remotion | 134 | Plan, code and render data-driven videos with Remotion 4 (React and TypeScript frame model to MP4). |
| wgpu-shaders | 131 | Plan, code and render native GPU shader-art motion graphics with Rust wgpu (fullscreen WGSL to MP4). |
| manim-animator | 1 | Legacy name for the Manim skill, now at `skills/oss/manim`; math explainer videos. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Each skill is a self-contained creative director: it storyboards the piece, writes idiomatic code for its engine, draft-renders at low quality for review, and only then delivers a full MP4. That staged loop is exactly what an agent needs to produce a correct render without burning time on full-quality passes for every iteration.

The repo is deliberately small and opinionated, with one skill per engine and a shared ffmpeg backend, so a Hermes agent can pick the right engine for the job (math, 3D, shaders, React video, web motion) and reuse the same render recipes across all of them. The license buckets make the commercial picture explicit: Remotion and GSAP are not OSI open source, and the repo tells you to check terms before commercial use.

## Usage

| You say | What happens |
|---|---|
| "Animate solving this equation step by step" | manim storyboards and renders a ManimCE explainer to a Full HD MP4. |
| "Make a 3D product spin" | threejs writes a pure-function-of-time scene and renders headless frames to MP4. |
| "Generate a branded marketing video" | remotion writes interpolate and spring compositions and renders them to MP4. |
| "Render a plasma shader animation" | wgpu-shaders writes a WGSL scene against the scaffold and encodes a 1080p60 MP4. |
| "Turn this into an animated chart" | motion-canvas writes TypeScript scenes and renders a 1080p MP4. |
| "Animate my hero intro and ship it as a web page" | gsap-motion builds timeline-driven scenes and delivers both MP4 and a live page. |
| "List the available skills" | `-l` prints the skill list before you install anything. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hmzbo/animation-skills/main/skills/oss/manim/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/hmzbo/animation-skills/main/skills/oss/threejs/SKILL.md | head -12
```

After installing, confirm the chosen skill directory exists under `skills/<bucket>/` and read its `SKILL.md` and `LICENSE` or `LICENSE.note` before commercial use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threejs | Pass | Warn | Fail |
| manim | Fail | Pass | Pass |
| gsap-motion | Warn | Warn | Pass |
| motion-canvas | Pass | Pass | Pass |
| remotion | Pass | Pass | Pass |
| wgpu-shaders | Warn | Pass | Pass |
| manim-animator | Fail | Pass | None |

The sample covers all 7 indexed listings. Three listings carry a Fail (manim and manim-animator on Gen Agent Trust Hub, threejs on Snyk), and four Warn verdicts sit across three listings; one Snyk cell reads None for the legacy manim-animator listing. The render pipeline shells out to ffmpeg and per-engine toolchains, so review the render scripts and license terms before commercial use.

## Limitations

- Snapshot data, verified 2026-12-22: 940 combined installs across 7 indexed listings; 14 GitHub stars; MIT license; last pushed 2026-10-08. Counts drift over time.
- Repo scaffolding is MIT, but each skill carries its own terms: Remotion is source-available (not OSI), and GSAP is proprietary-free with a non-compete clause.
- The README flags that non-`oss` skill stubs get full content in a later phase, so check a skill's frontmatter `status` before relying on it.
- threejs and manim carry Fail verdicts; read their security pages before production use.

## Related

- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [IART Motion Skills - Motion Graphics and Video Setup](/hermes/skills/catalog/iart-ai-motion-skills-setup)
- [iart JavaScript Animation Skills - Code-Drawn Motion](/hermes/skills/catalog/iart-javascript-animation-skills-setup)
- [Cinetic Skills - Motion Design for Coding Agents Setup](/hermes/skills/catalog/leonxlnx-cinetic-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Match the engine to the job: manim for math, threejs for 3D, wgpu-shaders for GPU procedurals, remotion for React video, gsap for web UI.
- Draft-render at low quality first; every skill is built to iterate cheaply before the full MP4.
- Check the license bucket before commercial use, since Remotion and GSAP sit outside the `oss/` bucket.
- Use `-l` to list before installing, and `-s manim` to grab a single skill instead of the whole monorepo.
- Verify a skill's `status` field in its frontmatter, since some non-`oss` stubs are still Phase 2.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
