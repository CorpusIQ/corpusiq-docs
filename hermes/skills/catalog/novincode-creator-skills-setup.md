---
title: "Creator Skills - Human-Sounding Content Skills Setup"
description: "novincode/creator-skills: 1.2K combined installs across 20 listings; agent skills for content that sounds human: hooks, scripts, story and voice."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/novincode-creator-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "content creation", "copywriting", "video production"]
---

# Creator Skills - Setup Guide

**Source:** [novincode/creator-skills](https://www.skills.sh/novincode/creator-skills) via skills.sh - 1.2K combined installs across 20 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-11-29, one skill per folder (`skills/<name>/SKILL.md` with references and scripts), 124 files.
**Category:** Content creation and video production craft (hooks, scripts, story, voice, visuals, motion, sound)
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

novincode/creator-skills is a set of twenty agent skills for making content that sounds human. They span the whole production chain: research, ideas, hooks, story, scripts, human-sounding writing, voice direction, storyboarding, and the visual crafts of art direction, color, motion, typography and sound design.

The skills are written for Claude Code, Codex and other compatible assistants. The README installs a single skill by name with npx skills add, or the whole suite through the Claude Code plugin marketplace.

## Installation

Install one skill by name, or the whole suite as a Claude Code plugin:

```text
/plugin marketplace add novincode/creator-skills
/plugin install creator@creator-skills
```

```bash
npx skills add novincode/creator-skills --skill hook-craft
```

The README links a full installation guide at docs/install.md for manual setup, full-suite install and updating an existing copy.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| comedy-writing | 139 | Jokes, bits, sketches and comedic scripts that land real laughs instead of polite AI puns. |
| hook-craft | 76 | The opening seconds of a video or post, plus re-hooks that keep viewers from dropping off. |
| story-craft | 74 | A beat sheet where every beat changes something, so content has a spine instead of a fact list. |
| voice-direction | 71 | Voiceover casting and direction with ElevenLabs prompts and TTS settings. |
| script-writing | 71 | Turns a story into a spoken script with visual and sound cues in a production format. |
| human-writing | 64 | Makes scripts, captions and posts sound like a real person instead of an AI. |
| storyboarding | 61 | A shot-by-shot storyboard where every image has a reason to exist. |
| creative-ideation | 61 | Original angles and concepts instead of the first obvious ideas. |
| series-bible | 58 | The single source of truth for a channel's format, voice and look, so episodes feel consistent. |
| sound-design | 57 | Spots the moments that need sound, builds layered SFX, plans music and writes AI-sound prompts. |
| packaging | 55 | The title, thumbnail and first frame that decide whether anyone clicks, plus descriptions, chapters and tags. |
| content-research | 53 | Teardowns of real videos and creators, with evidence-graded patterns and creator profiles. |
| visual-prompting | 52 | Prompts for AI image and video models that produce specific, consistent, non-generic visuals. |
| motion-design | 52 | Timing, easing, springs and the 12 principles turned into frame-exact specs for any tool. |
| color-design | 52 | Palettes with roles, color scripts, grades and contrast checks in real numbers. |
| creator | 47 | Runs a content project end to end like a showrunner, routing each step to the right specialist skill. |

The remaining 4 indexed listings range from 35 to 46 installs.

## Why This Matters for Hermes Agents

Creator Skills is aimed at the most common failure in AI-written content: it sounds written by a machine. Each of the twenty skills encodes one slice of professional craft, from writing hooks that earn the click to directing a voice that does not sound flat, so an agent gets a standard to meet instead of a generic "make it better".

The suite is structured as specialists routed by a showrunner. The creator skill runs a project end to end and hands each step to the right skill, which means a Hermes agent can hold a whole production without losing the consistency that usually breaks when tasks are delegated.

The skills are grounded and testable rather than vibes: a prose checker flags AI tells, a palette checker measures contrast in real numbers, and a motion calculator returns timing values. That is the difference between "sounds human" as a wish and as a check.

## Usage

| You say | What happens |
|---|---|
| "Make me content about my product" | Loads creator and runs the project end to end, routing each step to the right specialist skill. |
| "Write a hook that stops the scroll" | Loads hook-craft and returns openings that earn the title's promise. |
| "This script sounds like an AI wrote it" | Loads human-writing and de-slops the copy, then runs the prose checker. |
| "Give me a shot list for this script" | Loads storyboarding and turns the script into a shot-by-shot plan. |
| "Cast the voice for this ad" | Loads voice-direction and marks up the script with ElevenLabs-ready direction. |
| "Why did this video go viral" | Loads content-research and produces a structured teardown of hooks, structure, pacing and audio. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/novincode/creator-skills/main/skills/creator/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/novincode/creator-skills/main/skills/hook-craft/SKILL.md | head -8
```

After installing, ask the assistant to use a skill by name and show it the actual premise, draft or frame you are working on.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| comedy-writing | Pass | Pass | Pass |
| hook-craft | Pass | Pass | Pass |
| story-craft | Pass | Pass | Pass |
| voice-direction | Pass | Pass | Pass |
| script-writing | Pass | Pass | Pass |
| human-writing | Pass | Pass | Pass |
| storyboarding | Pass | Pass | Pass |
| creative-ideation | Pass | Pass | Pass |
| series-bible | Pass | Pass | Pass |
| sound-design | Pass | Pass | Pass |
| packaging | Pass | Pass | Pass |
| content-research | Pass | Pass | Warn |
| visual-prompting | Pass | Pass | Warn |
| motion-design | Pass | Pass | Pass |
| color-design | Pass | Pass | Pass |
| creator | Pass | Pass | Warn |
| prompt-engineering | Pass | Pass | Pass |
| art-direction | Pass | Pass | Warn |
| typography | Pass | Pass | Pass |
| illustration | Pass | Pass | Pass |

The sample covers 20 of 20 indexed listings, with 56 Pass, 4 Warn and 0 Fail across the three scanners. The four Warn cells are all Snyk findings on content-research, visual-prompting, creator and art-direction; no scanner reported a Fail and no skill carries a trust-hub or socket warning.

## Limitations

- Snapshot data, verified 2026-12-28: 1,197 combined installs across 20 indexed listings; 5 GitHub stars; MIT; last pushed 2026-11-29. Counts drift over time.
- All 20 indexed listings were sampled, so there is no unreviewed tail in the security table.
- The repo also holds four internal .claude/skills entries (bank-researcher, docs-refresher, skill-author, skill-evaluator) that are not indexed listings.
- Several skills are marked alpha in their frontmatter metadata; the repository notes status per skill.
- Install is per-skill by name or as the full Claude Code plugin; manual setup and updates live in docs/install.md.

## Related

- [Storytelling Skills - Psychology-Based Content Setup](/hermes/skills/catalog/yaxeen-storytelling-skills-setup)
- [Human Strongest Director - Content Direction Skill Setup](/hermes/skills/catalog/human-strongest-director-human-strongest-director-skill-setup)
- [TikTok Marketing Skills - Short-Form Content Setup](/hermes/skills/catalog/sergebulaev-tiktok-skills-setup)
- [Self Media Content Workflow - Content Ops Setup](/hermes/skills/catalog/self-media-content-workflow-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the one job in front of you; install a single skill by name with --skill.
- Let creator route the project so you get the right specialist without naming it.
- Give each skill the actual premise, draft or frame to work from, not a vague request.
- Save your taste in a .creator profile so future runs match what you liked.
- Read scripts aloud and send notes back; that is the built-in quality loop.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
