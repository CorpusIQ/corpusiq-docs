---
title: "Qiaomu Mondo Poster Design - Poster Generation Setup"
description: "joeseesun/qiaomu-mondo-poster-design: 1.5K combined installs across 1 indexed listing; one-sentence poster, book-cover and album-cover generation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/joeseesun-qiaomu-mondo-poster-design-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "poster design", "image generation", "mondo"]
---

# Qiaomu Mondo Poster Design - Setup Guide

**Source:** [joeseesun/qiaomu-mondo-poster-design](https://www.skills.sh/joeseesun/qiaomu-mondo-poster-design) via skills.sh - 1.5K combined installs across 1 indexed listing; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [joeseesun/qiaomu-mondo-poster-design](https://github.com/joeseesun/qiaomu-mondo-poster-design), 1,447 stars, MIT license, branch master (not main), last pushed 2026-03-19, not archived. The skill's SKILL.md sits at the repo root, with references/ (artist-styles.md, book-covers.md, composition-patterns.md, genre-templates.md), scripts/ (generate_mondo.py, generate_mondo_enhanced.py), a requirements.txt and an examples/ gallery.

**Category:** One-sentence poster, book-cover and album-cover generation in Mondo's screen-print aesthetic.

**Quality Tier:** 🟡 Yellow. 2 Pass, 1 Warn, 0 Fail across 1 sampled skill; a Snyk Warn on the single listing.

joeseesun/qiaomu-mondo-poster-design turns a one-sentence description into professional-grade posters, book covers, album covers and other designs in Mondo's alternative screen-print aesthetic. The user does not need Photoshop, colour theory or art-history knowledge: the AI picks the best style automatically from a library of 20 legendary poster designers, handles colour and composition, and adapts the aspect ratio to the target platform (21:9 WeChat covers, 3:4 Xiaohongshu images, 16:9 article images, 9:16 book and movie posters, 1:1 album covers).

The README is written in Chinese; the facts here are translated from it and from the English README.en.md. The skill is powered by Google Gemini 3 Pro Image through an AI Gateway API and supports prompt optimization, three-column style comparison and image-to-image conversion. It is a single listing with 1,503 installs.

## Installation

```bash
npx skills add joeseesun/qiaomu-mondo-poster-design
```

The skill also ships a command-line path. Requirements are Python 3.7+, the requests package (Pillow is optional, for comparison and image-to-image) and an AI Gateway API key exported as AI_GATEWAY_API_KEY:

```bash
pip install -r requirements.txt
python3 ~/.claude/skills/qiaomu-mondo-poster-design/scripts/generate_mondo_enhanced.py "Blade Runner" movie --ai-enhance
python3 ~/.claude/skills/qiaomu-mondo-poster-design/scripts/generate_mondo_enhanced.py "Akira" movie --compare kilian-eng,saul-bass,jock
python3 ~/.claude/skills/qiaomu-mondo-poster-design/scripts/generate_mondo_enhanced.py --list-styles
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| qiaomu-mondo-poster-design | 1,503 | One-sentence poster, book-cover and album-cover generation in legendary designer styles with multi-platform aspect ratios. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Poster and cover generation is a strong use case for agent skills because the domain knowledge is compact and codifiable: a library of legendary designer styles, genre templates and composition patterns all ship as reference files the agent reads before prompting the image model. The skill maps the target platform to an aspect ratio (21:9 WeChat covers, 3:4 Xiaohongshu images, 1:1 album covers, 9:16 book and movie posters), so a natural-language request resolves to a concrete, reproducible render. The command-line entry point exposes style selection, colour palettes, three-column comparison and image-to-image as plain flags, which makes the whole pipeline scriptable and auditable. The main operational dependency is an AI Gateway API key and the Gemini image model, so each generation has cost and latency. Because the README is in Chinese, an English-reading agent benefits from this guide's translation of the install and usage facts.

## Usage

| You say | What happens |
|---|---|
| Create a Mondo poster for Blade Runner, compare styles | The skill generates a poster and can render three styles side by side for comparison. |
| Design a 1984 book cover in Saul Bass style | It applies the named designer's style to a book-cover prompt. |
| Generate a jazz festival poster with vibrant colors | It produces a poster with a user-specified colour palette. |
| Make a WeChat cover for my article at 21:9 | It maps the request to the 21:9 aspect ratio. |
| Convert this photo to Mondo style | Image-to-image transforms an existing image into the Mondo aesthetic. |
| List the available styles | generate_mondo_enhanced.py --list-styles prints all the styles. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/joeseesun/qiaomu-mondo-poster-design/master/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/joeseesun/qiaomu-mondo-poster-design/master/README.en.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/joeseesun/qiaomu-mondo-poster-design
```

The SKILL.md, the README.en.md and the skills.sh source page all resolve (all three paths return 200). The raw URLs use the master branch, not main.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| qiaomu-mondo-poster-design | Pass | Pass | Warn |

The single sampled listing passes Gen Agent Trust Hub and Socket and carries a Snyk Warn. 1 of 1 listings sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 1,503 combined installs across 1 indexed listing; 1,447 GitHub stars; MIT license; last pushed 2026-03-19. Counts drift over time.
- The repository's default branch is master, not main; every raw URL and clone command must use master.
- The README and skill description are written in Chinese; this guide translates the facts but does not reproduce the Chinese text.
- Image generation requires an AI Gateway API key (AI_GATEWAY_API_KEY) and is powered by Google Gemini 3 Pro Image.
- The repo's own docs disagree on the style count: the English README lists 20 legendary artists, while the SKILL.md frontmatter cites 33+; this guide follows the repository description (20 legendary poster designers).
- The last push (2026-03-19) predates the December 8, 2026 snapshot by several months; verify the scripts still run against the current API.

## Related

- [IP as Logo - Mascot Logo Design Skill Setup](/hermes/skills/catalog/ip-as-logo-setup)
- [Xiaohei Illustrations - Chinese Article Image Skill Setup](/hermes/skills/catalog/xiaohei-illustrations-setup)
- [GZH Design - WeChat Article Layout Skill Setup](/hermes/skills/catalog/gzh-design-skill-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use --ai-enhance to let the AI refine your prompt while keeping the core idea.
- Use --compare saul-bass,olly-moss,kilian-eng to render three styles side by side before committing.
- Use --colors "orange, purple, yellow" to pin a palette instead of letting the AI choose.
- Remember the default branch is master when cloning or fetching raw files.
- Keep the AI_GATEWAY_API_KEY out of the repo; export it in the shell where the script runs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
