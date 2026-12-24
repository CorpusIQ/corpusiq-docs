---
title: "Product Film - Remotion Product Video Skill Setup"
description: "rieranthony/product-film-skill: 0.2K combined installs across 1 listing; a Claude Code skill that renders showreel-grade product films with Remotion."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rieranthony-product-film-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "video", "product marketing"]
---

# Product Film - Setup Guide

**Source:** [rieranthony/product-film-skill](https://www.skills.sh/rieranthony/product-film-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 435 stars, MIT license, `main` branch, last pushed 2026-09-26, the skill under `plugins/product-film/skills/product-film/` with reference, template and script files, 30 files.
**Category:** Product video production (Remotion, motion design, launch films)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

rieranthony/product-film-skill makes a showreel-grade product film in code: a landing-page loop, launch video, promo or demo reel rendered with Remotion and built on the product's own design system, components and voice.

The skill first learns the product (rules, tokens, components, the live site and what can and cannot be claimed), interviews for what the film should include, then writes the story, cuts music on the beat, builds scenes, reviews frames and renders a verified final film.

## Installation

In Claude Code:

```
/plugin marketplace add Rieranthony/product-film-skill
/plugin install product-film@product-film-skill
```

Or copy by hand:

```bash
git clone https://github.com/Rieranthony/product-film-skill
cp -R product-film-skill/plugins/product-film/skills/product-film ~/.claude/skills/
```

`npx skills add rieranthony/product-film-skill` is the skills.sh listing command; the README installs via the plugin or a manual copy.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-film | 211 | Render a product film (landing loop, launch video, promo, demo reel) with Remotion. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Product films are a case where an agent needs a real pipeline, not a prompt: measuring a beat grid, cutting music on bars, rendering a 240 fps master with motion blur and verifying color and duration are all scripted steps the skill owns.

The discovery stage is the reusable idea: the skill reads the product's rules, tokens and components and writes them to videos/BRAND.md, which wins over every default. That is a clean pattern for grounding any generated deliverable in a project's real design system.

The review loop (stills at each handoff, contact sheets, a half-res draft) keeps the human in the loop before the expensive final render.

## Usage

| You say | What happens |
|---|---|
| "Make a 45 second landing video with this song" | The skill learns the product, interviews, builds and renders. |
| "Create a launch film for our new feature" | Discovery reads tokens and components, then the film is built. |
| "Add a logo animation" | The interview offers ingredients like logo animation and punchlines. |
| "Review these frames" | Stills and contact sheets come back for sign-off. |
| "Render the final film" | A 240 fps master with motion blur, plus a muted loop, music version, WebM and poster. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/Rieranthony/product-film-skill/main/plugins/product-film/skills/product-film/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-film | Pass | Pass | Pass |

The single sampled listing is clean across all three scanners: 3 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 211 combined installs across 1 indexed listing; 435 GitHub stars; MIT; last pushed 2026-09-26. Counts drift over time.
- The skill runs the local toolchain (Node.js, Bun, uv) and does not work in the Claude chat apps.
- Remotion has its own license: free for individuals and small teams, with a company license for larger organizations.
- You must supply music you have the rights to use.

## Related

- [Huashu Motion - Launch Film Production Setup](/hermes/skills/catalog/huashu-motion-setup)
- [Higgsfield Skills - AI Film Production Setup](/hermes/skills/catalog/mojomast-open-higgsfield-skills-setup)
- [Create Promo Video - Remotion Skill Setup](/hermes/skills/catalog/alentodorov-create-promo-video-setup)
- [E-Commerce Video Skills - Product Video Setup](/hermes/skills/catalog/iart-ai-ecommerce-video-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Commit videos/BRAND.md so the brand kit wins over skill defaults on every run.
- Use the interview's optional ingredients to add logo animation or punchlines without overbuilding.
- Check the Remotion license for your company size before shipping commercially.
- Review the half-res draft before the final render to save render time.
- Keep the verified render script's checks (color, duration, seamless loop) as the acceptance gate.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
