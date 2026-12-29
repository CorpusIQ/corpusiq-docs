---
title: "Baoyu Skills - Image, Slide and Infographic Suite Setup"
description: "xy121718/baoyu-skills: 1.6K combined installs across 9 listings; image, slide deck, comic, infographic and cover generation skills for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xy121718-baoyu-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "slide deck", "infographic", "xiaohongshu"]
---

# Baoyu Skills - Setup Guide

**Source:** [xy121718/baoyu-skills](https://www.skills.sh/xy121718/baoyu-skills) via skills.sh - 1.6K combined installs across 9 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 105 stars, no LICENSE file, `main` branch, last pushed 2026-03-02, skills in `skills/<skill>/SKILL.md` plus `release-skills` under `.claude/skills/`, 361 files.
**Category:** AI image and visual generation (slide decks, infographics, comics, cover images, Xiaohongshu posts, article illustrations)
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 22 Pass, 4 Warn, 1 Fail.

xy121718/baoyu-skills is a collection of image and visual generation skills for Claude Code, shared by Baoyu for daily work efficiency. The indexed listings generate slide decks, infographics, comics, cover images, Xiaohongshu (Little Red Book) image series and article illustrations, plus a release workflow skill.

Each skill pairs a two-dimensional style and layout system (Style x Layout for XHS images, Type x Style for article illustrations, art style x tone for comics) with per-style reference files and screenshots, so an agent produces publication-ready images instead of generic generations. Slide decks auto-merge into PPTX and PDF after generation.

## Installation

Install with the skills CLI:

```bash
npx skills add XY121718/baoyu-skills
```

Register as a Claude Code plugin marketplace, then install a plugin by name:

```bash
/plugin marketplace add XY121718/baoyu-skills
/plugin install content-skills@baoyu-skills
/plugin install ai-generation-skills@baoyu-skills
/plugin install utility-skills@baoyu-skills
```

The README also supports installing through Claude Code's Browse UI, or by asking the agent directly. Prerequisites are Node.js and the ability to run `npx bun`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| baoyu-slide-deck | 205 | Generate slide deck images from content, then merge slides into PPTX and PDF. |
| baoyu-xhs-images | 196 | Generate Xiaohongshu (Little Red Book) infographic series with style and layout options. |
| baoyu-image-gen | 183 | Generate images via OpenAI, Google, DashScope and Replicate APIs with reference images. |
| baoyu-comic | 183 | Create educational comics with art style and tone presets, panel layouts and PDF merge. |
| baoyu-infographic | 177 | Generate infographics across 21 layout types and 20 visual styles. |
| baoyu-danger-gemini-web | 176 | Generate text and images through a reverse-engineered Gemini Web API. |
| baoyu-cover-image | 175 | Generate article cover images across a five-dimension type, palette, rendering and mood system. |
| baoyu-article-illustrator | 175 | Analyze article structure and generate illustrations with a Type x Style approach. |
| release-skills | 128 | Run a universal release workflow that auto-detects version files and changelogs. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Visual content is the highest-effort, highest-variance part of a publishing workflow: an agent can generate a plausible but wrong image a hundred times before landing one that fits. This suite turns that into a controlled process, with explicit style and layout dimensions the agent selects from instead of free-handing.

The two-dimensional systems matter for consistency. A Hermes agent producing a series of Xiaohongshu posts, or a slide deck from one article, keeps a single chosen style and layout across every image, so the result reads as a set rather than a pile of unrelated generations.

For builders, the split is useful: content skills (xhs-images, infographic, cover-image, slide-deck, comic, article-illustrator) handle the output, while the generation backends (image-gen, danger-gemini-web) supply the pixels, so you can swap providers by changing keys without touching the content logic.

## Usage

| You say | What happens |
|---|---|
| "Make a slide deck from this article" | Loads baoyu-slide-deck, builds an outline, generates slide images and merges them into PPTX and PDF. |
| "Turn this post into Xiaohongshu images" | Loads baoyu-xhs-images and breaks the content into 1-10 style-matched infographic images. |
| "Create a knowledge comic about this topic" | Loads baoyu-comic and generates panels with a chosen art style, tone and layout. |
| "Generate a cover image for my article" | Loads baoyu-cover-image and applies the five-dimension type, palette, rendering and mood system. |
| "Illustrate this article for me" | Loads baoyu-article-illustrator and places illustrations where the article needs them. |
| "Generate an image with a specific provider" | Loads baoyu-image-gen and renders through OpenAI, Google, DashScope or Replicate. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xy121718/baoyu-skills/main/skills/baoyu-slide-deck/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/xy121718/baoyu-skills/main/.claude/skills/release-skills/SKILL.md | head -8
```

After installing, confirm each skill is present in the agent's skills directory and read its SKILL.md frontmatter for trigger phrases.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| baoyu-slide-deck | Pass | Pass | Pass |
| baoyu-xhs-images | Pass | Pass | Pass |
| baoyu-image-gen | Fail | Warn | Pass |
| baoyu-comic | Pass | Pass | Warn |
| baoyu-infographic | Pass | Pass | Pass |
| baoyu-danger-gemini-web | Warn | Warn | Pass |
| baoyu-cover-image | Pass | Pass | Pass |
| baoyu-article-illustrator | Pass | Pass | Pass |
| release-skills | Pass | Pass | Pass |

All 9 indexed listings are sampled, with 22 Pass, 4 Warn and 1 Fail across the three scanners. The single Fail lands on baoyu-image-gen (Gen Agent Trust Hub). baoyu-danger-gemini-web uses a reverse-engineered Gemini Web API with browser cookies and is flagged at your own risk in the README, which matches its Warn cells on the Gen Agent Trust Hub and Socket scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 1,598 combined installs across 9 indexed listings; 105 GitHub stars; no LICENSE file; last pushed 2026-03-02. Counts drift over time.
- The repository has no LICENSE file, although the README's License section states MIT; treat licensing as unclear until a file lands.
- Generation skills need provider keys (OPENAI_API_KEY, GOOGLE_API_KEY or DASHSCOPE_API_KEY); baoyu-danger-gemini-web uses an unofficial, cookie-based Gemini Web API.
- release-skills lives under `.claude/skills/` rather than the `skills/` directory the other eight use.
- Install commands use the `XY121718` casing while the skills.sh source and URL use lowercase `xy121718`; the README also references `JimLiu/baoyu-skills` in one install example.

## Related

- [Baoyu Skills - Content Generation & Publishing Suite Setup](/hermes/skills/catalog/baoyu-skills-setup)
- [Baoyu Design - Local Artifact Editors for Agents](/hermes/skills/catalog/baoyu-design-setup)
- [Guizang PPT Skill - Editorial HTML Slide Decks](/hermes/skills/catalog/guizang-ppt-skill-setup)
- [Open Slide - Agent Slide Framework Setup](/hermes/skills/catalog/open-slide-open-slide-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick a style and layout up front, then let the skill hold it across every image in the series.
- Generate an outline or previews first, then images, to avoid paying for a full deck you will redo.
- Keep provider keys in `.baoyu-skills/.env` rather than shell history; the suite loads project and user level env files.
- Treat baoyu-danger-gemini-web as experimental and keep it off production flows that need a stable API.
- Customize a skill's defaults with an EXTEND.md file to pin your brand colors and presets.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
