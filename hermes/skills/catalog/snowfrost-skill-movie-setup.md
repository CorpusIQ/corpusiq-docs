---
title: "skill-movie - AI Film Production Skill Suite Setup"
description: "snowfrost/skill-movie: 0.6K combined installs across 50 listings; AI film production skills for storyboards, VFX and prompt design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/snowfrost-skill-movie-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "film", "storyboard", "vfx"]
---

# skill-movie - Setup Guide

**Source:** [snowfrost/skill-movie](https://www.skills.sh/snowfrost/skill-movie) via skills.sh - 0.6K combined installs across 50 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 21 stars, no LICENSE file, `main` branch, last pushed 2026-12-26, one skill per top-level folder (`<skill>/SKILL.md` plus references, agents and assets), 1,001 files.
**Category:** AI film and video production (storyboards, action choreography, VFX, sound design, worldbuilding, prompt engineering)
**Quality Tier:** 🟠 Orange. 20 of 50 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

skill-movie is a multi-skill repository for AI film and video production, version 1.0.0 by snowfrost. It consolidates eight installed skill packages into 50 installable sub-skills in 13 groups: a portable director workflow (a 70 percent director workflow with 43 specialist sub-skills) plus seven independent packages covering MiniMax H3 prompting, skill evolution, music and mixing, emotion direction, image cleanup, prompt contamination guard, and knowledge distillation.

The suite targets Seedance 2.0, Jimeng SD2 and MiniMax H3 video models, with specialists for storyboarding, action choreography, VFX, continuity, worldbuilding, sound, and prompt quality control. The repository is documented in Chinese; the skill names and technical vocabulary are English.

## Installation

Install one skill by name, or all of them via the cross-platform scripts:

```bash
npx skills add snowfrost/skill-movie@ai-video-output-review
```

The director workflow is best installed as a full set, because a standalone director-workflow-70 can only plan and draft; delivering complete video prompts needs the general layer (director-workflow-70, cinematic-audiovisual-language, professional-storyboard-director, ai-material-realism, cinematic-music-sound-design and ai-video-prompt-preflight) plus a platform compiler (seedance-20, jimeng-sd2-prompting or minimax-h3-prompting) side by side in one skills root. To install everything:

```bash
bash install.sh
```

The scripts copy into `~/.workbuddy/skills/` and skip existing same-name folders; PowerShell users run `powershell -ExecutionPolicy Bypass -File install.ps1`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| action-choreography-reference | 39 | Mandatory action-physics baseline for fights, chases, weapons and martial-arts storyboards. |
| cinematic-audiovisual-language | 35 | Mandatory baseline for formal audiovisual language: shot function, size, angle, staging and editing. |
| professional-storyboard-director | 26 | Storyboard owner for film tasks: shot lists, beat maps and AI-video-ready shot plans. |
| high-tension-shot-design | 18 | Add visual tension through shot size, camera angle, composition and editing rhythm. |
| action-rhythm-editing | 18 | Rhythm and editing baseline for action: pacing, hit-stop, slow motion and music sync. |
| screenwriting-story-craft | 17 | Write screenplay units: loglines, beat sheets, scenes, action lines and dialogue. |
| cinema-language-atlas | 17 | Research and apply reusable film-language knowledge for shot breakdowns and prompts. |
| master-shot-camera-planning | 16 | Build a scene's camera plan from indispensable master shots first. |
| character-continuity-bible | 16 | Continuity layer for recurring characters, costumes, props and locations. |
| score-and-mix-picture | 15 | Analyze a locked edit, derive music and SFX spotting, and deliver a full mix. |
| cinematic-vfx-director | 15 | Design, route and audit cinematic VFX for AI video and film prompts. |
| ai-material-realism | 15 | Baseline for every visual prompt: physically believable material and light vocabulary. |
| shot-information-progression | 14 | Design and audit shot-to-shot information progression before polish. |
| production-design-worldbuilding | 14 | Coherent production design and worldbuilding for AI images and videos. |
| cinematic-music-sound-design | 14 | Mandatory sound layer: film score, ambience, foley, impacts and AI music prompts. |
| visual-style-aesthetic-direction | 12 | Direct advanced visual style and aesthetic systems across media. |
| video-structure-design | 12 | Design macro video structure: hook, retention curve, beat order and payoff. |
| ai-video-prompt-director | 12 | Plan AI video creative work in director or set mode and route to specialists. |

The remaining 32 indexed listings range from 8 to 11 installs.

## Why This Matters for Hermes Agents

Generative video is easy to ask for and hard to direct: a weak prompt produces generic shots, broken continuity and effects that hide the action. This suite encodes film craft as small, composable specialists, so an agent gets a mandatory baseline for audiovisual language, material realism and sound rather than inventing it per project.

The mandatory-stack design is the reusable idea for builders: a few baseline skills every substantial task loads, a platform compiler selected per target model, and scenario specialists added only when needed. That keeps context lean while still covering the cases where a "cinematic but empty" shot needs a real information delta.

The suite also closes the loop with QA skills (ai-video-output-review, prompt-contamination-guard) that inspect a render and clean leaked context from prompts before another generation run.

## Usage

| You say | What happens |
|---|---|
| "Storyboard a fight scene for Seedance" | Loads professional-storyboard-director and action-choreography-reference for the shot plan. |
| "Make this video prompt feel real" | Loads ai-material-realism and rewrites the prompt in physical material and light vocabulary. |
| "Design the world for my short film" | Loads production-design-worldbuilding and builds rules for locations, props and costumes. |
| "Add tension to my action shots" | Loads high-tension-shot-design and reworks size, angle and editing rhythm. |
| "Score and mix my locked edit" | Loads score-and-mix-picture and delivers timecoded music and SFX to picture. |
| "Review my render before I iterate" | Loads ai-video-output-review and inspects the frames against the prompt and references. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/snowfrost/skill-movie/main/action-choreography-reference/SKILL.md | head -8
```

After installing, check the skill directory is present under the agent's skills root and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| action-choreography-reference | Pass | Pass | Warn |
| cinematic-audiovisual-language | Pass | Pass | Pass |
| professional-storyboard-director | Pass | Pass | Pass |
| high-tension-shot-design | Pass | Pass | Warn |
| action-rhythm-editing | Pass | Pass | Pass |
| screenwriting-story-craft | Pass | Pass | Warn |
| cinema-language-atlas | Pass | Pass | Warn |
| master-shot-camera-planning | Pass | Pass | Pass |
| character-continuity-bible | Pass | Pass | Pass |
| score-and-mix-picture | Pass | Pass | Pass |
| cinematic-vfx-director | Pass | Pass | Pass |
| ai-material-realism | Pass | Pass | Pass |
| shot-information-progression | Pass | Pass | Pass |
| production-design-worldbuilding | Pass | Pass | Warn |
| cinematic-music-sound-design | Pass | Pass | Pass |
| visual-style-aesthetic-direction | Pass | Pass | Pass |
| video-structure-design | Pass | Pass | Pass |
| ai-video-prompt-director | Pass | Pass | Fail |
| reference-hunting-board | Pass | Pass | Warn |
| performance-scene-director | Pass | Pass | Pass |

The sample covers 20 of 50 indexed listings, with 53 Pass, 6 Warn and 1 Fail across the three scanners. The single Fail is ai-video-prompt-director (Snyk); the six Warn cells are Snyk findings on action-choreography-reference, high-tension-shot-design, screenwriting-story-craft, cinema-language-atlas, production-design-worldbuilding and reference-hunting-board. The other 30 listings were not sampled.

## Limitations

- Snapshot data, verified 2027-01-01: 627 combined installs across 50 indexed listings; 21 GitHub stars; no LICENSE file; last pushed 2026-12-26. Counts drift over time.
- The repository has no root LICENSE; two subskills (seedance-20 and longform-skill-distiller) ship their own LICENSE files, so treat the suite's licensing as mixed until you review each folder.
- Only 20 of the 50 indexed listings carry a sampled security verdict; the rest are unreviewed here.
- The repository README is written in Chinese; English-speaking users should rely on the per-skill SKILL.md frontmatter and the repository structure.
- Install counts are all under 40, so the suite is early and community-scale rather than widely adopted.

## Related

- [Film Production Team Skills - AI Film Pipeline Setup](/hermes/skills/catalog/changhochien-film-production-team-skills-setup)
- [AI Storyboard - Film Storyboarding Agent Skills Setup](/hermes/skills/catalog/rainlib-ai-storyboard-setup)
- [Shot Director - Kling 4.0 AI Video Planning Setup](/hermes/skills/catalog/joshpocock-shot-director-setup)
- [OpenFilm - AI Video Agent for Coding Agents Setup](/hermes/skills/catalog/openfilm-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the general layer plus one platform compiler (seedance-20, jimeng-sd2-prompting or minimax-h3-prompting) together, or the director workflow can only plan.
- Pick the compiler by target platform: Jimeng SD2 for jimeng-sd2-prompting, Seedance 2.0 for seedance-20, MiniMax H3 for minimax-h3-prompting.
- Use ai-material-realism on every visual prompt, even when the user does not mention texture.
- Run ai-video-output-review on a render before iterating, so retries fix measured defects instead of guessing.
- Keep install.sh out of the source directory; it copies into the skills root and skips existing folders.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
