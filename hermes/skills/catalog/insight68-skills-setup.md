---
title: "insight68 Skills - Multi-Audited Agent Skills Setup"
description: "insight68/skills: 1.2K combined installs across 96 listings; marketing, finance, SEO and productivity skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/insight68-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "finance", "seo"]
---

# insight68 Skills - Setup Guide

**Source:** [insight68/skills](https://www.skills.sh/insight68/skills) via skills.sh - 1.2K combined installs across 96 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-04-04, `skills/<skill-name>/SKILL.md` layout with 459 files.
**Category:** Multi-audited marketing, finance and productivity agent skills
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 50 Pass, 7 Warn, 3 Fail.

insight68 Skills is a curated collection of 80-plus skills for Claude Code, described by the publisher as verified, validated and audited. It spans marketing (copywriting, email sequences, social content), SEO (audits, programmatic SEO, schema markup), business and finance (reconciliation, financial statements, contract review), development, design and productivity integrations (Notion, Trello, Slack, Apple Notes).

The top listings are finance-reconcile (213 installs), instagram-marketing (68) and sonoscli (38). The README is bilingual (English and Chinese) and documents a manual install path; it carries no `npx skills add` command, so the skills.sh listing command below is the catalog route.

## Installation

The README carries no `npx skills add` command; it documents adding skills by navigating into the `skills/` directory and selecting the one you want, with each skill's `SKILL.md` as its documentation. `npx skills add insight68/skills` is the skills.sh listing command for installing from the skills.sh catalog.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| finance-reconcile | 213 | Audit balance sheets and income statements: verify equilibrium, reconcile opening and closing balances, trace transactions and generate audit reports. |
| instagram-marketing | 68 | Generate Instagram marketing content from product URLs: post ideas, captions, hashtags and Story or Reels suggestions. |
| sonoscli | 38 | Control Sonos speakers (discover, status, play, volume, group). |
| openhue | 33 | Control Philips Hue lights and scenes via the OpenHue CLI. |
| text-adventure-engine | 31 | A playable text adventure game with branching narratives, moral choices, multiple endings and save functionality. |
| video-frames | 25 | Extract frames or short clips from videos using ffmpeg. |
| image-optimizer | 20 | Convert images to WebP, generate thumbnails, remove backgrounds and batch-process image directories. |
| openai-whisper | 19 | Local speech-to-text with the Whisper CLI, no API key. |
| goose-adventure-game | 17 | Python interactive text-adventure game engine with a story system, state management, save files and achievements. |
| financial-statements | 17 | Generate income statements, balance sheets and cash flow statements with GAAP presentation and period-over-period comparison. |
| openai-image-gen | 16 | Batch-generate images via the OpenAI Images API with a random prompt sampler and an index.html gallery. |
| summarize | 13 | Summarize or extract text and transcripts from URLs, podcasts and local files. |
| session-logs | 13 | Search and analyze your own session logs (older or parent conversations) using jq. |
| social-content | 12 | Create, schedule or optimize social content for LinkedIn, X, Instagram, TikTok, Facebook and other platforms. |
| roadmap-management | 12 | Plan and prioritize product roadmaps using RICE, MoSCoW and ICE, mapping dependencies and tradeoffs. |
| page-cro | 12 | Optimize and improve conversions on marketing pages, with signup, onboarding, form and popup variants split out. |
| file-organizer | 12 | Organize files and folders by understanding context, finding duplicates and suggesting better structures. |
| copywriting | 12 | Write, rewrite or improve marketing copy for homepages, landing pages, pricing pages and product pages. |

The remaining 78 indexed listings range from 1 to 11 installs.

## Why This Matters for Hermes Agents

The collection is broad rather than deep, which makes it a useful default layer for a Hermes agent that needs small, task-specific skills on demand. Instead of one monolithic prompt, each skill is a focused instruction set the agent can load only when a trigger matches, from reconciliation to roadmap planning.

The business and finance skills are the standout. finance-reconcile and financial-statements encode real audit and GAAP workflows with verification rules and scripts, giving an agent a structured path to financial output rather than ad hoc number crunching. The marketing and SEO skills cover the full funnel, and the split of CRO into page, signup, onboarding, form and popup variants shows a deliberate taxonomy rather than a single catch-all.

## Usage

| You say | What happens |
|---|---|
| "Reconcile this balance sheet" | finance-reconcile verifies equilibrium and reconciles account changes with a transaction trace. |
| "Make an Instagram post for this product URL" | instagram-marketing extracts product details and returns captions, hashtags and Story or Reels ideas. |
| "Optimize these images for the web" | image-optimizer converts to WebP, resizes thumbnails and removes backgrounds in batch. |
| "Transcribe this video" | summarize falls back to extracting text and transcripts from URLs, podcasts and local files. |
| "Audit my SEO" | seo-audit checks technical, on-page and content issues across the site. |
| "Write copy for my landing page" | copywriting rewrites the page with conversion-oriented copy. |
| "Summarize this podcast" | summarize pulls text or transcript from the URL and compresses it. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/insight68/skills/main/skills/finance-reconcile/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/insight68/skills/main/skills/instagram-marketing/SKILL.md | head -12
```

After installing, confirm the chosen skill directory exists under `skills/` and read its `SKILL.md` frontmatter to check the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| finance-reconcile | Pass | Pass | Pass |
| instagram-marketing | Pass | Warn | Warn |
| sonoscli | Warn | Pass | Pass |
| openhue | Pass | Pass | Pass |
| text-adventure-engine | Pass | Pass | Pass |
| video-frames | Pass | Pass | Pass |
| image-optimizer | Pass | Pass | Fail |
| openai-whisper | Pass | Pass | Pass |
| goose-adventure-game | Pass | Pass | Pass |
| financial-statements | Pass | Pass | Pass |
| openai-image-gen | Pass | Pass | Pass |
| summarize | Pass | Pass | Warn |
| session-logs | Pass | Pass | Fail |
| social-content | Pass | Pass | Warn |
| roadmap-management | Pass | Pass | Pass |
| page-cro | Pass | Pass | Pass |
| file-organizer | Pass | Pass | Pass |
| copywriting | Pass | Pass | Pass |
| seo-audit | Pass | Pass | Warn |
| peekaboo | Warn | Pass | Fail |

The sample covers 20 of 96 indexed listings. Three listings carry a Fail (image-optimizer, session-logs and peekaboo on Snyk), and seven Warn verdicts sit across six listings; everything else passes. Several skills shell out to CLIs (Sonos, Hue, Whisper, ffmpeg) or call external APIs, so review those before granting write access.

## Limitations

- Snapshot data, verified 2026-12-22: 1,240 combined installs across 96 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-04-04. Counts drift over time.
- The install index far outruns the sampled set: only 20 of 96 listings carry skills.sh verdicts, and the long tail sits at single-digit installs.
- The README documents a manual install path and no `npx skills add` command; the skills.sh route is the catalog listing, not a README-supported command.
- The repo has not been pushed since 2026-04-04, so treat it as lightly maintained.
- Three sampled listings carry a Snyk Fail; read their security pages before production use.

## Related

- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup)
- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install single skills by name rather than the whole set, since 96 listings means most of the long tail is irrelevant to any one task.
- Trust the finance skills for structure (verification rules, transaction tracing), but reconcile their output against your own source numbers.
- For CRO work, pick the specific variant (page, signup, onboarding, form, popup) rather than a general CRO pass.
- Check the `references/` and `scripts/` subfolders before relying on a skill, since several carry real scripts (image-optimizer, finance-reconcile).
- The repo's last push is 2026-04-04; verify a skill's behavior in a sandbox before wiring it into a production workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
