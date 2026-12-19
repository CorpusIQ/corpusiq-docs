---
title: "Skill Box - Curated Cross-Platform Agent Skills Setup"
description: "jst-well-dan/skill-box: 2.7K combined installs across 96 listings; a curated cross-platform collection of agent skills for dev, content and analysis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jst-well-dan-skill-box-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "curated skills", "content pipeline", "productivity"]
---

# Skill Box - Setup Guide

**Source:** [jst-well-dan/skill-box](https://www.skills.sh/jst-well-dan/skill-box) via skills.sh - 2.7K combined installs across 96 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 10 stars, no LICENSE file, `master` branch, last pushed 2026-03-25, archived; skills live under category directories such as `dev-tools/`, `content-pipeline/`, `business-analyst/`, `productivity/`, `obsidian/` and `visual-creative/` (989 files).
**Category:** Curated skill collection / cross-agent toolbelt
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 53 Pass, 7 Warn, 0 Fail.

Skill Box is a cross-agent skill curation platform by Jst-Well-Dan. Unlike repos that list skills by technical function, it organizes them by user role and real-world workflow, so you find skills by what you want to do rather than which API to call. It advertises support for 16+ agents (Claude Code, Cursor, Windsurf, Gemini CLI, Amp and others) and pairs the repo with a browse site and a visual installer called Skillbox Studio.

The 96 indexed listings span eight categories: dev tools, content pipeline, Obsidian, office productivity, visual and creative work, business analysis, AI meta-skills, and learning and research. Many skills are repackaged from known upstreams (Anthropic, Vercel Labs, Supabase, Jim Liu's baoyu-skills, K-Dense-AI and OpenClaw), with some original entries such as the WeChat and invoice tooling. The repository is archived, and GitHub metadata reports no LICENSE file even though the README badge shows MIT.

## Installation

The README's recommended install is the Claude Code plugin path:

```bash
claude plugin install Jst-Well-Dan/Skill-Box
```

Manual install: copy any skill folder into your agent's skills directory (the README lists per-agent paths such as `.claude/skills/`, `.cursor/skills/`, `.codex/skills/` and `.agents/skills/`). The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add jst-well-dan/skill-box
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| development-brainstorming | 238 | Plan software tasks through collaborative questioning, alternatives and validation before writing code. |
| excel-pivot-wizard | 87 | Create advanced Excel pivot tables with calculated fields and slicers. |
| advanced-video-downloader | 86 | Download and transcribe videos from YouTube, Bilibili, TikTok and 1000+ platforms. |
| baoyu-post-to-wechat | 75 | Post content to a WeChat Official Account via Chrome CDP automation. |
| baoyu-xhs-images | 72 | Generate Xiaohongshu (RedNote) infographic image series for social posting. |
| excel-dcf-modeler | 64 | Build discounted cash flow valuation models in Excel. |
| invoice-processor | 51 | Extract invoice data from PDFs and images into Excel using AI vision. |
| baoyu-article-illustrator | 49 | Illustrate articles with generated images chosen by type and style. |
| excel-lbo-modeler | 42 | Build leveraged buyout models in Excel with debt schedules and IRR analysis. |
| excel-variance-analyzer | 40 | Analyze budget versus actual variances in Excel with drill-down. |
| baoyu-cover-image | 40 | Generate article cover images across aspect ratios and hand-drawn styles. |
| vercel-react-best-practices | 39 | Apply React and Next.js performance optimization rules from the Vercel engineering team. |
| obsidian-canvas-creator | 39 | Create Obsidian Canvas files as mind maps or freeform layouts. |
| content-research-writer | 39 | Research, cite, hook and iterate on written content collaboratively. |
| baoyu-infographic | 38 | Generate infographics from many layout and style combinations. |
| baoyu-comic | 38 | Create educational comics in multiple art styles and tones. |

The remaining 80 indexed listings range from 3 to 36 installs.

## Why This Matters for Hermes Agents

Skill Box matters because it is a tested, opinionated lens over the wider agent-skills ecosystem. Instead of asking a builder to evaluate dozens of upstream repos, it aggregates the ones a maintainer actually used, grouped by workflow, and marks each as Curated or Community. For a Hermes agent, the payoff is coverage of the long tail in one place: Excel financial modeling, WeChat and Xiaohongshu publishing, video download and transcription, and Obsidian visual work all sit alongside the Anthropic document and frontend skills. The caveat is governance: the repo is archived and carries no root LICENSE file, so treat the collection as a source of ideas and reviews rather than a maintained dependency. The two-flag quality labels (Curated versus Community) are the maintainer's own judgment and are not verified by skills.sh.

## Usage

| You say | What happens |
|---|---|
| "Analyze this PDF and summarize it into Word" | Loads the docx and pdf skills to read the file and produce the document. |
| "Download this YouTube video and extract subtitles" | Uses advanced-video-downloader plus youtube-transcript. |
| "Grab this web page and analyze its business model" | Uses weixin-fetch to pull the page and csv-data-summarizer to summarize the data. |
| "Build a DCF model for this company" | Uses excel-dcf-modeler to build the valuation. |
| "Publish this article to my WeChat account" | Uses baoyu-post-to-wechat to post via Chrome automation. |
| "Make a RedNote infographic series" | Uses baoyu-xhs-images to generate the image series. |

## Verification

Confirm two representative skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Jst-Well-Dan/Skill-Box/master/dev-tools/development-brainstorming/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Jst-Well-Dan/Skill-Box/master/business-analyst/excel-pivot-wizard/SKILL.md | head -12
```

Note that the repo is archived and its default branch is `master`, so pin whichever commit you install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| development-brainstorming | Pass | Pass | Pass |
| excel-pivot-wizard | Pass | Pass | Pass |
| advanced-video-downloader | Pass | Pass | Warn |
| baoyu-post-to-wechat | Warn | Warn | Pass |
| baoyu-xhs-images | Pass | Pass | Pass |
| excel-dcf-modeler | Pass | Pass | Pass |
| invoice-processor | Pass | Pass | Warn |
| baoyu-article-illustrator | Warn | Pass | Pass |
| excel-lbo-modeler | Pass | Pass | Pass |
| excel-variance-analyzer | Pass | Pass | Pass |
| baoyu-cover-image | Pass | Pass | Pass |
| vercel-react-best-practices | Pass | Pass | Pass |
| obsidian-canvas-creator | Pass | Pass | Pass |
| content-research-writer | Pass | Pass | Pass |
| baoyu-infographic | Pass | Pass | Pass |
| baoyu-comic | Pass | Pass | Pass |
| vercel-deploy | Pass | Warn | Warn |
| docx | Pass | Pass | Pass |
| baoyu-compress-image | Pass | Pass | Pass |
| excalidraw-diagram | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings: 53 Pass, 7 Warn, and no Fails. baoyu-post-to-wechat carries two Warns (Gen Agent Trust Hub and Socket), and vercel-deploy carries Socket and Snyk Warns; the other Warns are single-scanner (advanced-video-downloader, invoice-processor and baoyu-article-illustrator).

## Limitations

- Snapshot data, verified 2026-12-18: 2,725 combined installs across 96 indexed listings; 10 GitHub stars; no LICENSE file; last pushed 2026-03-25. Counts drift over time.
- The repo is archived and the default branch is `master`; treat it as a frozen snapshot rather than a maintained dependency.
- GitHub metadata reports no license, but the README badge and some bundled skill folders show MIT; clarify licensing before redistributing.
- The install index names some listings differently from the tree (for example vercel-react-best-practices and vercel-deploy are indexed, while the tree carries dev-tools/react-best-practices and dev-tools/vercel-deploy-claimable).
- Most listings are repackaged third-party skills; the Curated versus Community labels are the maintainer's own judgment, not skills.sh verification.
- The README and several skill descriptions are Chinese-first, with English coverage varying by skill.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Canghe Skills - AI Content Generation Suite Setup](/hermes/skills/catalog/canghe-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the one-click plugin install for Claude Code, then copy individual folders for other agents.
- Check the per-agent skills path table in the README before a manual install.
- Prefer Curated-tagged skills when you want the maintainer's tested pick.
- Confirm any repackaged skill's upstream before relying on it in production.
- Since the repo is archived, pin the version you install and do not expect upstream fixes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
