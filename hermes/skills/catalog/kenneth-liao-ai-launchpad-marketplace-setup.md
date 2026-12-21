---
title: "AI Launchpad Marketplace - Creator Workflow Skills Setup"
description: "kenneth-liao/ai-launchpad-marketplace: 1.5K combined installs across 51 listings; Claude Code plugins for creator workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kenneth-liao-ai-launchpad-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "content creation", "youtube", "creator workflows"]
---

# AI Launchpad Marketplace - Setup Guide

**Source:** [kenneth-liao/ai-launchpad-marketplace](https://www.skills.sh/kenneth-liao/ai-launchpad-marketplace) via skills.sh - 1.5K combined installs across 51 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 130 stars, no LICENSE file, `main` branch, last pushed 2026-10-30, skills grouped under per-plugin directories such as `creator-stack/skills/<name>/SKILL.md`, `personal-assistant/skills/`, `scheduler/skills/`, `plugin-tools/skills/` and `agent-teams/skills/` (160 files).
**Category:** Content creation / creator workflows
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 49 Pass, 10 Warn, 1 Fail.

AI Launchpad Marketplace is a curated collection of Claude Code plugins by Kenny Liao (The AI Launchpad) for personal and creator workflows. Five plugins make up the suite: Personal Assistant (Elle) for persistent memory, Creator Stack for content creation, Plugin Tools for plugin maintenance, Agent Teams for session viewing and analysis, and Scheduler for cross-platform scheduled automation.

Creator Stack is the heart of the collection, covering writing, content strategy, visual design, AI image generation, branding, YouTube and Substack workflows. The index counts 51 skill listings across the plugins, though several listing names (mostly youtube-* variants) have no matching SKILL.md in the current tree.

## Installation

The README installs via the Claude Code plugin marketplace; it carries no `npx skills` line. The skills.sh listing command is:

```bash
npx skills add kenneth-liao/ai-launchpad-marketplace
```

For the marketplace, start Claude Code and add it:

```text
/plugin marketplace add https://github.com/kenneth-liao/ai-launchpad-marketplace.git
```

Then browse and install plugins interactively with `/plugin`. Requirements are Claude Code and `uv` (for MCP servers and CLI tools). Enable auto-update in the plugin manager under Marketplaces so new plugins and updates arrive automatically; manual updates use `/plugin marketplace update ai-launchpad-marketplace` or `/plugin update <plugin-name>`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| thumbnail | 175 | High-performing thumbnails and cover images optimized for click-through rate. |
| title | 125 | Optimized titles, headlines and subject lines for any content type. |
| plan-video | 84 | Complete YouTube video plan with title, thumbnail, hook and outline options. |
| research | 74 | Topic and competitor research for any content type. |
| hook | 70 | Retention-optimized opening hooks for video, newsletter and social posts. |
| youtube-data | 61 | YouTube Data API: search videos, channel details, transcripts and comments. |
| business-competitor-analysis | 61 | Indexed listing with no matching SKILL.md in the current tree. |
| youtube-research-video-topic | 54 | Indexed listing with no matching SKILL.md in the current tree. |
| repurpose-video | 51 | Repurpose a finished video into newsletters, social posts and other formats. |
| nanobanana | 47 | AI image generation and editing with Google Gemini models. |
| youtube-thumbnail | 46 | Indexed listing with no matching SKILL.md in the current tree. |
| social-graphic | 42 | Social media graphics, newsletter headers, OG images and banners. |
| youtube-video-hook | 39 | Indexed listing with no matching SKILL.md in the current tree. |
| newsletter-to-video | 36 | Turn a newsletter issue into a YouTube video outline. |
| youtube-plan-new-video | 35 | Indexed listing with no matching SKILL.md in the current tree. |
| youtube-title | 33 | Indexed listing with no matching SKILL.md in the current tree. |

The remaining 35 indexed listings range from 1 to 30 installs.

## Why This Matters for Hermes Agents

This marketplace maps a full creator pipeline onto skills: research and competitor analysis, hooks and titles, thumbnails and social graphics, video planning, repurposing, and the YouTube Data API for transcripts, comments and stats. A content agent can move from idea to published post without leaving the skill layer.

The value is the grouping, not any single skill. Each plugin bundles its skills with its own README, changelog and, in places, agents and scripts, so you can install just Creator Stack for content or just Scheduler for automation.

For a builder, the structure is a useful pattern: a marketplace that treats each plugin as an independently versioned unit, with a scheduler that runs skills, prompts and scripts on a cross-platform schedule.

## Usage

| You say | What happens |
|---|---|
| "Plan my next YouTube video" | The plan-video skill returns title, thumbnail, hook and outline options. |
| "Turn this video into a newsletter" | The repurpose-video skill converts the video into newsletter and social formats. |
| "Generate a thumbnail for this topic" | The thumbnail skill drafts a click-through-optimized cover image. |
| "Pull the transcript and stats for this video" | The youtube-data skill calls the YouTube Data API. |
| "Generate an image for this post" | The nanobanana skill generates or edits an image with Gemini. |
| "Make this newsletter more visual" | The newsletter-visuals skill audits the draft and produces on-brand assets. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kenneth-liao/ai-launchpad-marketplace/main/creator-stack/skills/thumbnail/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kenneth-liao/ai-launchpad-marketplace/main/creator-stack/skills/youtube-data/SKILL.md | head -12
```

Note that `youtube-data` and `nanobanana` carry `requirements.txt` files and Python scripts, so review those before running them.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| thumbnail | Pass | Pass | Pass |
| title | Pass | Pass | Pass |
| plan-video | Pass | Pass | Warn |
| research | Pass | Pass | Warn |
| hook | Pass | Pass | Pass |
| youtube-data | Pass | Pass | Warn |
| business-competitor-analysis | Pass | Pass | Warn |
| youtube-research-video-topic | Pass | Pass | Warn |
| repurpose-video | Pass | Pass | Pass |
| nanobanana | Pass | Pass | Pass |
| youtube-thumbnail | Fail | Pass | Warn |
| social-graphic | Pass | Pass | Pass |
| youtube-video-hook | Pass | Pass | Pass |
| newsletter-to-video | Pass | Pass | Pass |
| youtube-plan-new-video | Pass | Pass | Pass |
| youtube-title | Pass | Pass | Pass |
| brand-guidelines | Warn | Pass | Warn |
| newsletter-visuals | Pass | Pass | Pass |
| voice | Pass | Pass | Pass |
| design-system | Pass | Warn | Warn |

The sample covers 20 of 51 indexed listings. One listing (youtube-thumbnail) carries a Fail on the Gen Agent Trust Hub, ten listings carry a Warn, and the remaining 49 verdicts are Pass.

## Limitations

- Snapshot data, verified 2026-12-21: 1,468 combined installs across 51 indexed listings; 130 GitHub stars; no LICENSE file; last pushed 2026-10-30. Counts drift over time.
- The repository carries no LICENSE file.
- Six higher-install listings (business-competitor-analysis and the youtube-* variants) have no matching SKILL.md in the current tree; the index outruns the tree, so install by plugin rather than by individual listing name.
- The skills are organized as Claude Code plugins; other agents install the skill files by hand.
- Some skills (youtube-data, nanobanana) bundle Python scripts that need their `requirements.txt` installed and API credentials.

## Related

- [DonnFelker Plugin Marketplace - Dev Workflow Skills Setup](/hermes/skills/catalog/donnfelker-plugin-marketplace-setup)
- [Skill Stack - Context Engineering Skills Setup](/hermes/skills/catalog/skill-stack-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)
- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install by plugin (Creator Stack, Scheduler) rather than chasing individual listing names that may have drifted.
- Enable marketplace auto-update so new plugins and fixes arrive without manual pulls.
- Keep the YouTube Data API key in an environment variable, never in a prompt.
- Use the `voice` skill as a shared personality invoked by other skills rather than calling it standalone.
- Review `youtube-data` and `nanobanana` scripts before first run; both execute Python from the repository.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
