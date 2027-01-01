---
title: "Film Production Team Skills - AI Film Pipeline Setup"
description: "changhochien/film-production-team-skills: 1.0K combined installs across 13 listings; AI film production skills from script to final cut."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/changhochien-film-production-team-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "film", "video production"]
---

# Film Production Team Skills - Setup Guide

**Source:** [changhochien/film-production-team-skills](https://www.skills.sh/changhochien/film-production-team-skills) via skills.sh - 1.0K combined installs across 13 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-03-24, 13 skills each as a top-level `<name>/SKILL.md` folder with references, scripts and templates, 38 files.
**Category:** Film and video production (scriptwriting, cinematography, editing, AI image and video generation)
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 39 Pass, 0 Warn, 0 Fail.

changhochien's film-production-team-skills models a full film crew as 13 Claude Code skills, one per production role: script, producer, production manager, director, DP, first AD, gaffer, sound mixer, script supervisor, editor, image generator, video generator and a team orchestrator. The README lays out a pipeline from concept through script, scenes, images, video, edit and delivery.

Each skill carries a SKILL.md plus role-specific references, scripts and templates (shot lists, call sheets, budget trackers). Image and video generation skills use MiniMax, and the orchestrator coordinates the end-to-end flow. The repository is small (2 stars, no LICENSE file) and last pushed 2026-03-24, so treat it as a starting point rather than a production-ready suite.

## Installation

Install all skills to Claude Code, clone to the global skills directory, or copy to a project:

```bash
npx skills add changhochien/film-production-team-skills --agent claude-code
```

```bash
git clone https://github.com/changhochien/film-production-team-skills.git ~/.claude/skills/film-production-team
```

```bash
cp -r film-* /path/to/project/.claude/skills/
```

The README also ships slash commands per role (/script, /block, /image, /video, /call-sheet, /assemble) and role scripts (generate_call_sheet.py, generate_shot_list.py, budget_tracker.py). The README prints YOUR_GITHUB_USER as a placeholder; substitute changhochien.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| film-director | 175 | Scene blocking, shot composition and visual storytelling, with image prompts and shot types. |
| film-dp | 121 | Cinematography, lighting design, camera work, lens choice and exposure. |
| film-script-generator | 99 | Write screenplays, scenes, dialogue and story beats into production-ready scripts. |
| film-editor | 82 | Post-production editing, footage organization, pacing and cut assembly, with color and sound. |
| film-script-supervisor | 68 | Continuity, dialogue tracking, script notes and scene analysis. |
| film-gaffer | 67 | Lighting setup, electrical management, grip coordination and equipment. |
| film-team-orchestrator | 63 | End-to-end production pipeline coordination from concept to final edit. |
| film-sound-mixer | 59 | Audio recording, boom operation, sound design and dialogue quality. |
| film-image-generator | 59 | Scene images, concept art and storyboards via MiniMax. |
| film-producer | 57 | Budget management, production oversight, scheduling and team coordination. |
| film-video-generator | 56 | Video clips, motion sequences and scene animations via MiniMax. |
| film-production-manager | 53 | Logistics, resource allocation, vendor coordination and budget tracking. |
| film-first-ad | 53 | Call sheets, daily scheduling, crew coordination and production logistics. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

A film pipeline is a sequence of specialized roles that hand work down a chain, which maps cleanly onto a set of agent skills. This suite gives a Hermes agent one skill per role, so a request like "make a short film" decomposes into script, shot list, reference images, video clips, assembly and final cut without the agent improvising the whole workflow.

The role split is the useful part for builders: each skill has its own references, scripts and templates (shot lists, call sheets, budget trackers), so the agent produces structured artifacts instead of prose. The orchestrator skill wraps the roles into a single pipeline for end-to-end runs.

Generation is where the real cost sits: the image and video generators call MiniMax, so a budget-aware agent should approve stills and shot lists before spending on renders. The rest of the roles (director, DP, editor, sound, script supervisor) are planning and post-production work that runs without any generation spend.

## Usage

| You say | What happens |
|---|---|
| "Write a screenplay about a heist" | Loads film-script-generator and produces scenes, dialogue and story beats. |
| "Block this scene and list the shots" | Loads film-director and returns shot types and a generated shot list. |
| "Generate reference images for the storyboard" | Loads film-image-generator and creates concept art via MiniMax. |
| "Make a call sheet for Tuesday's shoot" | Loads film-first-ad and builds a call sheet from date, scenes and location. |
| "Cut the raw takes into a final edit" | Loads film-editor and assembles the timeline with color and sound. |
| "Run the whole pipeline end to end" | Loads film-team-orchestrator and coordinates script to delivery. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/changhochien/film-production-team-skills/main/film-director/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/changhochien/film-production-team-skills/main/film-script-generator/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and run `./validate-skills.sh` if you cloned the repository. Note the skills live at the repository top level, not under a skills/ directory.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| film-director | Pass | Pass | Pass |
| film-dp | Pass | Pass | Pass |
| film-script-generator | Pass | Pass | Pass |
| film-editor | Pass | Pass | Pass |
| film-script-supervisor | Pass | Pass | Pass |
| film-gaffer | Pass | Pass | Pass |
| film-team-orchestrator | Pass | Pass | Pass |
| film-sound-mixer | Pass | Pass | Pass |
| film-image-generator | Pass | Pass | Pass |
| film-producer | Pass | Pass | Pass |
| film-video-generator | Pass | Pass | Pass |
| film-production-manager | Pass | Pass | Pass |
| film-first-ad | Pass | Pass | Pass |

The sample covers 13 of 13 indexed listings, with 39 Pass, 0 Warn and 0 Fail across the three scanners. All three scanners pass on every skill. The repository has no LICENSE file in the tree despite the README labeling the project MIT, so confirm licensing before reuse.

## Limitations

- Snapshot data, verified 2027-01-01: 1,012 combined installs across 13 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-03-24. Counts drift over time.
- The GitHub repository metadata reports no license and the tree has no LICENSE file, while the README's License section says MIT; treat the licensing as unresolved rather than assuming MIT.
- The repository is small (2 stars) and dormant (last pushed 2026-03-24); treat it as a starting point, not a production suite.
- The README's install commands use a YOUR_GITHUB_USER placeholder; substitute the real owner changhochien.
- Image and video generation call MiniMax, which costs credits; approve stills and shot lists before generating.
- The skills live at the repository top level (film-director/, film-dp/), not under a shared skills/ directory.

## Related

- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup)
- [Video Editor Skills - DaVinci Resolve Edit Suite Setup](/hermes/skills/catalog/appariciojunior-video-editor-skills-setup)
- [Motion Graphics Skills - Code-Driven Motion Studio Setup](/hermes/skills/catalog/immamdouhaboammar-motion-graphics-skills-setup)
- [Claude Video Skills - Motion Graphics Film Setup](/hermes/skills/catalog/neelshah1810-claude-video-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the pipeline in stages (script, then stills, then video) and approve each stage before the next.
- Ask for the role, not the skill name; the agent picks director, DP or editor from the task.
- Use the bundled scripts (generate_shot_list.py, generate_call_sheet.py, budget_tracker.py) for structured artifacts.
- Approve the storyboard before calling the MiniMax image and video generators to keep spend low.
- The orchestrator is for full runs; for a single deliverable, load just the role you need.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
