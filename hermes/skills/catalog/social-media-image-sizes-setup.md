---
title: "Social Media Image Sizes - Check and Resize Setup"
description: "branding5/social-media-image-sizes: 1.9K combined installs across 1 indexed listing; check and resize images against 60+ platform specs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/social-media-image-sizes-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "image", "resize"]
---

# Social Media Image Sizes - Setup Guide

**Source:** [branding5/social-media-image-sizes](https://www.skills.sh/branding5/social-media-image-sizes) via skills.sh - 1.9K combined installs across 1 indexed listing; first seen December 9, 2026 (Dec 9 morning sweep)

**GitHub:** [branding5/social-media-image-sizes](https://github.com/branding5/social-media-image-sizes), 7 stars, MIT license, branch main, last pushed 2026-04-30, not archived. The SKILL.md sits at the repo root, with references/ holding one file per platform, scripts/ (check.js, resize.js, platform-data.js), assets/ screenshots, and a nested social-media-image-sizes/SKILL.md.

**Category:** Checking and resizing images against social media platform specs.

**Quality Tier:** 🟢 Green. 3 Pass, 0 Warn, 0 Fail across 1 sampled skill; the single listing passes all three auditors.

social-media-image-sizes is a free, open-source Branding5 skill that checks and resizes images for every major social platform. It validates dimensions against 60+ specs across Instagram, Facebook, X (Twitter), LinkedIn, TikTok, YouTube, Pinterest, Snapchat and Threads, returns a ranked match list with exact resize commands, and exports correctly-sized copies through sharp.

It is a single listing with 1,903 installs. Run check.js against any image to get a ranked list of matching specs and the precise resize command, then run resize.js to write a correctly-sized export for a named spec such as "Instagram Profile Photo".

## Installation

```bash
npx skills add Branding5/social-media-image-sizes
```

Install globally so it is available in every project:

```bash
npx skills add Branding5/social-media-image-sizes -g
```

The skill runs on Node scripts: check.js validates an image against platform specs and resize.js exports a corrected copy.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| social-media-image-sizes | 1,903 | Validate image dimensions against platform specs and export correctly-sized copies via check.js and resize.js. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

When an agent preps social assets, it usually guesses at dimensions or round-trips to a browser search for each platform. This skill inlines the answer: a ranked match list against 60+ specs across nine platforms, with exact resize commands instead of raw pixel values to remember. For an agent that must ship correct Facebook ads, Instagram posts or YouTube thumbnails without a designer in the loop, check.js turns a vague question into a deterministic validation, and resize.js turns a validated match into a correctly-sized file. The references/ layout, one file per platform, also makes it trivial for an agent to read the exact spec for a single platform rather than parsing one large table.

## Usage

| You say | What happens |
|---|---|
| Is this image the right size for Instagram? | check.js validates the image against Instagram specs and returns a ranked match list. |
| Resize this photo for a LinkedIn banner | resize.js exports a correctly-sized copy for the LinkedIn banner spec. |
| What size should my YouTube thumbnail be? | The skill reports the YouTube thumbnail spec from its platform reference data. |
| Prep these assets for Facebook ads | The skill checks each asset against Facebook ad specs and resizes the ones that do not fit. |
| Check if my image fits the TikTok spec | check.js validates against TikTok specs and reports the nearest matches with resize commands. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/branding5/social-media-image-sizes/main/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/branding5/social-media-image-sizes
```

The SKILL.md and the skills.sh source page both resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| social-media-image-sizes | Pass | Pass | Pass |

The single sampled listing passes all three auditors. 1 of 1 listings sampled. The resize path uses sharp, which carries its own license terms.

## Limitations

- Snapshot data, verified 2026-12-09: 1,903 combined installs across 1 indexed listing; 7 GitHub stars; MIT license; last pushed 2026-04-30. Counts drift over time.
- The platform specs are a snapshot; if a platform updates its sizes, the references files and platform-data.js must be updated by hand.
- The skill checks and resizes static images only; it does not compose video or animated formats.
- It is a young single-listing repo with 7 stars and a small contributor surface.

## Related

- [Resend Design Skills - Brand Identity Assets Setup](/hermes/skills/catalog/resend-design-skills-setup)
- [Qiaomu Mondo Poster Design - Poster Generation Setup](/hermes/skills/catalog/joeseesun-qiaomu-mondo-poster-design-setup)
- [Schwepps Skills - SEO, LinkedIn and Music](/hermes/skills/catalog/schwepps-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run check.js first on every image; it lists the nearest specs with exact resize commands before you export anything.
- Install with -g so the skill is reachable from every project directory.
- Pass a named spec such as "Instagram Profile Photo" to resize.js rather than remembering pixel dimensions.
- If a platform changes a size, open an issue or PR against the relevant references file or scripts/platform-data.js.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
