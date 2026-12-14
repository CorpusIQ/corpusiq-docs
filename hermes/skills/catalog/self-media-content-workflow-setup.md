---
title: "Self Media Content Workflow - Content Ops Setup"
description: "Setup guide for yanhua1010/self-media-content-workflow: 2.4K combined installs across 10 listings; social content briefs, trend research and copy."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/self-media-content-workflow-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "content ops", "social media", "xiaohongshu", "copywriting"]
---

# Self Media Content Workflow - Content Ops Setup

**Source:** [yanhua1010/self-media-content-workflow](https://www.skills.sh/yanhua1010/self-media-content-workflow) via skills.sh - 2.4K combined installs across 10 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 777 stars, MIT license, `main` branch, last pushed 2026-12-13. Ten skills live under `skills/<name>/SKILL.md` with per-skill references, assets and scripts, plus a workbench app under `apps/workbench`.

**Category:** Social media content operations

**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 24 Pass, 6 Warn, 0 Fail.

yanhua1010/self-media-content-workflow is a modular, tool-agnostic suite of agent skills for the full social-content loop, from a vague idea to a confirmed brief, account strategy, trend and competitor research, platform-native copy, short-video packages, multi-platform publishing and performance review. One orchestrator skill routes requests through nine modules, each owning a single responsibility.

Platform-native copy covers Xiaohongshu, WeChat, X, YouTube, TikTok and Instagram, with English-audience rules and a built-in visual style library, while two publisher skills handle WeChat drafts and video uploads to YouTube, Douyin, WeChat Channels and Xiaohongshu. The workflow enforces five mandatory human approval gates and drafts publishing packages by default rather than auto-broadcasting.

## Installation

Any agent via the skills CLI (requires Node.js):

```bash
npx skills add yanhua1010/self-media-content-workflow
```

Or a single skill:

```bash
npx skills add yanhua1010/self-media-content-workflow --skill self-media-content-workflow -a claude-code
```

Claude Code via the plugin marketplace (no Node.js required):

```
/plugin marketplace add yanhua1010/self-media-content-workflow
/plugin install self-media-suite@self-media
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| self-media-short-video | 289 | Turning a confirmed topic into shootable short-video plans: hooks, storyboard, captions and platform versions. |
| self-media-platform-copywriting | 266 | Platform-native copy for X, Xiaohongshu, WeChat, YouTube, TikTok and Instagram with per-platform titles and openings. |
| self-media-trend-radar | 258 | Tracking trends, keywords and competitor teardowns into original topics and evidence packs. |
| self-media-content-workflow | 254 | Orchestrator that routes requests across brief, strategy, radar, copy, video, publishing and analytics modules. |
| self-media-content-analytics | 245 | Analyzing post, series, weekly and monthly data into reviews, with UTM site attribution to GA4. |
| self-media-content-strategy | 244 | Turning account positioning and business goals into topic pools, content mix and calendars. |
| self-media-content-brief | 239 | Clarifying a vague idea into a confirmed brief covering audience, goal, angle, tone and constraints. |
| self-media-content-delivery | 239 | Saving milestones as files, managing versions and generating complete publishing packages. |
| self-media-wechat-publisher | 222 | Formatting Markdown into WeChat Official Account drafts with image upload and draft-only publishing. |
| self-media-video-publisher | 115 | Per-platform video publish packs; with authorization, uploads to YouTube, Douyin, WeChat Channels and Xiaohongshu. |

## Why This Matters for Hermes Agents

Social content is normally a chain of handoffs between strategy, research, copywriting, editing and publishing, and value leaks at each step. These skills give a Hermes agent the whole loop in one orchestrator, with five explicit human approval gates, so the agent drafts and packages content without ever auto-publishing or fabricating performance numbers.

The platform-native design is the key differentiator: one topic shares facts and evidence while titles, openings, structure and calls to action are designed per platform, which is what Xiaohongshu, WeChat, X and YouTube actually reward. A Hermes agent can take a single product story and produce an X thread plus a Xiaohongshu carousel rather than one recycled post.

For operators the evidence-first and human-in-the-loop rules matter: every number needs a source, and publishing is gated behind per-platform authorization. That makes the suite safe to run against real accounts while still doing the heavy lifting of briefs, research and copy.

## Usage

| You say | What happens |
|---|---|
| "Turn this product story into an X thread and a Xiaohongshu carousel" | The orchestrator routes to brief, then platform-copywriting designs separate titles, openings and structure per platform. |
| "Build a topic pool and one-month calendar for a new account" | self-media-content-strategy produces a topic pool and a content calendar from account positioning and goals. |
| "Find what people are asking about AI coding content" | self-media-trend-radar researches keywords and trending topics and returns original topic angles with evidence. |
| "Write platform-native copy for this confirmed topic" | self-media-platform-copywriting writes X posts, Xiaohongshu notes, WeChat articles or YouTube titles per platform rules. |
| "Turn this script into a short video plan" | self-media-short-video produces hooks, a spoken script, storyboard, captions and landscape or vertical versions. |
| "Write this to our WeChat draft box" | self-media-wechat-publisher formats the Markdown, uploads images and creates a draft, never a broadcast. |
| "Review these 10 posts and pick the next experiment" | self-media-content-analytics computes engagement, compares baselines and returns the single next decision. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/yanhua1010/self-media-content-workflow/main/skills/self-media-content-workflow/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| self-media-short-video | Pass | Pass | Pass |
| self-media-platform-copywriting | Pass | Pass | Warn |
| self-media-trend-radar | Pass | Pass | Warn |
| self-media-content-workflow | Pass | Pass | Warn |
| self-media-content-analytics | Pass | Pass | Warn |
| self-media-content-strategy | Pass | Pass | Pass |
| self-media-content-brief | Pass | Pass | Pass |
| self-media-content-delivery | Pass | Pass | Pass |
| self-media-wechat-publisher | Pass | Pass | Pass |
| self-media-video-publisher | Warn | Warn | Pass |

The sample covers 10 of 10 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 2,371 combined installs across 10 indexed listings; 777 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- Security verdicts carry Warn cells in this snapshot: Snyk Warn on self-media-platform-copywriting, self-media-trend-radar, self-media-content-workflow and self-media-content-analytics, plus Gen Agent Trust Hub and Socket Warn on self-media-video-publisher.
- Publishing is gated behind mandatory human approvals, and the suite drafts or delivers manual packages by default rather than auto-broadcasting.
- Platform rules change often: the README says exact limits defer to official documentation, so a Hermes agent should re-check platform conventions before publishing.
- The video-publisher skill only uploads with per-platform authorization and falls back to a manual publish pack when no upload adapter is available.

## Related

- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)
- [Qiaomu SEO - Search Optimization Skill Setup](/hermes/skills/catalog/joeseesun-qiaomu-seo-setup)
- [Cangjie Skill - Content Distillation Setup Guide](/hermes/skills/catalog/kangarooking-cangjie-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the orchestrator (`self-media-content-workflow`); it routes to the module it needs, so one entry point covers the whole loop.
- Respect the five approval gates (direction, platforms, title, final copy, publishing); they keep the agent drafting instead of broadcasting.
- The trend radar has a dependency-free overseas comparison mode that flags engagement gaps for the same topic across X, YouTube and Reddit versus Xiaohongshu, Douyin and Bilibili.
- Keep credentials in environment variables (for example WECHAT_APP_ID and WECHAT_APP_SECRET); never write secrets into task cards or the repository.
- Run `python3 scripts/validate.py` before contributing, and install a single skill first to try the workflow without pulling all ten.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
