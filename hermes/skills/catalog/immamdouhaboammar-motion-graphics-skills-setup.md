---
title: "Motion Graphics Skills - Code-Driven Motion Studio Setup"
description: "immamdouhaboammar/motion-graphics-skills: 4.1K combined installs across 65 listings; motion and video skills for brand films, kinetic type and 3D."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/immamdouhaboammar-motion-graphics-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "animation", "video production", "gsap"]
---

# Motion Graphics Skills - Setup Guide

**Source:** [immamdouhaboammar/motion-graphics-skills](https://www.skills.sh/immamdouhaboammar/motion-graphics-skills) via skills.sh - 4.1K combined installs across 65 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 104 stars, Proprietary (All Rights Reserved) license per README (GitHub reports NOASSERTION), `main` branch, last pushed 2026-12-18, one skill per folder under `skills/<name>/SKILL.md` with a mirrored set under `.agents/skills/`, 2,946 files.
**Category:** Motion graphics and video production for agents (creative direction, kinetic type, 2D and 3D animation, audio scoring, GSAP and Lottie).
**Quality Tier:** 🟠 Orange. 20 of 65 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

immamdouhaboammar/motion-graphics-skills is a 65-skill motion studio for coding agents: creative direction plus production skills for Claude Code, Codex and other agents, built on the HyperFrames runtime. The suite covers brand films, event promos, explainers, kinetic typography, product launch films, editorial motion and 2D and 3D sequences, with every frame produced in code rather than After Effects.

The studio is organised as a three-tier hierarchy: a director layer (motion-director for creative direction, motion-studio for coordination) over department leads and specialist craft skills, plus five formal quality gates run before any final render. brand-intake is the setup step every other skill reads first, a short interview that writes brand.md and MOTION.md so later skills stay on-brand.

## Installation

Install the skills from the skills.sh listing:

```bash
npx skills add imMamdouhaboammar/motion-graphics-skills
```

Then open Claude Code, pick Opus 5.5 with /model, and run brand-intake first. For MP4 export, add HyperFrames once with `npx skills add heygen-com/hyperframes`. To install by hand, clone the repo and copy the folders under `skills/` into `~/.claude/skills/` or a project's `.claude/skills/`; for Codex, copy them into `.agents/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| animated-chart | 81 | Make a looping animated chart in code, keeping every value exactly as given. |
| brand-intake | 76 | Setup interview that writes brand.md and MOTION.md that every other skill reads first. |
| motion-director | 75 | Master creative direction across concept, art direction, timing, review and rendering. |
| video-review-loop | 74 | Review a rendered video from recorded evidence before signoff, using FFprobe and FFmpeg. |
| vox-explainer | 72 | Build a Vox-style documentary explainer in code, 30 to 60 seconds. |
| title-sequence-3d | 71 | A cinematic 3D title sequence opener built with Three.js. |
| paper-cut-motion | 71 | Tactile stop-motion paper-cut and collage sequences at 12 fps. |
| motion-effects | 71 | Sixteen focused motion effects in your brand, reusing the project or registry first. |
| launch-video | 70 | A 30 to 45 second product launch video in code. |
| gsap-core | 70 | Official GSAP core API: tweens, easing, stagger, defaults and matchMedia. |
| motion-brief-writer | 69 | Turn a rough idea into a precise build brief in your brand. |
| gsap-timeline | 69 | Official GSAP timelines: sequencing, position parameter, nesting and playback. |
| assetseeker | 69 | Search free commercial-use assets across photos, video, music, SFX and fonts. |
| motion-design | 68 | Motion design principles: timing, easing and choreography for any animation system. |
| sfx-picker | 68 | Pick and assign sound effects from the Cozer SFX library to animation moments. |
| reel-export | 68 | Turn any horizontal or square video into a clean 1080x1920 Reel or TikTok. |

The remaining 49 indexed listings range from 35 to 67 installs.

## Why This Matters for Hermes Agents

Code-driven motion is hard to do well because creative direction, timing, audio and platform constraints each carry their own rules that do not fit in a system prompt. This suite packages that craft as loadable skills, so a Hermes agent producing a promo or explainer gets a director to route the work, a brand system to anchor it, and a review loop to catch defects before signoff.

The reuse-first ladder matters for context economy: motion-director routes to only the specialists a job needs, and every skill is told to reuse the current project, the existing skills and HyperFrames before building new infrastructure. The five director quality gates (hook, assets, art direction, audio loudness and platform safe zones) give an agent concrete pass and fail criteria instead of a subjective "make it good".

## Usage

| You say | What happens |
|---|---|
| "Direct this motion film from reference to final render" | motion-director handles concept, art direction, timing, review and rendering. |
| "Set up my brand for motion, here are five frames" | brand-intake interviews you and writes brand.md and MOTION.md. |
| "Animate my Q3 chart" | animated-chart builds a looping chart that keeps every value exactly as given. |
| "Make a Vox-style explainer about why we dream" | vox-explainer writes, voices and renders a 30 to 60 second explainer. |
| "Make this a reel for Instagram" | reel-export reformats the video to 1080x1920 with safe-zone checks. |
| "Review this render by timecode" | video-review-loop detects defects and logs timecoded evidence. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/imMamdouhaboammar/motion-graphics-skills/main/skills/motion-director/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/imMamdouhaboammar/motion-graphics-skills/main/skills/brand-intake/SKILL.md | head -8
```

After installing, run brand-intake once per brand, then confirm the skills appear under `.claude/skills/` or `.agents/skills/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| animated-chart | Pass | Pass | Pass |
| brand-intake | Pass | Pass | Pass |
| motion-director | Pass | Pass | Warn |
| video-review-loop | Pass | Pass | Fail |
| vox-explainer | Pass | Pass | Pass |
| title-sequence-3d | Pass | Pass | Pass |
| paper-cut-motion | Pass | Pass | Pass |
| motion-effects | Pass | Pass | Pass |
| launch-video | Pass | Pass | Pass |
| gsap-core | Pass | Pass | Pass |
| motion-brief-writer | Pass | Pass | Pass |
| gsap-timeline | Pass | Pass | Pass |
| assetseeker | Pass | Pass | Warn |
| motion-design | Pass | Pass | Pass |
| sfx-picker | Pass | Pass | Pass |
| reel-export | Pass | Pass | Pass |
| text-to-lottie | Pass | Pass | Pass |
| stitch-design-taste | Pass | Pass | Pass |
| speech-to-text | Pass | Pass | Pass |
| high-end-visual-design | Pass | Pass | Pass |

The sample covers 20 of 65 indexed listings: 57 Pass, 2 Warn and 1 Fail across the three scanners. One skill carries a Snyk Fail (video-review-loop), so read its skills.sh security page before relying on it. The remaining 45 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-24: 4,136 combined installs across 65 indexed listings; 104 GitHub stars; Proprietary (All Rights Reserved); last pushed 2026-12-18. Counts drift over time.
- The license is proprietary (All Rights Reserved) per the README while GitHub reports NOASSERTION, so treat the skills as source-available rather than open source.
- The security verdicts cover only 20 of 65 listings, leaving most skills unsampled.
- Many listings sit in mirrored paths under both `skills/` and `.agents/skills/`, so check which copy your agent actually loads.
- Rendering needs an execution-capable host with working dependencies; planning, storyboards and review run without a media-provider account.
- A photoreal human face is outside the code-only approach and still needs an image model.

## Related

- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Astral Plugins - Python uv, ruff and ty Setup](/hermes/skills/catalog/astral-sh-claude-code-plugins-setup)
- [Kinetic Typography Skills - Animated Text for Agents](/hermes/skills/catalog/kinetic-typography-skills-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run brand-intake once per brand before any specialist skill; every other skill reads brand.md and MOTION.md first.
- Start broad jobs with motion-director, and route narrow requests straight to a specialist.
- Add HyperFrames once for MP4 export instead of wiring ffmpeg by hand.
- The house rules ban defaults like typewriter text, glow, bounce and purple-to-blue gradients, so review output against those.
- Run director-gate-check before a final render to score the five studio quality gates.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
