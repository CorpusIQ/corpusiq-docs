---
title: "Stewdio Skills - Motion Graphics Prompt Skills Setup"
description: "stewdioai/stewdio-skills: 0.3K combined installs across 2 listings; motion graphics skills that turn one-line briefs into prompts and launch films."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/stewdioai-stewdio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "prompt design", "launch video"]
---

# Stewdio Skills - Setup Guide

**Source:** [stewdioai/stewdio-skills](https://www.skills.sh/stewdioai/stewdio-skills) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 412 stars, MIT license, `main` branch, last pushed 2026-11-30, skills under `skills/<name>/SKILL.md` (2 skills, each with a README, references and scripts), 38 files.
**Category:** Motion graphics and prompt design (one-line briefs to full prompts, app feature launch films)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 1 Warn, 2 Fail.

Stewdio skills is a small two-skill catalog from Stewdio (stewdio.ai), the motion-graphics tool where you create motion with prompts and refine by hand in a visual editor, built by Blake Shao. The skills work in Claude Code, Codex and other coding agents that read Agent Skills.

blank-page turns a one-line motion brief into a full, committed prompt; screens-to-video turns one mobile app feature into a roughly 30 second launch film built in Stewdio.

## Installation

```bash
npx skills add StewdioAI/stewdio-skills
npx skills add StewdioAI/stewdio-skills --skill blank-page
```

The installer asks which skills and which agents to install to. Add `-g` to install for every project instead of just this one. The skills pair with the Stewdio plugin, which takes a prompt straight to an editable comp.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| blank-page | 233 | Turn a one-line motion, animation or design brief into a full prompt with a committed look, reference images, motion references and numbered beats. |
| screens-to-video | 34 | Make a roughly 30 second launch film for one mobile app feature, scripted beat-by-beat and built in Stewdio for mp4 export. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Motion graphics are easy to ask for and hard to specify well: a vague brief produces a vague render. blank-page forces the agent to commit a look grounded in reference images and motion references, with numbered beats and a turn, which is the difference between a generic animation and a usable shot.

screens-to-video closes the loop for product teams by pulling a feature's real screens from the app's Revyl Atlas, scripting them as a referenced beat-by-beat brief, and building the film in Stewdio rather than leaving the agent to invent frames.

For a Hermes agent the suite is small enough to install in full, and it delegates the rendering to Stewdio's editor so the agent focuses on the brief instead of fighting a render pipeline.

## Usage

| You say | What happens |
|---|---|
| "Expand this one-line motion brief" | Loads blank-page and returns a full prompt with references, motion refs and numbered beats. |
| "What is missing from this prompt" | Loads blank-page and tightens the brief and edit notes. |
| "Make a launch film for the payments feature" | Loads screens-to-video, pulls the screens from Revyl Atlas and builds the film in Stewdio. |
| "Help me write the prompt for a logo animation" | Loads blank-page and grounds the look in reference images before generation. |
| "Turn my app screens into a promo" | Loads screens-to-video and hands over an editable File for mp4 export. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/stewdioai/stewdio-skills/main/skills/blank-page/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/stewdioai/stewdio-skills/main/skills/screens-to-video/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read each SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| blank-page | Pass | Pass | Warn |
| screens-to-video | Fail | Pass | Fail |

The sample covers both indexed listings, with 3 Pass, 1 Warn and 2 Fail across the three scanners. blank-page carries one Snyk Warn; screens-to-video carries a Gen Agent Trust Hub Fail and a Snyk Fail. Review the security pages on skills.sh before production use.

## Limitations

- Snapshot data, verified 2026-12-31: 267 combined installs across 2 indexed listings; 412 GitHub stars; MIT; last pushed 2026-11-30. Counts drift over time.
- Only two skills, so the suite covers a narrow motion-graphics workflow rather than a broad catalog.
- The install command uses the StewdioAI casing while the skills.sh source and URL use lowercase stewdioai.
- screens-to-video depends on the app being present in Revyl Atlas and on Stewdio's MCP server.
- Two of the six sampled verdict cells are Fail (both on screens-to-video), so review it before production use.

## Related

- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [Remotion Motion Graphics - Video Graphics Skill Setup](/hermes/skills/catalog/fernandokaraka-remotion-motion-graphics-skill-setup)
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install blank-page first; it is the general-purpose brief writer and covers most motion requests.
- Give blank-page at least one reference image and one motion reference to commit a real look.
- Keep screens-to-video for features already present in Revyl Atlas, since it pulls screens from there.
- Approve the brief before generation; a committed look is cheap to revise, a render is not.
- Ask for the result, not the skill name: the agent picks blank-page or screens-to-video from its description.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
