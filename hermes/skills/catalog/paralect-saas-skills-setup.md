---
title: "Paralect SaaS Skills - B2B SaaS Marketing Suite Setup"
description: "paralect/saas-skills: 0.5K combined installs across 16 listings; agent skills for landing pages, dashboards, logos, share cards and demo videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/paralect-saas-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "saas", "landing page", "og image", "product demo"]
---

# Paralect SaaS Skills - Setup Guide

**Source:** [paralect/saas-skills](https://www.skills.sh/paralect/saas-skills) via skills.sh - 0.5K combined installs across 16 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 8 stars, MIT license, `main` branch, last pushed 2026-11-19, one folder per skill under skills/ with references and helper scripts, 78 files.
**Category:** B2B SaaS launch and marketing assets (landing pages, dashboards, logos, share cards, demo videos and blog images)
**Quality Tier:** 🟠 Orange. 16 of 16 sampled skills, 3 scanners each: 40 Pass, 5 Warn, 3 Fail.

paralect/saas-skills is a set of agent skills for shipping B2B SaaS marketing and launch assets: landing pages, dashboards, logos, share cards, demo videos, blog images and changelogs. Each skill renders into the current project and writes its output to `out/<skill-name>/` unless asked otherwise.

The suite is design-and-launch oriented: it deslopifies AI-looking UI, generates bento grids and dashboards, records product demos and scroll videos, and produces Open Graph images in static, animated and live variants. A few skills need Node (Playwright installs into each skill's own folder) and ffmpeg, and saas-logo needs an OpenRouter API key.

## Installation

Install every skill with the skills CLI, or one skill by name:

```bash
npx skills add paralect/saas-skills
```

One skill:

```bash
npx skills add paralect/saas-skills --skill og-image
```

All of them, for every project:

```bash
npx skills add paralect/saas-skills --all --global
```

The README lists per-skill needs: Node (with Playwright self-installing into the skill folder), ffmpeg for the video and reel skills, an OpenRouter API key for saas-logo, and `gh auth login` or a `GH_TOKEN` for pulse-repo-stats.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-demo | 169 | Record a polished ScreenStudio-style demo of the running app with a drawn cursor, encoded to a square MP4. |
| deslopify-ui | 163 | Find and fix the 21 patterns that make a page look AI-generated, in your own code, colors and fonts. |
| saas-dashboard | 25 | Generate a single self-contained HTML dashboard that looks like a real shipped B2B product. |
| website-scroll | 16 | Record a top-to-bottom scroll of any web page as a short MP4, with popups out of the way. |
| landing-page | 16 | Generate a polished hero landing page as one self-contained HTML file with a working product demo. |
| saas-logo | 14 | Generate a flat geometric logo mark in the manner of Notion, Linear and Vercel, cut into transparent PNGs. |
| og-image | 14 | Generate an Open Graph share image from the product's real interface, wired into the page meta tags. |
| narrated-feature-video | 14 | Record a 25 to 60 second video of each new feature with a calm voiceover saying what each step does. |
| bento-features | 14 | Generate an HTML bento grid where every cell is a working UI mockup of one product feature. |
| pulse-repo-stats | 11 | Build a one-file HTML dashboard of how a GitHub repo ships: release weeks, review wait and time to merge. |
| write-changelog | 10 | Write the next release note into the changelog from the commits since the last one, with a cover image. |
| website-screenshot-reel | 10 | Create a crisp animated GIF, MOV or MP4 slideshow of website hero sections from a list of URLs. |
| og-image-animated | 10 | Turn a share card into a few-second reveal as MP4 and GIF where the title and product animate in. |
| low-res-mockup | 9 | Generate a stripped-back HTML mockup of a screen with grey blocks and skeleton bars instead of copy. |
| article-image | 9 | Turn a paragraph or headline from a blog post into the one image that runs with it, in one of 8 house styles. |
| og-image-live | 8 | Make a five-second share video where the real product moves inside the card while the title stays put. |

All 16 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Launch collateral is repetitive and easy to make mediocre: the same hero layout, the same generic share card, the same demo nobody edited. This suite packages each asset type as a small, task-scoped skill a Hermes agent can pick per job, so output matches a real shipped product instead of a template. The deslopify-ui skill is a direct counter to the sameness that makes AI-generated marketing pages recognizable at a glance. Because output lands in a per-skill folder and several skills render from the product's own interface and data, the assets stay on-brand without a designer in the loop.

## Usage

| You say | What happens |
|---|---|
| "Make me a landing page for my product" | Loads landing-page and writes a self-contained hero HTML with a working demo. |
| "Deslopify this dashboard" | Loads deslopify-ui and fixes the 21 AI-generated patterns in your own code. |
| "Record a demo of the app for X" | Loads product-demo and records a ScreenStudio-style clip with a drawn cursor. |
| "Make a share card for this launch" | Loads og-image and builds the Open Graph image from the real interface. |
| "Write the changelog for this release" | Loads write-changelog and drafts the note from the commits since the last one. |
| "Show me how this repo ships" | Loads pulse-repo-stats and builds a one-file engineering dashboard. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/paralect/saas-skills/main/skills/og-image/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/paralect/saas-skills/main/skills/product-demo/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-demo | Pass | Pass | Pass |
| deslopify-ui | Pass | Pass | Warn |
| saas-dashboard | Pass | Pass | Pass |
| website-scroll | Pass | Pass | Fail |
| landing-page | Pass | Pass | Pass |
| saas-logo | Pass | Pass | Pass |
| og-image | Pass | Pass | Pass |
| narrated-feature-video | Pass | Warn | Fail |
| bento-features | Pass | Pass | Pass |
| pulse-repo-stats | Pass | Pass | Warn |
| write-changelog | Warn | Pass | Warn |
| website-screenshot-reel | Pass | Pass | Fail |
| og-image-animated | Pass | Pass | Pass |
| low-res-mockup | Pass | Pass | Pass |
| article-image | Pass | Pass | Pass |
| og-image-live | Pass | Pass | Pass |

The sample covers all 16 indexed listings, with 40 Pass, 5 Warn and 3 Fail across the three scanners. All three Fail cells sit on the Snyk scanner, for website-scroll, narrated-feature-video and website-screenshot-reel.

## Limitations

- Snapshot data, verified 2026-12-28: 512 combined installs across 16 indexed listings; 8 GitHub stars; MIT; last pushed 2026-11-19. Counts drift over time.
- Three listings carry a Snyk Fail (website-scroll, narrated-feature-video and website-screenshot-reel); review them before production use.
- Several skills need Node and ffmpeg, and Playwright installs into each skill's own folder on first run.
- saas-logo needs an OpenRouter API key plus Python 3 with Pillow and NumPy.
- Output goes to out/<skill-name>/ in the current project unless you ask for another place.

## Related

- [SaaS Builder Skills - End to End SaaS Lifecycle Setup](/hermes/skills/catalog/martinolivero-saas-builder-setup)
- [Claude Code Startup Skills - Build and Run SaaS Setup](/hermes/skills/catalog/rameerez-claude-code-startup-skills-setup)
- [Solo Founder Skills - Bootstrapped SaaS Setup](/hermes/skills/catalog/whawkinsiv-solo-founder-skills-setup)
- [Founder Skills - B2B SaaS Go-to-Market Setup](/hermes/skills/catalog/firatcand-founder-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>` so the agent's skill list stays short.
- Let Playwright install its own Chromium into the skill folder rather than pre-installing it globally.
- Approve the static share card before spending a render on the animated or live variant.
- Point output at a shared directory for multi-skill jobs so assets do not scatter.
- Re-check the Snyk verdicts for the video and reel skills before shipping production assets.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
