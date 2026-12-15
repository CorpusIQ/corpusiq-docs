---
title: "Product Launch Motion - Launch Video Skill Setup"
description: "Setup guide for abubakrchan/product-launch-motion: 1.7K combined installs across 3 listings; a Claude Code skill that renders launch videos from a URL."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/abubakrchan-product-launch-motion-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "launch video", "motion graphics", "product launch"]
---

# Product Launch Motion - Launch Video Skill Setup

**Source:** [abubakrchan/product-launch-motion](https://www.skills.sh/abubakrchan/product-launch-motion) via skills.sh - 1.7K combined installs across 3 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 619 stars, MIT license, `main` branch, last pushed 2026-10-21. The v2 skill is a single `SKILL.md` at the repository root with `references/prompts.md` and `references/technique.md` alongside; the original v1 skill lives under `legacy/`.

**Category:** Product launch video generation (motion graphics)

**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 3 Warn, 0 Fail.

abubakrchan/product-launch-motion is a Claude Code skill that turns a website URL into a product launch video. Paste the URL, and the agent reads the site, writes the story, directs every scene and renders a 60 fps MP4 with music, synced sound effects and real motion blur. v2, rebuilt on plain HTML and closed-form springs, is meant for Claude Opus 5.5; the original v1 is kept under `legacy/`.

Every frame is a pure function of time, so renders are deterministic and can be quality-checked per beat. The skill enforces a set of rules drawn from review notes on real films (one shape that never cuts, a cursor that drives every change, music-first timing) and logs each creative call as a `DECISION:` line you can overturn in one reply.

## Installation

```bash
npx skills add AbubakrChan/product-launch-motion
```

Already installed? Get the latest version with `npx skills update`. To keep v1 for narrated explainers, install it alongside v2:

```bash
npx skills add AbubakrChan/product-launch-motion/legacy
```

Rendering needs Node 20 or newer, Playwright and FFmpeg, plus Python 3 with numpy for the beat grid and synthesized SFX. Everything runs locally and nothing costs money per render.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-launch-motion | 1,635 | Paste a website URL and render a 60 fps launch film with music-first timing and motion blur. |
| motion-launch-video | 65 | The v2 skill's interim name from October 13-14, 2026; remove and reinstall as product-launch-motion. |
| product-launch-motion-v1 | 37 | The v1 voiceover-led skill (GSAP and HyperFrames), kept under legacy/; use for narrated explainers. |

All 3 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The value of product-launch-motion for a Hermes agent is determinism. Every frame is a pure function of time, so the same input always renders the same film; per-beat quality checks and parallel rendering stay reliable, and an agent can iterate on one scene without re-rendering the rest.

The skill also externalizes taste as rules: one shape that never cuts, blur content swaps, springs with a tiny overshoot, a cursor that drives every change, music-first timing. These are encoded so an agent does not need a motion designer's eye to produce a launch film that looks expensive.

For builders, it is a self-contained creative pipeline that runs locally and costs nothing per render. The same mechanism that lets Claude Code direct the film lets a Hermes agent hand off a finished MP4, and the `DECISION:` log keeps every creative call visible and reversible.

## Usage

| You say | What happens |
|---|---|
| "Make a launch video for https://your-website.com" | The agent reads the site, writes the story, directs the scenes and renders a 60 fps MP4. |
| "Use one shape that never cuts" | Every state morphs from the same element; transitions are morphs or zooms, not cuts. |
| "Give me the director's notes" | The skill logs each creative call as a DECISION: line you can overturn in one reply. |
| "Keep the v1 voiceover style" | Install from legacy/ for voiceover-led films with GSAP and HyperFrames. |
| "Render the same film twice" | Each frame is a pure function of time, so you get the same pixels deterministically. |

## Verification

Confirm the skill landed, then probe the shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}" https://raw.githubusercontent.com/AbubakrChan/product-launch-motion/main/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-launch-motion | Pass | Warn | Pass |
| motion-launch-video | Pass | Warn | Pass |
| product-launch-motion-v1 | Pass | Warn | Pass |

The sample covers 3 of 3 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,737 combined installs across 3 indexed listings; 619 GitHub stars; MIT; last pushed 2026-10-21. Counts drift over time.
- Socket verdicts are Warn on all 3 sampled listings; Gen Agent Trust Hub and Snyk are Pass.
- v2 is meant for Claude Opus 5.5; the README notes smaller models follow the rules but miss the detail.
- The README also promotes a paid service, launchvideos.app, for getting a film made without Claude Code.
- The sample films in the repository do not travel: they were made for Cheerful and remain theirs (see NOTICE).

## Related

- [Claude Animation Skills - 16 Motion Styles Setup](/hermes/skills/catalog/claude-animation-skills-setup)
- [Motionmaxxing - Motion Graphics Polish for AI Video](/hermes/skills/catalog/tejashmakwana-motionmaxxing-setup)
- [Stickman Video Director - Faceless Animated Video Setup](/hermes/skills/catalog/stickman-video-director-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `npx skills add AbubakrChan/product-launch-motion`; the whole pipeline runs locally with no per-render cost.
- Use Claude Opus 5.5 for v2 results; smaller models follow the rules but miss the detail.
- Overturn any creative call by replying to its logged `DECISION:` line.
- Keep v1 for narrated explainers by installing from `legacy/` alongside v2.
- Check each track's licence before using a royalty-free song; some free libraries mix in restricted items.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
