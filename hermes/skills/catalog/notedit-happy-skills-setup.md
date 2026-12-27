---
title: "Happy Skills - Dev, Video and Utility Agent Skills Setup"
description: "notedit/happy-skills: 2.5K combined installs across 12 listings; agent skills for feature development, Remotion video animation and utility tooling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/notedit-happy-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "feature development", "remotion", "video animation", "tts"]
---

# Happy Skills - Setup Guide

**Source:** [notedit/happy-skills](https://www.skills.sh/notedit/happy-skills) via skills.sh - 2.5K combined installs across 12 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 345 stars, MIT license, `main` branch, last pushed 2026-03-03, skills grouped in `skills/dev/`, `skills/video/` and `skills/utils/` subfolders (`skills/<category>/<skill>/SKILL.md`), 85 files.
**Category:** Development workflow, Remotion video animation and utility tooling (TTS, cover images, skill authoring)
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 35 Pass, 1 Warn, 0 Fail.

notedit's happy-skills is a Chinese-language skill collection with an English README_EN.md, spanning three areas: development workflow, Remotion video animation, and utility tooling. The dev skills run an issue-to-PR loop with a design-first pipeline, the video skills produce complete Remotion videos from natural language, and the utility skills add MiniMax text-to-speech, article cover images and a skill-authoring guide.

The suite is orchestrated around slash commands such as /issue-flow, /feature-analyzer and /feature-dev, so an agent can carry a feature from a GitHub issue through design, implementation and review without leaving the workflow.

## Installation

Install every skill, a chosen subset, or globally:

```bash
npx skills add notedit/happy-skills
npx skills add notedit/happy-skills --skills feature-dev,issue-flow
npx skills add notedit/happy-skills -g
```

The skills CLI is required first: `npm install -g skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| feature-dev | 587 | Guided feature development through explore, clarify, design, implement, test and review. |
| gsap-animation | 511 | GSAP timeline orchestration, text splitting and SVG morphing for Remotion videos. |
| screenshot-analyzer | 228 | Extract a feature list and development tasks from a UI screenshot. |
| react-animation | 228 | Curated ReactBits animations for Remotion video production. |
| video-producer | 197 | End-to-end Remotion video production from a natural language brief. |
| spring-animation | 133 | Spring-physics entrances, trails and orchestrated sequences in Remotion. |
| feature-analyzer | 130 | Turn a fuzzy idea into a structured design document through dialogue. |
| tts-skill | 123 | MiniMax text-to-speech, voice cloning and voice design. |
| feature-pipeline | 108 | Execute a design document item by item with resume support. |
| cover-image | 108 | Generate article cover images from content with style presets. |
| skill-creation-guide | 97 | Create or update a Claude skill with specialized knowledge and workflows. |
| issue-flow | 65 | Issue-driven development from a GitHub issue to a merged pull request. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

For a Hermes agent that builds features and ships media, this suite packages two hard workflows as reusable skills. The dev side turns the fuzzy start of a feature into a reviewable loop: an issue becomes a plan, the plan becomes an implementation, and the implementation becomes a pull request, with screenshot analysis available to turn a competitor or mock into a task list.

The video side is the stronger differentiator. Remotion lets an agent render real MP4s from code, and the four animation skills (video-producer, gsap-animation, spring-animation, react-animation) encode the timing, presets and orchestration that are easy to get wrong by hand. A builder can ask for a product promo and get a rendered video instead of a script that describes one.

The utility layer rounds it out for content pipelines: MiniMax TTS for voiceover, cover-image for article art, and skill-creation-guide for teams that want to encode their own workflows as skills.

## Usage

| You say | What happens |
|---|---|
| "Take this issue and build it" | Loads issue-flow, which reads the issue, explores the code, plans, implements and opens a pull request. |
| "Add a dark mode toggle to settings" | Loads feature-dev and walks the feature through design, implementation, test and review. |
| "Turn this fuzzy idea into a plan" | Loads feature-analyzer and produces a structured design document through a back-and-forth dialogue. |
| "What features does this competitor screenshot show?" | Loads screenshot-analyzer and turns the screenshot into a feature list and development tasks. |
| "Make a product promo video from this brief" | Loads video-producer, which orchestrates gsap-animation, spring-animation and react-animation into a rendered Remotion video. |
| "Generate a cover image for this article" | Loads cover-image and picks palette, rendering and dimensions from the content. |
| "Give this text a voiceover" | Loads tts-skill and produces audio through the MiniMax TTS API. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/notedit/happy-skills/main/skills/dev/feature-dev/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/notedit/happy-skills/main/skills/video/video-producer/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| feature-dev | Pass | Pass | Pass |
| gsap-animation | Pass | Pass | Pass |
| screenshot-analyzer | Pass | Pass | Pass |
| react-animation | Pass | Pass | Pass |
| video-producer | Pass | Pass | Pass |
| spring-animation | Pass | Pass | Pass |
| feature-analyzer | Pass | Pass | Pass |
| tts-skill | Pass | Pass | Pass |
| feature-pipeline | Pass | Pass | Pass |
| cover-image | Pass | Pass | Pass |
| skill-creation-guide | Pass | Pass | Pass |
| issue-flow | Pass | Pass | Warn |

All 12 sampled skills carry Pass verdicts from every scanner except issue-flow, which carries one Warn from Snyk. No Fail verdicts appear in the sample.

## Limitations

- Snapshot data, verified 2026-12-27: 2,515 combined installs across 12 indexed listings; 345 GitHub stars; MIT; last pushed 2026-03-03. Counts drift over time.
- The README is written in Chinese; README_EN.md is the English reference, and several skill descriptions exist only in the Chinese table.
- The tts-skill calls the MiniMax TTS API, so voice features need a MiniMax account and API key.
- The dev skills are built around Claude Code slash commands; behavior in other agents depends on their slash command support.
- The video skills render with Remotion, which needs Node.js to produce output.

## Related

- [GSAP Skills - GreenSock Animation Platform Setup](/hermes/skills/catalog/greensock-gsap-skills-setup)
- [Framer Motion Skills - React Animation Suite Setup](/hermes/skills/catalog/framer-motion-skills-setup)
- [Speak - Chatterbox TTS for Agent Output Setup](/hermes/skills/catalog/emzod-speak-setup)
- [Design Review - Senior Design Critique Skill Setup](/hermes/skills/catalog/superfuture-design-review-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skills <list>` so the agent's skill list stays short and routes reliably.
- Run feature-analyzer before feature-pipeline: the design document is what the pipeline executes item by item.
- Read README_EN.md when the Chinese table does not cover a skill you need.
- Pair video-producer with the animation skills it already coordinates rather than loading each separately.
- Keep MiniMax credentials out of version control; the tts-skill reads them from its setup rules.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
