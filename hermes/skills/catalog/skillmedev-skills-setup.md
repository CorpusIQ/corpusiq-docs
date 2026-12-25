---
title: "Skill Me Skills - Open Skill Catalog Setup"
description: "skillmedev/skills: 0.6K combined installs across 94 listings; 482 portable MIT-licensed SKILL.md files for research, writing, design and ops."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skillmedev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "open catalog", "research", "writing", "design"]
---

# Skill Me Skills - Setup Guide

**Source:** [skillmedev/skills](https://www.skills.sh/skillmedev/skills) via skills.sh - 0.6K combined installs across 94 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 31 stars, MIT license, `main` branch, last pushed 2026-10-13, one portable `SKILL.md` per skill under `skills/<name>/`, 484 files.
**Category:** General-purpose agent skills: research, writing, design, planning and ops
**Quality Tier:** 🟡 Yellow. 20 of 94 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

skillmedev/skills is the open Skill Me catalog: 482 portable, MIT-licensed SKILL.md files covering research, writing, design, planning, business ops, engineering and personal productivity. Every skill is plain-text instructions in the open SKILL.md format that runs in Claude Code, Cursor, Gemini CLI and Codex, and via the Skill Me MCP in Claude and ChatGPT.

The catalog is broad rather than deep: most listings carry only a handful of installs, but each skill is a self-contained, reviewable file you can read before installing. The highest-install listings cluster around research, video, design and writing.

## Installation

```bash
npx skills add SkillMedev/skills
```

Install one skill as files for Codex, Cursor or Claude Code:

```bash
npx @skillme/cli add <slug> --target all
```

Or connect Skill Me once and ask for any skill by name in Claude, ChatGPT, Codex or Cursor. To install manually, copy any `skills/<slug>/SKILL.md` into `.agents/skills/`, `.cursor/skills/` or `.claude/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| print-layout | 79 | Prepares a design for commercial print with bleed, safe zones, CMYK color and a prepress checklist through PDF/X export. |
| video-storyboard | 27 | Plans a demo or launch video as a beat sheet and shot list before animating, with per-scene pacing and duration. |
| stock-photo-finder | 24 | Picks the best stock library and crafts the search for a real photo, covering free, boutique and editorial sources. |
| language-learning | 24 | Coaches a language learner with a CEFR-targeted plan built on comprehensible input, spaced repetition and speaking practice. |
| youtube-script-writer | 23 | Writes retention-engineered long-form YouTube scripts on a hook/body/payoff architecture with B-roll cues. |
| visual-asset-curation | 22 | Art-directs a set of stock images so they look intentional and on-brand, with a color-grade pass to unify the set. |
| kinetic-typography | 20 | Puts text in motion the right way: title cards, animated captions, lower-thirds and word-by-word reveals. |
| deep-research | 18 | Runs a multi-source research process with cross-checking and delivers a cited brief with confidence levels and gaps. |
| research-synthesis | 17 | Turns many sources into a decision-ready synthesis with clustered themes, tensions and implications. |
| study-system | 13 | Converts a syllabus into an evidence-based study plan with spaced repetition and active recall prompts. |
| story-structure-architect | 12 | Plots a novel or screenplay's macro arc, act beats, tension curve and setups/payoffs without writing the prose. |
| narration-script | 12 | Writes spoken voiceover for a tutorial, phrased for the ear and synced one-instruction-per-action. |
| visual-hierarchy | 11 | Diagnoses and fixes visual hierarchy with ranked levers: size, weight, color, position and whitespace. |
| sound-and-music-sync | 11 | Scores a video like an editor: beat-match cuts, land SFX, pace the voiceover and duck music under it. |
| jira-ticket-writer | 11 | Writes ready-to-build Jira stories with Given/When/Then criteria, subtasks and story-point guidance. |
| brand-naming | 10 | Generates twenty-plus name candidates across five naming archetypes with linguistic and memorability checks. |

The remaining 78 indexed listings range from 2 to 9 installs.

## Why This Matters for Hermes Agents

This catalog is a library of small, single-purpose skills an agent can pull per job instead of a monolithic prompt. The pattern is consistent: each skill names what it does, when to use it, and explicitly when to reach for a neighboring skill instead, so an agent routes to the right tool rather than the first plausible one.

The video and design cluster is especially useful for builders producing marketing and launch material: storyboard, narration, sound, kinetic type and stock curation split a single "make me a video" request into distinct craft stages, each with its own quality bar.

Because every file is a plain-text SKILL.md you can read before installing, the catalog fits a verify-then-trust workflow: grep the file for its "Do NOT use" lines to confirm scope before you hand it to an agent.

## Usage

| You say | What happens |
|---|---|
| "Research this topic in depth" | Loads deep-research and returns a cited brief with confidence levels and gaps. |
| "Get my file print-ready" | Loads print-layout and checks bleed, safe zones and CMYK through PDF/X export. |
| "Plan my launch video" | Loads video-storyboard and returns a beat sheet and shot list before any animation. |
| "Write the voiceover for my tutorial" | Loads narration-script and writes speech synced one-instruction-per-action. |
| "Turn these meeting notes into a Jira story" | Loads jira-ticket-writer and produces a story with acceptance criteria. |
| "Help me name my startup" | Loads brand-naming and returns scored candidates with risk checks. |
| "Synthesize these 20 reports" | Loads research-synthesis and returns clustered themes with tensions and implications. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/skillmedev/skills/main/skills/print-layout/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/skillmedev/skills/main/skills/deep-research/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| print-layout | Pass | Pass | Pass |
| video-storyboard | Pass | Pass | Pass |
| stock-photo-finder | Pass | Pass | Pass |
| language-learning | Pass | Pass | Pass |
| youtube-script-writer | Pass | Pass | Pass |
| visual-asset-curation | Pass | Pass | Pass |
| kinetic-typography | Pass | Pass | Pass |
| deep-research | Pass | Pass | Warn |
| research-synthesis | Pass | Pass | Pass |
| study-system | Pass | Pass | Pass |
| story-structure-architect | Pass | Pass | Pass |
| narration-script | Pass | Pass | Pass |
| visual-hierarchy | Pass | Pass | Pass |
| sound-and-music-sync | Pass | Pass | Pass |
| jira-ticket-writer | Pass | Pass | Pass |
| brand-naming | Pass | Pass | Pass |
| video-hook-writer | Pass | Pass | Pass |
| slide-deck-builder | Pass | Pass | Pass |
| moodboard-builder | Pass | Pass | Pass |
| typography-system | Pass | Pass | Pass |

The sample covers 20 of 94 indexed listings, with 59 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn lands in deep-research (Snyk); the other 74 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 648 combined installs across 94 indexed listings; 31 GitHub stars; MIT; last pushed 2026-10-13. Counts drift over time.
- Only 20 of the 94 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Install counts are low across the board, so the catalog is a breadth play rather than a heavily battle-tested set.
- The README install command uses SkillMedev/skills casing while the skills.sh source is skillmedev/skills.
- Several indexed listings carry display names with spaces and capitalization that differ from their kebab-case skill folders.

## Related

- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [Vibe Building Skills - Design and Marketing Setup Guide](/hermes/skills/catalog/sanky369-vibe-building-skills-setup)
- [iart JavaScript Animation Skills - Code-Drawn Motion](/hermes/skills/catalog/iart-javascript-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing; the "Do NOT use" lines in the frontmatter tell you its exact boundaries.
- Install one skill at a time with `--target all` or copy the single file manually; the full catalog is 482 skills.
- For video work, chain storyboard, narration and sound-and-music-sync in that order instead of asking for everything at once.
- Ask for the outcome, not the skill name; the agent picks the right skill from its description and use-triggers.
- Connect Skill Me once to browse and pull any skill by name without pre-installing files.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
