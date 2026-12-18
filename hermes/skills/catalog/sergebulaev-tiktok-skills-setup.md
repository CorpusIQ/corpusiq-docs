---
title: "TikTok Marketing Skills - Short-Form Content Setup"
description: "sergebulaev/tiktok-skills: 0.8K combined installs across 9 listings; TikTok hooks, captions, trends, humanizing and weekly planning skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sergebulaev-tiktok-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "tiktok", "social media", "short-form video"]
---

# TikTok Marketing Skills - Setup Guide

**Source:** [sergebulaev/tiktok-skills](https://www.skills.sh/sergebulaev/tiktok-skills) via skills.sh - 0.8K combined installs across 9 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 180 stars, MIT license, `main` branch, last pushed 2026-12-16, skills at `skills/<name>/SKILL.md` with 153 files.
**Category:** TikTok marketing and short-form content skills
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 20 Pass, 6 Warn, 1 Fail.

TikTok Skills is an eight-skill bundle from Creative Content Crafts that turns Claude Code and Codex into a TikTok content team. It scripts the first 1-3 second hook, writes captions with hashtags and posting settings, rides trends, humanizes AI-flavored scripts, plans a week of content, reads the niche from real Apify data, and repurposes posts from other platforms.

Every skill drafts first and waits for approval, then optionally schedules through the Publora publishing API. The bundle is video-only by design: you supply the rendered clip, and the skills produce the words, settings and publish flow. It is part of a family of social-media skill bundles (LinkedIn, X, Instagram, YouTube, Threads, Facebook) from the same publisher.

## Installation

The bundle installs for Claude Code, Codex, claude.ai and any SKILL.md-capable agent:

```bash
# Codex CLI
codex plugin marketplace add sergebulaev/tiktok-skills
codex plugin add tiktok-skills@tiktok-skills

# Any agent (skills CLI)
npx skills add sergebulaev/tiktok-skills
```

For Claude Code, use `/plugin marketplace add sergebulaev/tiktok-skills` then `/plugin install tiktok-skills@tiktok-skills`. On claude.ai or Claude Desktop, add the GitHub repo `sergebulaev/tiktok-skills` from the Skills panel. For Hermes Agent, clone the bundle into the skills folder:

```bash
git clone https://github.com/sergebulaev/tiktok-skills.git ~/.hermes/skills/tiktok-skills
```

Scheduling rendered videos through Publora is optional: create a `.env` with `PUBLORA_API_KEY` and `TIKTOK_PLATFORM_ID`, then `pip install requests python-dotenv`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tiktok-marketing | 317 | The bundle root: routes to the eight focused skills for planning, scripting, captioning and publishing TikTok video. |
| tt-humanizer | 100 | Strip AI-script tells from a spoken script and caption, with audit, profile, rubric and judge modes. |
| tt-content-planner | 96 | Build a weekly TikTok posting plan from a niche, audience and content pillars. |
| tt-caption-writer | 96 | Write a caption under 2,200 chars, pick 3 to 5 hashtags and set the TikTok posting flags. |
| tt-audience-insights | 91 | Read a niche from real Apify data: top hashtag videos, winning hooks, competitor profiles, commenters. |
| tt-hook-scripter | 31 | Script the first 1-3 second hook: spoken line, on-screen text and opening visual firing at once. |
| tt-trend-mapper | 28 | Map a trending sound or format to your niche with a fit check and a niche-specific twist. |
| tt-profile-optimizer | 20 | Audit and rewrite the profile: photo, name, bio, link, pinned videos and positioning. |
| tt-repurposer | 18 | Rebuild a LinkedIn post, blog or thread into a native TikTok script and caption. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Short-form video is a writing problem as much as a filming problem, and the first 1-3 seconds decide retention. TikTok Skills attack that directly: `tt-hook-scripter` scripts the spoken line, on-screen text and opening visual to fire together, and the bundle's voice rules (specific numbers over adjectives, no AI vocabulary clusters, em dashes capped by density) are encoded so every skill inherits them.

The humanizer is the standout craft layer. It does not promise to beat detectors, and says so; instead it removes the tells viewers actually hear, with an `audit` mode for pre-film checks and a `rubric-setup` mode that learns your rules from your own edits, checked by a judge that did not write the draft.

For a builder, the approval flow is the model to copy: every skill drafts, waits for your OK, and only then schedules through Publora. That, plus the honest note that unaudited publishing apps post SELF_ONLY until they pass TikTok review, keeps an agent from quietly publishing something wrong.

## Usage

| You say | What happens |
|---|---|
| "Script a hook for a video about the git command that saved my job" | Runs tt-hook-scripter to write the spoken line, on-screen text and opening visual. |
| "Write the caption and settings for this video" | Runs tt-caption-writer with hashtags and platformSettings.tiktok flags. |
| "Strip the AI tells from this script" | Runs tt-humanizer to rewrite the spoken script so it sounds human on camera. |
| "Plan a week of TikTok content for my niche" | Runs tt-content-planner with per-day hooks, sounds, lengths and goals. |
| "What is trending in my niche right now?" | Runs tt-audience-insights to scan real Apify data for winning hooks and sounds. |
| "Turn this LinkedIn post into a TikTok script" | Runs tt-repurposer to rebuild it as a native script with a first-second hook. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sergebulaev/tiktok-skills/main/skills/tt-hook-scripter/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/sergebulaev/tiktok-skills/main/skills/tt-humanizer/SKILL.md | head -12
```

The repo ships its own checks: `python3 evals/plugin_evals.py` runs the skills as an installed plugin with the root file removed to confirm the voice rules still apply.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tiktok-marketing | Pass | Pass | Warn |
| tt-humanizer | Pass | Pass | Fail |
| tt-content-planner | Pass | Pass | Warn |
| tt-caption-writer | Pass | Pass | Pass |
| tt-audience-insights | Pass | Pass | Warn |
| tt-hook-scripter | Pass | Pass | Pass |
| tt-trend-mapper | Pass | Pass | Warn |
| tt-profile-optimizer | Pass | Pass | Warn |
| tt-repurposer | Pass | Pass | Warn |

The sample covers 9 of 9 indexed listings. Across the sample, the Gen Agent Trust Hub and Socket carry Pass on all 9, and Snyk carries 2 Pass, 6 Warn and 1 Fail (tt-humanizer). The bundle writes through the Publora API and can call Apify and Pixfaro, so review the `lib/` clients and keep tokens out of prompts and command lines.

## Limitations

- Snapshot data, verified 2026-12-18: 797 combined installs across 9 indexed listings; 180 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- TikTok is video-only: the skills produce the script, caption and settings, not the video; you record and render the clip.
- Publishing via Publora is optional, unaudited apps post SELF_ONLY until the app passes TikTok review, and a known boolean inversion bug can land the allowComments/allowDuet/allowStitch flags inverted.
- The Apify read layer is optional; without a token the skills ask you to paste what you can see, and TikTok hides likers so commenters are the engagement signal.
- tt-humanizer carries the single Snyk Fail; review the `lib/` clients and keep API tokens out of prompts and command lines.
- The bundle ships a generated `.codex-marketplace/` mirror; the canonical skills live at `skills/<name>/SKILL.md`.

## Related

- [KaloPilot Skill - TikTok Ecommerce Data Setup](/hermes/skills/catalog/sailtonight-kalopilot-skill-setup)
- [TikTok Video Skills - Short-Form Video Suite Setup](/hermes/skills/catalog/tiktok-video-skills-setup)
- [Claude Ads - Paid Media Skill Suite Setup](/hermes/skills/catalog/claude-ads-setup)
- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- The right skill activates automatically; just describe the TikTok task and the matching tt-* skill loads.
- Every skill drafts first and waits for approval; nothing gets scheduled without your OK.
- Set up your Voice Profile with `tt-humanizer --mode profile`; it writes to `./tiktok-memory/` so plugin updates never wipe it.
- On claude.ai, keep the `?actors=` filter if you add the Apify MCP connector; the bare endpoint also hands the agent `search-actors` and `call-actor`.
- For Hermes, clone into `~/.hermes/skills/tiktok-skills` or run `npx skills add sergebulaev/tiktok-skills`; each `skills/*/SKILL.md` loads its own rules from `references/`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
