---
title: "Article2Media - Article and Video to Visual Skills Setup"
description: "threerocks/article2media: 1.0K combined installs across 11 listings; turns articles and videos into Chinese knowledge cards, long images and posts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/threerocks-article2media-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "content repurposing", "knowledge cards", "long image", "video to text"]
---

# Article2Media - Setup Guide

**Source:** [threerocks/article2media](https://www.skills.sh/threerocks/article2media) via skills.sh - 1.0K combined installs across 11 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 742 stars, MIT license, `main` branch, last pushed 2026-12-23, a `.claude-plugin/` manifest plus one skill per `skills/<name>/SKILL.md` with a shared `engine/`, 168 files.
**Category:** Article and video to visual content (knowledge cards, long images, X posts, WeChat layout, translation)
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 18 Pass, 14 Warn, 1 Fail.

article2media is an open-source Claude Code and Codex skill set that turns one article or video into Chinese knowledge images people save and share. Given a link or file, it produces knowledge cards, a 1080-wide phone long image, an X split-screen long image, a WeChat layout, a narrated vertical video or a full translation. Inputs span X posts and threads, web pages, WeChat articles, Markdown, and videos from Douyin, YouTube, Bilibili or local media.

The pipeline chains five skills that can also run alone: fetch, transcript, rewrite, long image and knowledge cards. Rendering is zero npm dependencies (Node.js 22 and Chrome), with automated acceptance checks that fail on text overflow, missing fonts or mismatched quotes. Version 3.0 removed six skills that remain available in the v2.5.0 tag, which is why skills.sh still indexes 11 listings while the current tree carries fewer.

## Installation

Install as a Claude Code plugin (recommended):

```bash
claude plugin marketplace add threerocks/article2media
claude plugin install article2media@article2media
```

Or with the skills CLI, for both Claude Code and Codex:

```bash
npx skills add threerocks/article2media -g -a claude-code -a codex -y
```

Or manually:

```bash
git clone --depth 1 https://github.com/threerocks/article2media.git ~/code/article2media
rsync -a ~/code/article2media/skills/ ~/.claude/skills/
rsync -a ~/code/article2media/skills/ ~/.agents/skills/
```

Rendering needs Node.js 22 or newer and Chrome or Chromium. Video transcripts benefit from ffmpeg and yt-dlp, and AI illustration needs a Codex CLI or an OpenAI or Gemini paid key. Run `bash scripts/install.sh` in the repo for a dependency report.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| article2media | 98 | Entry point that turns an article or video into long images, X posts and knowledge cards, chaining the other skills. |
| image-cards | 91 | Fixed-ratio image card sets (3:4, 4:5, 1:1, 9:16) with cover and post copy; the v2.5.0 predecessor of knowledge-cards. |
| article-rewrite | 91 | Restructure an article into a content.json of claims, sections, titles, quotes and figures for visual output. |
| long-image | 89 | Render content.json into a 1080-wide phone long image, an X split-screen version or a numbered illustrated manual. |
| wechat-layout | 88 | Lay out a Markdown article as paste-ready WeChat graphics with inline styles and the theme palette. |
| video-transcript | 88 | Turn a video into a timestamped transcript article from Douyin, YouTube, Bilibili or local files. |
| article-fetch | 88 | Fetch an article, X post or thread, web page or WeChat article into clean Markdown with front matter. |
| article-comic | 85 | Render an article's mechanism as black-and-white comic panels and RED 3:4 cards. |
| logic-whiteboard | 84 | Lay out an article's reasoning as a vertical argument map, one step per claim. |
| explainer-video | 84 | Produce a 1080x1920 narrated vertical video from an article, with scripted shots and captions. |
| article-translate | 84 | Translate a foreign article in full into Chinese, block by block, with a structure check. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Repurposing one article into many formats is repetitive, layout-heavy work that agents do badly without exact rules: safe margins, card ratios, split points, quote checking. This suite encodes those rules, so a Hermes agent turns a link into publish-ready Chinese visuals instead of producing a wall of text.

The separation of content from style matters for builders: the agent writes content.json once, then re-renders it in any of the themes without rewriting. Automated acceptance checks close the loop by failing on text overflow, overlapping elements, missing fonts or quotes that do not match the source, which catches the failures humans only notice after posting.

For local operation, the suite runs on Node.js and Chrome with no npm dependencies, and the knowledge-card fonts ship in the package. Video sources are transcribed from manual subtitles, platform auto-captions or local Whisper, so a video link becomes text before any visual step.

## Usage

| You say | What happens |
|---|---|
| "Turn this article into knowledge cards" | The pipeline fetches, rewrites and renders classroom-note style cards with a cover and post copy. |
| "Make a phone long image of this post" | long-image renders the rewrite into a 1080-wide long image in a chosen theme. |
| "Make an X long image from this thread" | long-image cuts the pages into X-safe split screens so X never downsizes them. |
| "Turn this Bilibili video into a post" | video-transcript extracts a transcript, then the pipeline builds the visual output. |
| "Translate this English article for RED" | article-translate produces a full Chinese translation, checked block by block. |
| "Lay this out for WeChat" | wechat-layout produces paste-ready inline-styled WeChat graphics. |

## Verification

Confirm the entry skill and one render skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/threerocks/article2media/main/skills/article2media/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/threerocks/article2media/main/skills/long-image/SKILL.md | head -8
```

The six skills removed in 3.0 still live in the v2.5.0 tag; confirm one to see where they went:

```bash
curl -fsSL https://raw.githubusercontent.com/threerocks/article2media/v2.5.0/skills/wechat-layout/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| article2media | Pass | Pass | Fail |
| image-cards | Pass | Pass | Warn |
| article-rewrite | Pass | Pass | Warn |
| long-image | Warn | Pass | Warn |
| wechat-layout | Pass | Pass | Warn |
| video-transcript | Pass | Pass | Warn |
| article-fetch | Pass | Pass | Warn |
| article-comic | Warn | Pass | Warn |
| logic-whiteboard | Warn | Pass | Warn |
| explainer-video | Pass | Pass | Warn |
| article-translate | Warn | Pass | Warn |

The sample covers 11 of 11 indexed listings with 18 Pass, 14 Warn and 1 Fail. The single Fail is article2media on Snyk; the Warn cells are mostly Snyk warnings plus Gen Agent Trust Hub Warns on long-image, article-comic, logic-whiteboard and article-translate. Socket is clean across all 11. Check the Snyk page for article2media before using the entry skill in production.

## Limitations

- Snapshot data, verified 2026-12-25: 970 combined installs across 11 indexed listings; 742 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- Six indexed listings (image-cards, wechat-layout, article-comic, logic-whiteboard, explainer-video, article-translate) were removed in 3.0 and now live only in the v2.5.0 tag; their install counts are historical.
- knowledge-cards, the 3.0 replacement for image-cards, is in the current tree but not separately indexed, so the index understates the present skill set.
- Rendering needs Node.js 22 or newer and Chrome or Chromium; video transcripts benefit from ffmpeg and yt-dlp.
- The skill descriptions and primary docs are written in Chinese; the README carries an English section but the source of truth for wording is Chinese.

## Related

- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Canghe Skills - AI Content Generation Suite Setup](/hermes/skills/catalog/canghe-skills-setup)
- [Jianshuo Claude Skills - Video Production Suite Setup](/hermes/skills/catalog/jianshuo-claude-skills-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as the Claude Code plugin for the smoothest path; the skills CLI path covers both Claude Code and Codex.
- Ask for the output form (knowledge card, long image, X long image) and let the agent pick the skill chain.
- Review the flow diagrams Claude summarizes before publishing; the scripts check quoted passages, not the agent's own summaries.
- Keep the six v2.5.0-only skills out of fresh installs; knowledge-cards supersedes image-cards in 3.0.
- Run `bash scripts/install.sh` in the repo to get a dependency report before installing piecemeal.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
