---
title: "Skill Atlas Skills - Social Scraping and Marketing Setup"
description: "skillatlas/skills: 1.1K combined installs across 31 listings; 31 skills for social scraping, image generation, copywriting, and publishing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skillatlas-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "social scraping", "copywriting", "seo"]
---

# Skill Atlas Skills - Setup Guide

**Source:** [skillatlas/skills](https://www.skills.sh/skillatlas/skills) via skills.sh - 1.1K combined installs across 31 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-09, skills under `skills/<name>/SKILL.md` plus the Skill Atlas CLI at the repo root.
**Category:** Social scraping / marketing and SEO skills
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 39 Pass, 20 Warn, 1 Fail.

`skillatlas/skills` is the public skills tree behind the Skill Atlas CLI, a tool for discovering, reviewing and installing curated AI agent skills. The 31 indexed listings span social scraping (Facebook, Instagram, TikTok, YouTube, Reddit and X), image generation, frontend design, copywriting, programmatic SEO and a multi-role SEO team, plus Cloudflare reference material. The README notes the repo is synced from a private Skill Atlas workspace via `git subtree split`.

Install counts top out at 108, so this is a long-tail suite rather than a high-volume one. The interesting part for builders is the shape: a CLI (`npm install -g skillatlas`) that wraps install, find and review, backed by a skills tree that mixes thin one-shot skills with deeper reference libraries such as the Cloudflare and security-review skills.

## Installation

The README documents the Skill Atlas CLI:

```bash
npm install -g skillatlas
```

Or run it without installing:

```bash
npx skillatlas --help
```

The `install`, `find` and `review` commands are implemented by Skill Atlas:

```bash
skillatlas install
skillatlas find
skillatlas find security review
skillatlas review owner/repo@skill
```

Any other command is passed through to the upstream `skills` CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scrapesocial-facebook | 108 | Facebook research and workflow guidance for lead generation, influencer discovery, brand monitoring, competitor analysis and content analytics. |
| image-generation-enhanced | 100 | Generate and edit high-quality images with AI, defaulting to Google Nano Banana 3, with prompt design and iterative refinement. |
| scrapesocial-instagram | 84 | Instagram research and workflow guidance for lead generation, influencer discovery, brand monitoring and audience analysis. |
| movie-poster-graphics | 78 | No counterpart in the current skills/ tree (the repo ships movie-poster-style-image-generation, a separate 2-install listing). |
| frontend-design-impeccable | 59 | Create distinctive, production-grade frontend interfaces that avoid generic AI aesthetics. |
| scrapesocial-tiktok | 58 | TikTok research and workflow guidance for lead generation, creator discovery, brand monitoring and TikTok Shop research. |
| landing-page-copywriting | 39 | Create or improve a landing page or sales page that drives one primary action such as purchase, trial or signup. |
| competitor-ad-tracking | 39 | Retrieve, track and compare competitor ads from ad libraries such as Meta, Google, LinkedIn and Reddit. |
| scrapesocial-youtube | 37 | YouTube research and workflow guidance for channel inspection, transcript extraction, keyword search and trend research. |
| instant-web-publishing-with-pigeonscale | 34 | Publish a local directory to Pigeonscale Sites and get a live hosted URL, including redeploys and domain management. |
| scrapesocial-reddit | 32 | Reddit research and workflow guidance for subreddit inspection, search, comment retrieval and ad research. |
| seo-team-the-researcher | 30 | Turn topics or competitor lists into prioritized, clustered keyword maps with volume, difficulty and intent data via seocli. |
| writing-ux-copy | 29 | Write or review interface text such as buttons, labels, error messages, empty states and notifications. |
| security-review | 29 | Security code review for vulnerabilities such as injection, XSS, authentication and cryptography issues. |
| ad-creative | 29 | Generate, iterate or scale ad creative such as headlines, descriptions and ad variations for paid advertising. |
| programmatic-seo | 27 | Create SEO-driven pages at scale using templates and data, such as location or comparison pages. |
| find-awesome-skills | 27 | Discover, review, compare and optionally install high-quality Agent Skills with skillatlas. |
| content-strategy | 27 | Plan a content strategy and decide what content to create, from topic clusters to editorial calendars. |
| brainstorming-enhanced | 27 | Clarify ambiguous feature, product and design requests before planning or implementation. |

The remaining 12 indexed listings range from 2 to 26 installs.

## Why This Matters for Hermes Agents

Social scraping is a broad category: each platform has its own discovery, extraction and analytics surface, and a Hermes agent that reaches for a generic approach will produce platform-specific failures. The scrapesocial skills name each surface, so an agent can invoke a known sequence for Facebook lead generation, Instagram reel inspection or YouTube transcript extraction instead of improvising.

The suite also covers the other half of the marketing loop: content-strategy plans the topics, ad-creative and landing-page-copywriting produce the assets, programmatic-seo scales pages from templates, and the seo-team roles research, write and audit. That makes it a loose end-to-end marketing stack in skill form.

Two skills stand out for agent safety. security-review turns a code review request into a systematic, confidence-scored vulnerability pass, and find-awesome-skills reviews and vets other skills before installation, which is a useful guard when an agent installs third-party tooling. The Cloudflare reference library, though listed at 25 installs, is a deep set of per-product API references an agent can consult rather than re-derive.

## Usage

| You say | What happens |
|---|---|
| "Find me Facebook leads for this niche" | scrapesocial-facebook applies lead generation and audience analysis workflows. |
| "Generate a product image" | image-generation-enhanced produces and iterates on an image with Nano Banana 3 as the default. |
| "Write landing page copy for a signup" | landing-page-copywriting produces copy that drives one primary action. |
| "Track what ads our competitors are running" | competitor-ad-tracking pulls and compares ads from Meta, Google, LinkedIn and Reddit libraries. |
| "Security review this PR" | security-review runs a systematic, confidence-scored vulnerability review. |
| "Find and vet a skill for this task" | find-awesome-skills discovers, reviews and optionally installs a skill via skillatlas. |

## Verification

Probe the skills before installing. The key SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/skillatlas/skills/main/skills/scrapesocial-facebook/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/skillatlas/skills/main/skills/image-generation-enhanced/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/skillatlas/skills/main/skills/ad-creative/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/skillatlas/skills/main/README.md | head -20
```

Skills live under `skills/<name>/SKILL.md` at the repo root. Note that the `movie-poster-graphics` listing has no counterpart in the current tree: the repo ships `movie-poster-style-image-generation` instead. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scrapesocial-facebook | Pass | Warn | Warn |
| image-generation-enhanced | Pass | Pass | Fail |
| scrapesocial-instagram | Pass | Warn | Warn |
| movie-poster-graphics | Warn | Pass | Pass |
| frontend-design-impeccable | Pass | Pass | Pass |
| scrapesocial-tiktok | Pass | Warn | Warn |
| landing-page-copywriting | Pass | Pass | Pass |
| competitor-ad-tracking | Pass | Warn | Warn |
| scrapesocial-youtube | Pass | Warn | Warn |
| instant-web-publishing-with-pigeonscale | Pass | Pass | Pass |
| scrapesocial-reddit | Pass | Warn | Warn |
| seo-team-the-researcher | Pass | Warn | Warn |
| writing-ux-copy | Pass | Pass | Pass |
| security-review | Pass | Pass | Pass |
| ad-creative | Pass | Pass | Pass |
| programmatic-seo | Pass | Pass | Pass |
| find-awesome-skills | Pass | Warn | Warn |
| content-strategy | Pass | Pass | Warn |
| brainstorming-enhanced | Pass | Pass | Pass |
| seo-team-the-doctor | Pass | Warn | Warn |

The sample covers 20 of 31 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,108 combined installs across 31 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-09. Counts drift over time.
- The install index outruns the tree: movie-poster-graphics carries 78 installs but has no matching directory in the current mirror, which ships movie-poster-style-image-generation as a separate 2-install listing.
- The repo has no LICENSE file and 0 stars, so treat licensing as unspecified before reuse.
- The repo is synced from a private Skill Atlas workspace via git subtree split, so the public tree may lag the upstream source.
- The suite is a long-tail mix of one-shot skills and deep reference libraries; the top listing has only 108 installs, so it is not a high-volume ecosystem.

## Related

- [Instagram Scraper Skill - Social Data Extraction](/hermes/skills/catalog/skillify-instagram-scraper-setup)
- [Social Media Image Sizes - Check and Resize Setup](/hermes/skills/catalog/social-media-image-sizes-setup)
- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup)
- [Oxylabs Agent Skills - Web Scraping Suite Setup](/hermes/skills/catalog/oxylabs-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the CLI once with `npm install -g skillatlas`, then use `skillatlas find` and `skillatlas review` to vet a skill before adding it.
- Use `skillatlas review owner/repo@skill` (optionally with `--path`) to read a skill's references before installation.
- The scrapesocial skills share one workflow shape per platform, so learn one and apply the pattern across Facebook, Instagram, TikTok, YouTube, Reddit and X.
- Run security-review against any code the suite itself pulls in, since a couple of listings carry scanner warnings.
- Expect index-to-tree drift: confirm the skill directory exists in the current mirror before wiring a listing into an agent.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
