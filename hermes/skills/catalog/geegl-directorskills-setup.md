---
title: "DirectorSkills - Cinematic Technique Library Setup"
description: "geegl/directorskills: 2.7K combined installs across 96 listings; distilled filmmaking skills for directing, cinematography, color, sound and story."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/geegl-directorskills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "filmmaking", "cinematography", "color grading", "video production"]
---

# DirectorSkills - Setup Guide

**Source:** [geegl/directorskills](https://www.skills.sh/geegl/directorskills) via skills.sh - 2.7K combined installs across 96 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 99 stars, MIT license, `main` branch, last pushed 2026-06-08, skills under `output/books/<book>/<skill>/SKILL.md` (353 files).
**Category:** Film / video production knowledge
**Quality Tier:** 🟢 Green. 20 of 96 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

DirectorSkills distills ten filmmaking textbooks into a library of executable AI skills, one SKILL.md per technique. Each skill follows a six-part structure (Reading, Interpretation, Immediate Action, Adaptive Application, Execution, Boundary) and pairs with a test-prompts.json that lists should-trigger and should-not-trigger cases. The source books are in Chinese, and most SKILL.md description and trigger text is written in Chinese.

The catalog spans the full production chain: story structure, directing, shot design, lighting and cinematography, color grading, scene transitions and sound design, drawn from standard works such as Save the Cat, Shot by Shot and the DaVinci Resolve coloring manual. The README reports a Darwin quality audit score of 8.9/10 across 98 skills and routing tests passing 659/659.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add geegl/directorskills
```

The README instead describes a manual workflow: clone the repository and read the self-contained SKILL.md files under `output/books/`:

```bash
git clone https://github.com/geegl/directorskills.git
cd directorskills
```

Each skill is a standalone SKILL.md that can be dropped into an agent skills directory or loaded as a prompt template.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| color-grading-shot-matching | 76 | Make multiple shots in one scene look consistent by matching contrast, color and saturation. |
| cinematography-180-degree-rule | 59 | Apply the 180-degree rule: axis, screen direction and which side of the line the camera sits on. |
| color-grading-skin-tone-vectorscope | 58 | Use the skin-tone vectorscope as a color-balance baseline; all skin tones fall in a narrow wedge around the I-bar. |
| color-grading-look-development | 55 | Build a creative look by separating technical correction from stylization across primary and secondary grades. |
| cinematography-light-direction-mood | 54 | Shape drama and mood with light direction: side light, back light and key position. |
| cinematography-three-point-lighting | 46 | Set up three-point lighting with key, fill and back light, ratios and placement. |
| color-grading-primary-workflow | 41 | Run a primary grade: contrast (Lift/Gamma/Gain) first, then color balance, then saturation, iterating. |
| color-grading-contrast-before-color | 39 | Adjust contrast before color, since color-balance controls depend on the tonal ranges contrast changes. |
| cinematography-hard-soft-light | 38 | Choose hard versus soft light by shadow edge and source size. |
| cinematography-zone-system | 36 | Place tones by zone against 18% middle gray to make objects read brighter or darker. |
| color-grading-color-temperature | 35 | Correct color temperature and mixed warm/cool light sources. |
| cinematography-master-scene | 35 | Plan the master scene method: shot order, coverage strategy and safety shots. |
| color-grading-memory-colors | 34 | Diagnose skin-tone or sky-color problems using audience memory of colors as a calibration anchor. |
| shot-still-vs-motion-decision | 33 | Decide when a character's decision should hold still versus move, treating the decision as a turning point. |
| shot-camera-choreography | 33 | Choreograph actor blocking and camera movement so both move together. |
| directing-dramatic-irony | 33 | Build dramatic irony: the audience knows what the character does not, creating suspense over surprise. |
| color-grading-log-workflow | 33 | Grade Log footage: whole-image Offset first, then tonal zones, normalize with a LUT, then fine-tune. |
| cinematography-back-lighting | 33 | Use back light and rim light to separate the actor from the background. |

The remaining 78 indexed listings range from 21 to 32 installs.

## Why This Matters for Hermes Agents

Creative and video workflows increasingly route through agents that generate shots, grades and cuts, but most models know film technique as vibes rather than method. DirectorSkills gives the agent a structured, citable knowledge base: each skill names its source book and chapter, states when not to use the technique, and lists common failure modes.

That boundary section is the differentiator. A lighting skill that also says when the answer is really a color problem stops the agent from confidently applying the wrong fix, which is the exact failure most creative agents fall into.

For builders, the format is worth copying even outside film: six sections, paired trigger tests, and cross-references between skills make a knowledge library that agents can actually route on.

## Usage

| You say | What happens |
|---|---|
| "These two shots don't match" | Applies shot matching: contrast, then color, then saturation, then checks for anomalies. |
| "Set up a dramatic interview scene" | Uses three-point lighting plus light-direction mood to place key, fill and back light. |
| "The skin tones look wrong" | Checks the vectorscope wedge around the I-bar and corrects against the skin-tone baseline. |
| "This Log footage needs a grade" | Runs the Log workflow: Offset, tonal zones, LUT normalization, then fine-tune. |
| "Where should the camera sit for this dialogue?" | Applies the 180-degree rule and axis-of-action to place the camera. |
| "Add tension to this reveal" | Uses dramatic irony and the still-versus-motion decision to time the reveal. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/geegl/directorskills/main/output/books/color-grading/color-grading-shot-matching/SKILL.md | head -12
```

Each skill sits at `output/books/<book>/<skill-slug>/SKILL.md` with a companion `test-prompts.json`. Browsing `output/books/` locally is the fastest way to confirm the current roster, since the skill descriptions are written in Chinese.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| color-grading-shot-matching | Pass | Pass | Pass |
| cinematography-180-degree-rule | Pass | Pass | Pass |
| color-grading-skin-tone-vectorscope | Pass | Pass | Pass |
| color-grading-look-development | Pass | Pass | Pass |
| cinematography-light-direction-mood | Pass | Pass | Pass |
| cinematography-three-point-lighting | Pass | Pass | Pass |
| color-grading-primary-workflow | Pass | Pass | Pass |
| color-grading-contrast-before-color | Pass | Pass | Pass |
| cinematography-hard-soft-light | Pass | Pass | Pass |
| cinematography-zone-system | Pass | Pass | Pass |
| color-grading-color-temperature | Pass | Pass | Pass |
| cinematography-master-scene | Pass | Pass | Pass |
| color-grading-memory-colors | Pass | Pass | Pass |
| shot-still-vs-motion-decision | Pass | Pass | Pass |
| shot-camera-choreography | Pass | Pass | Pass |
| directing-dramatic-irony | Pass | Pass | Pass |
| color-grading-log-workflow | Pass | Pass | Pass |
| cinematography-back-lighting | Pass | Pass | Pass |
| shot-design-continuity-composition | Pass | Pass | Pass |
| directing-reaction-over-action | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings, all clean: 60 Pass across the three scanners with no Warn or Fail. This is a documentation-only library with no executable code in the skill layer, which matches the clean record.

## Limitations

- Snapshot data, verified 2026-12-20: 2,712 combined installs across 96 indexed listings; 99 GitHub stars; MIT license; last pushed 2026-06-08. Counts drift over time.
- The skill descriptions and trigger text are written in Chinese; the Use For cells above are English summaries translated from those descriptions.
- The install index lists 96 skills while the README describes 98 total (97 distilled plus one cross-book reference); a few indexed names may not map one-to-one to the current tree.
- The library ships no executable code, so it carries no runtime risk, but it also provides no verification tooling beyond the bundled test-prompts.json files.
- The repository is a distillation of copyrighted textbooks; it contains methodology and citations, not the original book content.

## Related

- [Drama Skills - AI Short Drama Production Suite](/hermes/skills/catalog/drama-skills-setup)
- [Cron Design Workflow - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/cron-design-workflow-setup)
- [Deno Skills - Official Deno Development Suite](/hermes/skills/catalog/deno-skills-setup)
- [Frontend Design Skills - UI Composition and UX Review](/hermes/skills/catalog/hueyexe-frontend-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's Boundary section first: it names the failure modes and the adjacent skill that owns the adjacent problem.
- Use the bundled test-prompts.json to smoke-test routing before wiring a skill into an agent loop.
- Follow `related_skills` cross-references (composes-with, contrasts-with) to discover adjacent techniques the current task may need.
- Prefer the master-scene and shot-design skills together when planning coverage for a scene.
- The `scripts/skill_router.py` in the repo is the reference router if you want to match user input against skill triggers yourself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
