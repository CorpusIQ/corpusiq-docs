---
title: "AI Video Generator - Seedance 2.0 Prompt Skills Setup"
description: "rediumvex/ai-video-generator-claude: 1.5K combined installs across 10 listings; Claude skills that generate studio-quality Seedance 2.0 video prompts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rediumvex-ai-video-generator-claude-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "prompt engineering", "seedance"]
---

# AI Video Generator - Setup Guide

**Source:** [rediumvex/ai-video-generator-claude](https://www.skills.sh/rediumvex/ai-video-generator-claude) via skills.sh - 1.5K combined installs across 10 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 553 stars, MIT license, `main` branch, last pushed 2026-08-11, one skill per folder under `skills/<NN>-<name>/SKILL.md` with a numbered prefix, 13 files.
**Category:** AI video prompt engineering: Seedance 2.0 video prompts for social and marketing.
**Quality Tier:** 🟢 Green. 10 of 10 sampled skills, 3 scanners each: 30 Pass, 0 Warn, 0 Fail.

rediumvex/ai-video-generator-claude turns Claude into a cinematic video director for Seedance 2.0 on Higgsfield. You describe an idea, and the skill produces a 15 to 25 line production-grade prompt with exact timing, camera angles, lighting and sound design, ready to paste into Higgsfield.

The ten skills split into three lanes: for views (viral hook, faceless channel, podcast visual), for business (SaaS launch, course promo, testimonial story) and for brand (personal brand, luxury aesthetic, before-after, AI avatar). The author ships the same pipeline used to run a 300K-follower Instagram account, so each skill encodes a hook framework, a timeline architecture and a platform-tuning pass rather than a one-off template.

## Installation

The README installs by cloning into your Claude skills folder and carries no `npx skills add` line; the skills.sh listing command is `npx skills add rediumvex/ai-video-generator-claude`.

```bash
cd ~/.claude/skills
git clone https://github.com/rediumvex/ai-video-generator-claude.git ai-video-generator
```

Then use the interactive installer to pick skills:

```bash
cd ai-video-generator
python install.py
python install.py --all
python install.py --list
```

Restart Claude Code after installing. Each skill inside `skills/` is then available as a slash command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| seedance-viral-hook | 178 | Scroll-stopping openers: pattern interrupts, curiosity loops and dopamine triggers. |
| seedance-faceless-channel | 178 | No-face, no-camera content for YouTube, TikTok and Reels. |
| seedance-luxury-aesthetic | 166 | Chanel-level video aesthetic for any brand at zero budget. |
| seedance-saas-launch | 156 | Product videos that look like an Apple keynote. |
| seedance-ai-avatar | 150 | Digital persona content at scale. |
| seedance-podcast-visual | 147 | Turn an audio clip into a cinematic video instead of an audiogram. |
| seedance-personal-brand | 145 | Founder authority content on autopilot. |
| seedance-before-after | 145 | Transformation reveals that get saved and shared. |
| seedance-testimonial-story | 141 | Social proof videos that convert. |
| seedance-course-promo | 140 | Trailers that sell coaching programs and courses. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Video prompts are a sharp example of the gap between a two-line ask and a production output. Seedance 2.0 responds to precise camera language, lighting terminology and per-second timing, so a vague prompt returns vague video. These skills close that gap by encoding the physics of attention, cinematic vocabulary and sound-visual sync into every prompt.

For a Hermes agent asked to produce marketing or social video, this suite is a reusable production vocabulary rather than a template farm. Each skill is a deep framework with a timeline breakdown, camera movement encyclopedia and a material reference system, so the agent reasons about the video instead of filling blanks.

The retention focus is the transferable lesson: every prompt opens with a two-second hook engineered for whether half the audience bounces or most stays, and sound is treated as half the hook rather than an afterthought.

## Usage

| You say | What happens |
|---|---|
| "I need a 10s product launch video for my SaaS app, dark UI, minimal" | Loads seedance-saas-launch and generates a prompt with camera, lighting, sound and timing. |
| "Create a 6s before-after for my client's brand redesign" | Loads seedance-before-after and builds the cold-to-warm contrast arc. |
| "Give me a viral TikTok hook for a faceless finance channel" | Combines seedance-viral-hook and seedance-faceless-channel for a scroll-stopping opener. |
| "Turn this podcast clip into a cinematic video for Reels" | Loads seedance-podcast-visual to transform audio into visual storytelling with kinetic typography. |
| "Make founder authority content on autopilot" | Loads seedance-personal-brand for recurring authority-style prompts. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rediumvex/ai-video-generator-claude/main/skills/01-viral-hook/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/rediumvex/ai-video-generator-claude/main/skills/02-saas-launch/SKILL.md | head -12
```

After cloning, run `python install.py --list` to preview the available skills and confirm each folder carries its SKILL.md before generating.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| seedance-viral-hook | Pass | Pass | Pass |
| seedance-faceless-channel | Pass | Pass | Pass |
| seedance-luxury-aesthetic | Pass | Pass | Pass |
| seedance-saas-launch | Pass | Pass | Pass |
| seedance-ai-avatar | Pass | Pass | Pass |
| seedance-podcast-visual | Pass | Pass | Pass |
| seedance-personal-brand | Pass | Pass | Pass |
| seedance-before-after | Pass | Pass | Pass |
| seedance-testimonial-story | Pass | Pass | Pass |
| seedance-course-promo | Pass | Pass | Pass |

All 10 indexed listings were sampled and every verdict is Pass across all three scanners: 30 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 1,546 combined installs across 10 indexed listings; 553 GitHub stars; MIT; last pushed 2026-08-11. Counts drift over time.
- The skills output prompts, not rendered video; you still need a Higgsfield account and Seedance 2.0 access to produce the clips.
- Repo folder names carry a numbered prefix (01-viral-hook) that differs from the listing names (seedance-viral-hook), so install by hand with the folder paths, not the listing names.
- The README targets Claude Code specifically; other agents would need to copy the skill folders into their own skills directory.
- The skills reflect the author's Seedance 2.0 workflow and may drift as Seedance updates its prompt language.

## Related

- [Ootto Content Skills - Instagram Reels Factory Setup](/hermes/skills/catalog/ootto-content-skills-setup)
- [Creative Strategy Skills - Paid Social Ads Suite Setup](/hermes/skills/catalog/creative-strategy-skills-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Combine seedance-viral-hook with seedance-faceless-channel for scroll-stopping faceless content.
- Run `python install.py --list` first to preview the ten skills before installing everything.
- Treat the two-second hook as the highest-leverage element; every prompt opens with one.
- Sound is half the hook, so review the four-layer sound stack in each generated prompt rather than trimming it.
- Pair seedance-saas-launch with a dark-mode, minimal aesthetic for the cleanest keynote-style output.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
