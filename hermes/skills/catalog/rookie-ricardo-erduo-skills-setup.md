---
title: "Erduo Skills - News, Translation and Diagram Agents Setup"
description: "rookie-ricardo/erduo-skills: 3.1K combined installs across 7 listings; agent skills for news digests, translation, transcripts, markdown and diagrams."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rookie-ricardo-erduo-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "translation", "rss", "diagrams"]
---

# Erduo Skills - Setup Guide

**Source:** [rookie-ricardo/erduo-skills](https://www.skills.sh/rookie-ricardo/erduo-skills) via skills.sh - 3.1K combined installs across 7 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 941 stars, MIT license, `main` branch, last pushed 2026-11-28, 7 skills at `skills/<name>/SKILL.md` plus one worker agent (47 files).
**Category:** Content processing / translation / news digests
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 14 Pass, 7 Warn, 0 Fail.

Erduo Skills (erduo-skills) is a Chinese-language AI agent skill library whose primary README is written in Chinese, with an English README_EN.md alongside. It bundles seven composable skills covering news digests, RSS curation, transcript polishing, four-step translation, URL-to-Markdown conversion, Anthropic-style diagrams and Gemini watermark removal.

Each skill is a self-contained workflow unit, and the README documents a Master-Worker architecture for the news report: a master agent schedules and decides while sub-agents fetch in parallel, including a headless browser worker for JavaScript-rendered pages. The skills run as agent skills, and several also work as standalone CLIs.

## Installation

Install the whole library, or a single skill:

```bash
npx skills add rookie-ricardo/erduo-skills
npx skills add rookie-ricardo/erduo-skills --skill daily-news-report
```

The repo also registers as a Claude Code plugin marketplace: add it with `/plugin marketplace add rookie-ricardo/erduo-skills`, then install a bundle such as `/plugin install research-workflows@erduo-skills` (ak-rss-digest, daily-news-report), `writing-workflows@erduo-skills` (transcript-polisher, translate-polisher, web-to-markdown) or `image-tools@erduo-skills` (anthropic-style-diagram, gemini-watermark-remover).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gemini-watermark-remover | 1,720 | Remove the Gemini AI watermark from images with reverse alpha blending (CLI, Python/Pillow). |
| ak-rss-digest | 396 | Curate a Chinese reading digest from a fixed RSS bundle, scored on a 10-point scale. |
| daily-news-report | 337 | Fetch preset URLs, filter high-quality tech items and generate a daily Markdown report. |
| web-to-markdown | 252 | Convert URLs to clean Markdown with source-aware routing (r.jina.ai, defuddle.md, browser extraction). |
| translate-polisher | 201 | Four-step Chinese/English and Chinese/Japanese translation with glossary and style presets. |
| transcript-polisher | 182 | Polish voice transcripts (interviews, podcasts, meetings) into readable articles. |
| anthropic-style-diagram | 25 | Draw Anthropic/Claude-style architecture and flow diagrams as SVG, then render to PNG. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

The translation and transcript skills show a production pattern worth copying: a strict multi-step workflow (analyze, draft, review, finalize), explicit source and target language support, glossary merging, and a rule that refuses to summarize transcripts in place of polishing them. That refusal is the kind of constraint that keeps agents honest.

The web-to-markdown skill encodes source-aware routing: r.jina.ai for general pages, defuddle.md for YouTube, and browser-impersonated extraction for WeChat, Zhihu and Feishu pages with a Mozilla Readability fallback chain. For any agent that reads pages, that deterministic routing beats a generic fetcher.

The news and RSS skills add scoring and dedup discipline (10-point scoring, URL and content-hash dedup, early stop at 20 high-quality items), which is the difference between a digest and a pile of links. The skills are bilingual, so English and Chinese users can share one library.

## Usage

| You say | What happens |
|---|---|
| "Generate today's report" | daily-news-report fetches preset sources and writes a Markdown report to NewsReport/. |
| "Translate this article to English" | translate-polisher runs the analyze, draft, review, finalize workflow with style presets. |
| "Polish this interview transcript into an article" | transcript-polisher removes filler, fixes homophones and re-groups paragraphs by meaning. |
| "Convert this URL to Markdown" | web-to-markdown routes by site type and returns cleaned Markdown. |
| "Draw an Anthropic-style architecture diagram" | anthropic-style-diagram renders an SVG and audits overflow, overlap and crossing lines. |
| "Remove the Gemini watermark from these images" | gemini-watermark-remover batch-processes images with reverse alpha blending. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rookie-ricardo/erduo-skills/main/skills/gemini-watermark-remover/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/rookie-ricardo/erduo-skills/main/skills/web-to-markdown/SKILL.md | head -12
```

After installing, confirm the skill folders are present under the agent skills directory, and read README_EN.md for the English walkthrough of each skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gemini-watermark-remover | Pass | Pass | Pass |
| ak-rss-digest | Pass | Pass | Warn |
| daily-news-report | Pass | Pass | Warn |
| web-to-markdown | Pass | Warn | Warn |
| translate-polisher | Pass | Pass | Warn |
| transcript-polisher | Pass | Pass | Warn |
| anthropic-style-diagram | Pass | Pass | Warn |

The sample covers all 7 indexed listings. Every skill passes the Gen Agent Trust Hub; web-to-markdown adds a Socket Warn, and six skills carry a Snyk Warn with only gemini-watermark-remover passing all three scanners. No Fails.

## Limitations

- Snapshot data, verified 2026-12-17: 3,113 combined installs across 7 indexed listings; 941 GitHub stars; MIT license; last pushed 2026-11-28. Counts drift over time.
- The primary README is written in Chinese; English users should read README_EN.md, which the repo provides.
- translate-polisher supports only Chinese/English and Chinese/Japanese pairs; it will not do English-to-Japanese directly.
- The news-report and RSS skills call external sources and a headless browser; results depend on network access and source availability.
- The gemini-watermark-remover targets a specific visible watermark and is a CLI script, not a general image editor.

## Related

- [Gemini Watermark Remover Skills - Setup Guide](/hermes/skills/catalog/gemini-watermark-remover-setup)
- [Blogwatcher - RSS/Atom Feed Monitoring for Hermes](/hermes/skills/catalog/blogwatcher-setup)
- [News Aggregator Skill - Multi-Source News Digest](/hermes/skills/catalog/news-aggregator-skill-setup)
- [Translate Book - Whole-Book Translation Setup](/hermes/skills/catalog/translate-book-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install per skill with the --skill flag instead of the whole library when you only need one workflow.
- Run npm install inside skills/web-to-markdown before using its CLI scripts.
- Render diagrams with --theme both to get light and dark versions in one run.
- Feed the transcript skill raw transcripts, not bullet points; it deliberately refuses to summarize.
- For URL inputs, translate-polisher fetches the page text first, so pass a URL only when you want the fetched body translated.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
