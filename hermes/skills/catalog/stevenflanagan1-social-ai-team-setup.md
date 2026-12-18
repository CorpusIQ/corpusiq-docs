---
title: "Social AI Team - Social Media Skills Setup"
description: "stevenflanagan1/social-ai-team: 0.6K combined installs across 9 listings; a complete AI social media team for SMBs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/stevenflanagan1-social-ai-team-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "content marketing", "smb"]
---

# Social AI Team - Setup Guide

**Source:** [stevenflanagan1/social-ai-team](https://www.skills.sh/stevenflanagan1/social-ai-team) via skills.sh - 0.6K combined installs across 9 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 292 stars, no LICENSE file, `main` branch, last pushed 2026-11-09, skills at `skills/<name>/SKILL.md` with reference files (18 files).
**Category:** Social media / content marketing
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 21 Pass, 6 Warn, 0 Fail.

Social AI Team is a set of Claude Code skills that work together as a complete social media team for small and medium businesses. Each skill is a specialist, and together they run the full workflow from brand setup to platform-native content creation to scheduling and monthly performance review. skills.sh indexes nine of the ten skills in the repo.

The pipeline is layered. social-media-manager orchestrates everything, brand-onboarding and content-calendar form the foundation, caption-writer and the platform specialists (threads-writer, x-writer, and the unindexed linkedin-writer) create content, social-creative-designer makes visuals, publisher schedules via Blotato, and social-performance-review closes the loop with a monthly report that feeds the next calendar.

## Installation

The README installs by cloning the repo and running an installer script; it carries no `npx skills` line. The skills.sh listing command is:

```bash
npx skills add stevenflanagan1/social-ai-team
```

The README's own install path copies all 10 skills into `~/.claude/skills/`:

```bash
git clone https://github.com/stevenflanagan1/social-ai-team.git
cd social-ai-team
bash install.sh   # Windows: install.bat
```

Several skills use MCP tools that work in baseline mode without them. Playwright and Nano Banana are needed for the core workflow (brand evidence capture and image generation); Blotato is optional and only needed to schedule posts directly. Stop-Motion Reels additionally need `pip install imageio[ffmpeg]`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threads-writer | 72 | Writes Threads-native posts, short and opinion-led, enforcing the 500 character limit; supports standalone posts and threads. |
| content-calendar | 71 | Builds a month of social post ideas into a structured content calendar with topics, formats, angles, and visual direction. |
| social-performance-review | 70 | Monthly performance review of post-level and account-level data, producing a client-ready report and recommendations. |
| social-media-manager | 70 | Orchestrates the full SMB social workflow across foundation, content creation, and distribution layers. |
| caption-writer | 70 | Writes on-brand captions with hooks, body copy, CTAs, and hashtags for Instagram, LinkedIn, Facebook, TikTok, and X. |
| brand-onboarding | 70 | Captures a client's visual identity, content patterns, audience, and goals; writes context/brand-style.md as the shared foundation. |
| social-creative-designer | 69 | Produces on-brand visuals in four modes: Generate, Composite, Brand, and Stop-Motion Reel. |
| publisher | 67 | Schedules approved content across platforms via Blotato MCP and generates infographic-style visuals. |
| x-writer | 61 | Writes X-native posts and threads, enforcing the 280 character limit with a count on every post. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

This is a well-scoped example of multi-skill orchestration: one orchestrator skill routes work across specialist skills, and each skill reads and writes shared context files so state flows through the pipeline. brand-onboarding writes `brand-style.md`, content-calendar writes `content-calendar.md`, and every content skill reads both, which is a clean pattern for Hermes builders composing several skills into one workflow.

The human-in-the-loop design is the practical strength. The orchestrator inserts pause-and-approve gates at every handoff, and the publisher confirms the full schedule before submitting anything. For client-facing SMB work, that gating prevents an agent from publishing unapproved content.

The optional MCP layer is also instructive: baseline mode works without any MCP server, and Playwright, Nano Banana, Blotato, Firecrawl, and SerpApi each unlock one specific capability. That modularity keeps the install lightweight while leaving room to add tooling later.

## Usage

| You say | What happens |
|---|---|
| "Set up social for my client" | Runs social-media-manager, which detects no brand file and starts brand-onboarding first. |
| "Build this month's content calendar" | Loads content-calendar and writes a month of post ideas to context/content-calendar.md. |
| "Write captions for these posts" | Loads caption-writer and produces on-brand captions with hooks, body copy, CTAs, and hashtags. |
| "Make visuals for this product photo" | Loads social-creative-designer and generates a composite scene with the client's product anchored. |
| "Schedule everything I approved" | Loads publisher, checks the Blotato connection, confirms the schedule, and submits. |
| "Review how last month performed" | Loads social-performance-review and produces a report that feeds next month's calendar. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/stevenflanagan1/social-ai-team/main/skills/brand-onboarding/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/stevenflanagan1/social-ai-team/main/skills/social-media-manager/SKILL.md | head -12
```

Three skills bundle reference files: `content-mix-guide.md` for content-calendar, `hook-library.md` for caption-writer, and `benchmarks.md` for social-performance-review.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threads-writer | Pass | Pass | Warn |
| content-calendar | Pass | Pass | Warn |
| social-performance-review | Pass | Pass | Warn |
| social-media-manager | Pass | Pass | Pass |
| caption-writer | Pass | Pass | Warn |
| brand-onboarding | Pass | Pass | Warn |
| social-creative-designer | Pass | Pass | Pass |
| publisher | Pass | Pass | Pass |
| x-writer | Pass | Pass | Warn |

The sample covers 9 of 9 indexed listings. Six listings carry a Warn on Snyk (threads-writer, content-calendar, social-performance-review, caption-writer, brand-onboarding, x-writer); the other three pass all scanners. The repo also carries no LICENSE file, so treat it as source without an explicit reuse grant.

## Limitations

- Snapshot data, verified 2026-12-18: 620 combined installs across 9 indexed listings; 292 GitHub stars; no LICENSE file; last pushed 2026-11-09. Counts drift over time.
- The repo ships 10 skills including linkedin-writer, but skills.sh indexes only 9; linkedin-writer is absent from the index.
- The README has no explicit license grant; the closing line credits a creator and links to a custom-build site rather than naming a license.
- Branded visuals require the Nano Banana MCP server, and publishing requires Blotato; baseline mode covers everything else.
- Context files are scoped to the working directory, so each client needs its own dedicated folder before running any skill.

## Related

- [Upload-Post Skill - Social Media Uploads Setup](/hermes/skills/catalog/upload-post-upload-post-skill-setup)
- [Self Media Content Workflow - Content Ops Setup](/hermes/skills/catalog/self-media-content-workflow-setup)
- [Pippit Skills - AI Video Generation and Social Publishing](/hermes/skills/catalog/pippit-dev-pippit-skills-setup)
- [Skill Atlas Skills - Social Scraping and Marketing Setup](/hermes/skills/catalog/skillatlas-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run social-media-manager instead of invoking component skills individually; it routes to the right layer and gates every handoff.
- Create a dedicated folder per client and `cd` into it before running any skill so context files stay scoped.
- Enable Playwright and Nano Banana first; they are the two MCP servers the core workflow actually needs.
- Add Blotato only when you want to schedule posts from inside Claude Code; every content skill works without it.
- After a performance review, let social-performance-review update `best-performers.md` so the next month's calendar learns from what worked.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
