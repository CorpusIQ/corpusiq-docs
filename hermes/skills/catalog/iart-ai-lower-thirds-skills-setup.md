---
title: "Lower Thirds Skills - Transparent Overlay Setup"
description: "iart-ai/lower-thirds-skills: 2.5K combined installs across 1 listing; animated transparent lower thirds rendered to WebM or ProRes by your agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iart-ai-lower-thirds-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "lower thirds", "transparent video", "obs", "stream overlay"]
---

# Lower Thirds Skills - Setup Guide

**Source:** [iart-ai/lower-thirds-skills](https://www.skills.sh/iart-ai/lower-thirds-skills) via skills.sh - 2.5K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-11-11, one skill at `skills/lower-thirds/SKILL.md` with a template, render script and delivery reference (17 files).
**Category:** Video / stream overlays and broadcast graphics
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

This pack from iart.ai lets an agent make animated lower thirds and other broadcast overlays, name straps, corner bugs, subscribe reminders, and scripture or song titles, as transparent video files with a real alpha channel. Every frame is drawn in JavaScript on a canvas and rendered to WebM with alpha for OBS and browsers, or ProRes 4444 for Premiere Pro, DaVinci Resolve and Final Cut. No After Effects, no template library, no green screen.

It is one pack in a 19-pack open-source motion collection from the same publisher. The distinctive part is the self-check loop: a transparent graphic has failure modes you cannot see until it is over footage, so the render script verifies the background stays transparent, the first and last frames are empty, text stays in the title-safe area, and the encoded file decodes back as see-through.

## Installation

```bash
npx skills add iart-ai/lower-thirds-skills
```

Or add it as a Claude Code plugin marketplace:

```text
/plugin marketplace add iart-ai/lower-thirds-skills
```

then `/plugin install lower-thirds-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lower-thirds | 2,485 | Animated lower thirds, name straps, corner bugs and subscribe reminders drawn in JavaScript and rendered to WebM alpha or ProRes 4444. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Lower thirds look simple, but the transparent-background requirement makes them an easy failure case for an agent: a graphic that paints an opaque background looks fine in isolation and breaks the moment it is keyed over footage. This skill encodes the checks (title-safe margins, empty first and last frames, font loading, post-encode alpha verification) so the agent catches the problem before you do.

The delivery contract is agent-friendly. One request produces a WebM for OBS, a ProRes 4444 MOV for NLE editors, and the source HTML page, so the same design can be re-rendered at a different scale or with changed names. That deterministic, re-runnable output is the pattern you want for repeatable stream graphics.

For a builder wiring media into an agent, the takeaway is the self-verification design: the render script runs its own checks and hands back contact sheets, so the agent can look at its work rather than claim it is done.

## Usage

| You say | What happens |
|---|---|
| "Lower thirds for my podcast Off the Record: me (Maya Chen, Host) and my guest Daniel Ortiz, Founder, Northwind. I edit in Premiere." | Designs the graphic for the show and renders a ProRes 4444 MOV with alpha. |
| "An animated name card for my Twitch stream, I'm PixelPilot, speedrunning Hollow Knight. Neon. I use OBS." | Renders a WebM with alpha for OBS, or the page as a Browser Source. |
| "A lower third for Pastor Grace Owens, sermon series 'Rooted', and one for the scripture reading. Warm and elegant." | Produces one file per person plus the scripture card. |
| "Add a subscribe reminder corner bug to my stream." | Draws a corner bug and renders it as a transparent overlay. |
| "Change the guest name and re-render at 4K." | Edits the CARDS in the source HTML and re-renders with `--scale 2` at 3840x2160. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/iart-ai/lower-thirds-skills/main/skills/lower-thirds/SKILL.md | head -20
```

After installing, run `npm i playwright-core` (from a clone, in the repo root) and check that ffmpeg and Chrome are available, then ask for a lower third and review the stills and contact sheets the script produces.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lower-thirds | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listing and passes all three scanners. The workflow runs locally (canvas rendering, ffmpeg encoding, Playwright screenshotting) and needs no API keys, so there is no external data path to review.

## Limitations

- Snapshot data, verified 2026-12-18: 2,485 combined installs across 1 indexed listing; 2 GitHub stars; MIT license; last pushed 2026-11-11. Counts drift over time.
- This suite was built and tested with Claude Opus 5.5 and leans on a model that can look at images to review its own stills; other models are untested.
- Requirements: Node 18+, `npm i playwright-core`, ffmpeg with libvpx-vp9 and prores_ks, and Chrome (or `npx playwright install chromium`).
- ProRes 4444 output targets Premiere Pro, DaVinci Resolve and Final Cut; editors without alpha support get an MP4 on a green ground for chroma key instead.
- It renders graphics only; it does not edit or composite over existing footage, which is the surrounding workflow's job.

## Related

- [IART Web Animation Skills - GSAP and SVG Suite](/hermes/skills/catalog/iart-web-animation-skills-setup)
- [WebGL Animation Skills - Three.js and Shaders](/hermes/skills/catalog/iart-webgl-animation-skills-setup)
- [E-Commerce Video Skills - Product Video Setup](/hermes/skills/catalog/iart-ai-ecommerce-video-skills-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the Browser Source option in OBS to change a name without re-rendering the file.
- Re-render the same design at 3840x2160 with `--scale 2` instead of rebuilding from scratch.
- Review the stills over a checkerboard, a dark and a light background so every word is judged against both.
- Edit the `CARDS` array in the source HTML page to swap names, then render again for a repeatable batch.
- Confirm your model can look at images before relying on the self-check; the design review depends on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
