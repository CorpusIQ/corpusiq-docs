---
title: "Wuchubuzai Expert Skills Hub - Setup Guide"
description: "wuchubuzai2018/expert-skills-hub: 2.9K combined installs across 19 listings; Chinese agent skills for image generation, article publishing and wikis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wuchubuzai2018-expert-skills-hub-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "wechat", "content publishing", "chinese"]
---

# Wuchubuzai Expert Skills Hub - Setup Guide

**Source:** [wuchubuzai2018/expert-skills-hub](https://www.skills.sh/wuchubuzai2018/expert-skills-hub) via skills.sh - 2.9K combined installs across 19 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 45 stars, no LICENSE file, `main` branch, last pushed 2026-12-24, one skill per `skills/<name>/SKILL.md` with scripts and references, 120 files.
**Category:** AI content and publishing (image generation, Chinese article search and publishing, project wikis, terminal-style PPT)
**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 37 Pass, 17 Warn, 3 Fail.

wuchubuzai2018/expert-skills-hub is a Chinese-language agent skills repository for software development and work-life tasks, published by the author of the WeChat account "Wu Chu Bu Zai de Ji Shu". The 19 indexed listings span image generation, Chinese article search and publishing, and documentation workflows.

The image generation skills target the APIYi domestic proxy for NanoBanana and GPT Image models, so they run without reaching external networks and bill per image or per token. The documentation skills generate a layered project knowledge directory, VitePress project wikis, EARS requirements, OKR writing, and a cyberpunk terminal-style HTML PPT.

## Installation

The README offers three install paths. Add the whole repository or a single skill by name:

```bash
npx skills add https://github.com/wuchubuzai2018/expert-skills-hub
npx skills add https://github.com/wuchubuzai2018/expert-skills-hub --skill wechat-article-search
```

You can also browse the listing at skills.sh (search for wuchubuzai2018) or download a skill folder manually and copy it into your own skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wechat-article-search | 1,664 | Search WeChat Official Account articles by keyword and return title, summary, publish time, source account and link. |
| toutiao-news-trends | 364 | Fetch Toutiao news hot lists across politics, finance, social, international, tech and entertainment, with heat values and links. |
| nano-banana-pro-image-gen | 122 | Generate or edit images with the NanoBananaPro model via a domestic API proxy, with 10 aspect ratios and 1K/2K/4K resolution. |
| apiyi-gpt-image-2-gen | 84 | Generate or edit images with the official GPT Image 2 model, with exact size and quality control including 4K, billed per token. |
| csdn-article-publish | 79 | Create, save drafts, update and publish CSDN blog articles, including Markdown to HTML. |
| juejin-article-trends | 76 | Fetch Juejin hot article leaderboards by category and their trends. |
| image-resizer | 70 | Resize and compress images by pixel dimensions, ratio or target file size, for batches and thumbnails. |
| apiyi-gpt-image-2-all-gen | 66 | Generate or edit images with the gpt-image-2-all model, with natural-language size control and per-image billing. |
| pdf-to-image-preview | 62 | Convert each PDF page to a PNG or JPG image at a chosen resolution. |
| baidu-milan-winter-olympics-2026 | 59 | Scrape 2026 Milan Winter Olympics medal standings, live news and schedules from Baidu Sports. |
| wechat-red-envelope-cover-designer | 51 | Design WeChat red envelope cover assets (cover, pendant, bubble, story) that pass platform review. |
| nano-banana-2-image-gen | 41 | Generate or edit images with the NanoBanana2 model, with 14 aspect ratios and 1K/2K/4K resolution. |
| project-knowledge-hierarchy | 35 | Initialize a four-layer project knowledge directory (project, tech, asset, raw) with YAML metadata and index files. |
| haizei-cyberpunk-terminal-ppt | 19 | Generate a cyberpunk terminal-console style web PPT as a single HTML file. |
| haizei-project-wiki-generator | 16 | Generate VitePress technical and business project wikis after planning a directory structure. |
| haizei-ears-requirements | 16 | Rewrite vague requirements into testable EARS specifications with trigger and acceptance conditions. |

The remaining 3 indexed listings range from 12 to 14 installs.

## Why This Matters for Hermes Agents

Chinese-platform content work is mostly text and image generation against WeChat, CSDN, Juejin and Toutiao, and each platform has its own publishing and formatting rules. This suite packages those rules as small skills, so a Hermes agent publishes to a Chinese platform with the correct format instead of guessing at it.

The image generation skills matter for cost control because they route through the APIYi domestic proxy and document per-image and per-token billing, with explicit size and quality controls. The documentation skills turn raw meeting notes and interviews into a structured project knowledge base and wiki, which is reusable across teams that write in Chinese.

## Usage

| You say | What happens |
|---|---|
| "Search WeChat articles about AI agents" | Loads wechat-article-search and returns title, summary, source account and link for each match. |
| "Make a red envelope cover for Spring Festival" | Loads wechat-red-envelope-cover-designer and generates the full asset set to platform spec. |
| "Publish this draft to my CSDN blog" | Loads csdn-article-publish and creates or updates the article, converting Markdown to HTML. |
| "Generate a product image at 4K" | Loads apiyi-gpt-image-2-gen and renders with explicit size and quality parameters. |
| "Set up a layered docs structure for my repo" | Loads project-knowledge-hierarchy and scaffolds the four-layer directory with metadata. |
| "Make a cyberpunk-style terminal slide deck" | Loads haizei-cyberpunk-terminal-ppt and emits a single-file HTML presentation. |
| "Turn these vague requirements into EARS specs" | Loads haizei-ears-requirements and rewrites them with trigger and acceptance conditions. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wuchubuzai2018/expert-skills-hub/main/skills/wechat-article-search/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/wuchubuzai2018/expert-skills-hub/main/skills/project-knowledge-hierarchy/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wechat-article-search | Pass | Pass | Warn |
| toutiao-news-trends | Pass | Pass | Warn |
| nano-banana-pro-image-gen | Pass | Warn | Warn |
| apiyi-gpt-image-2-gen | Pass | Warn | Pass |
| csdn-article-publish | Fail | Warn | Pass |
| juejin-article-trends | Pass | Pass | Warn |
| image-resizer | Pass | Pass | Pass |
| apiyi-gpt-image-2-all-gen | Pass | Warn | Pass |
| pdf-to-image-preview | Pass | Pass | Pass |
| baidu-milan-winter-olympics-2026 | Pass | Pass | Warn |
| wechat-red-envelope-cover-designer | Pass | Pass | Warn |
| nano-banana-2-image-gen | Pass | Warn | Pass |
| project-knowledge-hierarchy | Pass | Pass | Fail |
| haizei-cyberpunk-terminal-ppt | Pass | Warn | Pass |
| haizei-project-wiki-generator | Pass | Warn | Warn |
| haizei-ears-requirements | Pass | Pass | Pass |
| haizei-agnes-image-gen | Warn | Pass | Fail |
| haizei-okr-writing | Pass | Pass | Warn |
| haizei-wechat-article-convert | Pass | Pass | Warn |

All 19 listings were sampled, with 37 Pass, 17 Warn and 3 Fail across the three scanners. The three Fail cells land in csdn-article-publish (Gen Agent Trust Hub), project-knowledge-hierarchy (Snyk) and haizei-agnes-image-gen (Snyk); the image generation skills carry the most Warn cells because they ship network scripts that call a third-party API proxy.

## Limitations

- Snapshot data, verified 2027-01-01: 2,863 combined installs across 19 indexed listings; 45 GitHub stars; no LICENSE file; last pushed 2026-12-24. Counts drift over time.
- There is no LICENSE file at the repository root, so reuse rights are unclear despite the skills being openly published.
- Most image generation skills depend on the APIYi third-party proxy and its per-image or per-token billing; they do not work without that service.
- Skill descriptions and the README are written in Chinese; trigger wording and method details are not available in English.
- The repository README lists a skill table, but the index also carries skills with few installs (12 to 14) that are less exercised in the wild.

## Related

- [Curiosity Engine - Self-Improving Knowledge Wiki Skill Setup](/hermes/skills/catalog/benjsmith-curiosity-engine-setup)
- [LLM Wiki Skills - Compounding Knowledge Wiki Setup](/hermes/skills/catalog/vanillaflava-llm-wiki-skills-setup)
- [PPT Agent Skills - Code-Driven Presentation Generation Setup](/hermes/skills/catalog/sunbigfly-ppt-agent-skills-setup)
- [Wiki Spaces Skills - Nestable Wiki for Coding Agents Setup](/hermes/skills/catalog/anfreire-wiki-spaces-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the repository is broad and a short list loads faster.
- For image work, pick the generator that matches your budget model: gpt-image-2 bills per token, gpt-image-2-all bills per image.
- Read the SKILL.md frontmatter of any image skill before use; the proxy endpoint and size controls differ per model.
- Pair project-knowledge-hierarchy with haizei-project-wiki-generator to go from raw notes to a structured wiki.
- Verify the APIYi proxy is reachable before a batch image job; the skills do not fall back to a local model.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
