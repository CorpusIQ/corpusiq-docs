---
title: "Notra Skills - Brand Logos and Satori Setup"
description: "usenotra/skills: 0.8K combined installs across 3 listings; brand logo lookup, Satori OG image markup and marketing image prompts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/usenotra-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "brand assets", "og images", "satori"]
---

# Notra Skills - Setup Guide

**Source:** [usenotra/skills](https://www.skills.sh/usenotra/skills) via skills.sh - 0.8K combined installs across 3 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 7 stars, MIT license, `main` branch, last pushed 2026-09-09, skills under `skills/` with a `.agents/skills/skill-creator/` helper alongside.
**Category:** Brand logos, OG images and marketing image prompts
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 7 Pass, 2 Warn, 0 Fail.

`usenotra/skills` is a small collection of agent skills used by Notra. The three indexed skills cover brand logo assets, Satori-based Open Graph image markup, and marketing image prompts, so the suite spans the visual assets an agent most often needs for landing pages, social cards, and paid creatives.

The repo also carries a `.agents/skills/skill-creator/` helper, a meta-tool for authoring and evaluating skills that is not part of the indexed three.

## Installation

The README documents a whole-repo install through the Skills CLI:

```bash
npx skills add usenotra/skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| brand-logos | 304 | Fetch official brand and product logos (Stripe, GitHub, Notion, AWS, Figma, and more) as clean SVGs from SVGL (svgl.app), as saved .svg files, inline markup, or installed React components. |
| satori | 284 | Expert guidance for Satori, the library that converts JSX/HTML and CSS into SVG, the engine behind dynamic Open Graph images and social cards. |
| marketing-image-generation | 233 | Generate marketing images, ad creatives, launch visuals, social cards, blog headers, and campaign assets from prompts. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Brand logos, OG images, and marketing assets are the three visual tasks an agent hits most often when shipping a page or a launch. This suite covers all three with small, single-purpose skills.

brand-logos solves the recurring problem of where to get an official vector logo: it goes to SVGL (svgl.app) rather than hand-writing markup or grabbing random files. satori encodes the sharp edges of a library whose CSS support is narrower than normal HTML, so an agent stops guessing why an OG image renders wrong. marketing-image-generation turns a request into a usable image prompt, backed by a large set of HTML background and layout examples.

For builders, the whole repo installs with one command and each skill stays independently discoverable.

## Usage

| You say | What happens |
|---|---|
| "Add a Stripe logo to this pricing table" | brand-logos fetches the official SVG from SVGL and saves it, inlines the markup, or installs a React component. |
| "Replace this blurry logo with a vector" | brand-logos pulls a clean official SVG and can give light and dark variants. |
| "Write JSX for an Open Graph image" | satori guides JSX/HTML plus CSS that Satori actually supports so the image renders correctly. |
| "Fix my Satori error: Expected length unit" | satori diagnoses the CSS issue and corrects the markup. |
| "Write a prompt for a launch ad" | marketing-image-generation writes a prompt for a marketing or ad asset. |

## Verification

Probe the skills before installing. All three SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/usenotra/skills/main/skills/brand-logos/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/usenotra/skills/main/skills/satori/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/usenotra/skills/main/skills/marketing-image-generation/SKILL.md | head -12
```

Skills live under `skills/`; satori also carries a `references/css-support.md`, and marketing-image-generation bundles many example HTML files.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| brand-logos | Pass | Pass | Warn |
| satori | Pass | Pass | Warn |
| marketing-image-generation | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings. brand-logos and satori each carry a Snyk Warn verdict; marketing-image-generation is all Pass.

## Limitations

- Snapshot data, verified 2026-12-16: 821 combined installs across 3 indexed listings; 7 GitHub stars; MIT license; last pushed 2026-09-09. Counts drift over time.
- brand-logos depends on SVGL (svgl.app) as the external source of official logos, so catalog coverage and availability sit outside the skill's control.
- brand-logos and satori each carry a Snyk Warn verdict; re-check the security pages before production use.
- A small repo (7 stars) whose three skills are single-purpose rather than a broad framework.
- The `.agents/skills/skill-creator/` helper is a meta-tool for authoring skills, not a fourth indexed listing.

## Related

- [Tech Logos - Brand Logo Installer for shadcn/ui](/hermes/skills/catalog/tech-logos-setup)
- [Resend Design Skills - Brand Identity Assets Setup](/hermes/skills/catalog/resend-design-skills-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)
- [Social Media Image Sizes - Check and Resize Setup](/hermes/skills/catalog/social-media-image-sizes-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer brand-logos over hand-writing SVG markup whenever an official logo exists.
- Skip brand-logos for generic UI icons, illustrations, charts, or favicons derived from an existing logo.
- Reach for satori any time HTML/CSS is rendered to SVG or PNG, even when the user does not name Satori.
- Pair marketing-image-generation with the bundled HTML background and layout examples for faster drafts.
- Re-check the two Snyk Warn verdicts on the skills.sh security pages before relying on them in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
