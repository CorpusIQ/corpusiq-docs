---
title: "Visual Skills - Cinematic Image and Video Prompts"
description: "smixs/visual-skills: 3.3K combined installs across 2 listings; cinematic image and video prompts with model-specific syntax for AI film directing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/smixs-visual-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "video generation", "prompt engineering"]
---

# Visual Skills - Setup Guide

**Source:** [smixs/visual-skills](https://www.skills.sh/smixs/visual-skills) via skills.sh - 3.3K combined installs across 2 indexed listings; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [smixs/visual-skills](https://github.com/smixs/visual-skills), 853 stars, CC-BY-4.0 license, branch main, last pushed 2026-12-06, not archived. The two skills live at video/SKILL.md and image/SKILL.md (not skills/<name>/SKILL.md), each with a references/ directory of model and craft files; the 61-file tree also ships a README.ru.md, vendor logo assets, and a .claude-plugin bundle.

**Category:** Cinematic image and video prompt generation with model-specific syntax.

**Quality Tier:** 🟢 Green. 6 Pass, 0 Warn, 0 Fail across 2 sampled skills.

smixs/visual-skills turns an agent into a working film crew with two Claude Skills. video writes AI video prompts the way a director, screenwriter and editor would; image writes image prompts the way an art director would. Both pick the right model for the task, apply its exact syntax, and return a copy-paste-ready prompt. The distinguishing claim is that dramaturgy comes before syntax: the scene formula, Walter Murch's Rule of Six for where to cut, blocking, camera and light are hard rules loaded before any model file, and prompts are gated on the way out.

The model layer carries exact syntax for named models: Seedance (including the 2.5 production reference), Kling (including 3.0 Turbo and Omni), Veo (including 3.1), Nano Banana 2, and GPT Image 2.5, with Runway, Luma, Pika and Sora covered by a universal-rules layer. The two skills chain: image builds character sheets and keyframes, and video turns them into motion. Both fire on English and Russian triggers, and on prompts that never say "prompt" at all.

## Installation

```bash
npx skills add smixs/visual-skills          # asks where to install, offers both skills
npx skills add smixs/visual-skills -g       # globally, for all projects
npx skills add smixs/visual-skills@video    # just one of the two
npx skills update                           # update to latest
```

The full Creative Agency pack (creative-director, image and video) installs in one command:

```bash
npx skills add https://skills.sh/p/nuK9jo3sTCZGB2Ul
```

As a Claude Code plugin:

```text
/plugin marketplace add smixs/visual-skills
/plugin install visual-skills@visual-skills
```

Manually, copy the two skill directories into your skills folder:

```bash
git clone https://github.com/smixs/visual-skills.git
cp -r visual-skills/video visual-skills/image ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video | 1,721 | Write, improve, audit or split prompts for AI video generators (Seedance, Kling, Veo and more); storyboards, shot lists, camera direction, pacing and retention. |
| image | 1,564 | Write image prompts for Nano Banana and GPT Image 2.5; covers, posters, product shots, storyboards, character sheets, edits and style transfer. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

visual-skills is a worked example of layering craft above syntax in an agent skill. The SKILL.md bodies are thin routers, and the real knowledge lives in reference files the agent is forced to load in order: dramaturgy first, universal rules second, then exactly one model file, then task modules as needed, with a six-point check and a three-detail audit on the way out. That load order is the transferable idea: it stops the agent from treating a model's syntax as the hard part before the shot has a reason to exist. The model files are maintained against official vendor docs, so a builder gets current Seedance 2.5 and Kling 3.0 syntax without tracking ByteDance and Kuaishou changelogs themselves. For builders shipping media features, the retention pass is a concrete pattern: on multi-clip or longer pieces, the skill re-reads the piece from the viewer's side to find where they leave. The license is the main constraint to plan for, since CC BY 4.0 requires the attribution line on any derivative.

## Usage

| You say | What happens |
|---|---|
| Write a Seedance prompt for a hungry guy at night | video applies the scene formula and Murch's Rule of Six, then emits a Seedance-syntax multi-shot prompt. |
| Storyboard a 30-second film about guilt | video builds a storyboard table with a column for what each block gives the viewer. |
| Audit this prompt | video returns what breaks, what is missing, where the viewer leaves and why, and a stronger version. |
| Translate this script into six 5-second prompts | video splits the script into multi-shot prompts with continuity blocks. |
| Make a keyframe set, then animate each | image builds the keyframes and character sheets, then video turns them into motion with a motion brief. |
| Create a product shot | image picks Nano Banana or GPT Image 2.5 per task and writes the prompt in that model's native structure. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/smixs/visual-skills/main/video/SKILL.md | head -30
curl -sL https://raw.githubusercontent.com/smixs/visual-skills/main/image/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/smixs/visual-skills
```

The video SKILL.md, the image SKILL.md, and the skills.sh source page all resolve (the two raw paths and the source page return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video | Pass | Pass | Pass |
| image | Pass | Pass | Pass |

All 6 of 6 verdict cells pass across the 2 sampled skills; 2 of 2 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 3,285 combined installs across 2 indexed listings; 853 GitHub stars; CC-BY-4.0 license; last pushed 2026-12-06. Counts drift over time.
- CC BY 4.0 requires attribution: any copy or derivative, including skills assembled by agents from these files, must keep the "Serge Shima - github.com/smixs/visual-skills" attribution line.
- The skills live at video/SKILL.md and image/SKILL.md, not the usual skills/<name>/SKILL.md pattern; manual installs copy those two directories.
- Model files are updated as vendors ship new versions, so the named syntax (Seedance 2.5, Kling 3.0, Veo 3.1, Nano Banana 2, GPT Image 2.5) reflects a moving target.
- Trigger phrases include Russian as well as English; both skills fire even when the user never says "prompt".

## Related

- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [GZH Design - WeChat Article Layout Skill Setup](/hermes/skills/catalog/gzh-design-skill-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let video run its retention pass automatically on multi-clip or 15-second-plus pieces; it finds where the viewer leaves.
- Chain image into video: image builds character sheets and keyframes, video turns them into motion with a motion brief instead of a re-described scene.
- Use `npx skills add smixs/visual-skills@video` to install just the video skill when image is not needed.
- Install the full Creative Agency pack (`creative-director` plus both skills) with `npx skills add https://skills.sh/p/nuK9jo3sTCZGB2Ul`.
- Keep the "Serge Shima - github.com/smixs/visual-skills" attribution line on any copy or derivative to stay inside CC BY 4.0.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
