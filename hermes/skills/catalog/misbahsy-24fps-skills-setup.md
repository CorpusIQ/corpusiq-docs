---
title: "24fps Skills - AI Motion Graphics Setup"
description: "misbahsy/24fps-skills: 0.3K combined installs across 2 listings; agent skill and MCP for finding AI motion graphics, prompts and video-editor presets."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/misbahsy-24fps-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "video", "hyperframes", "remotion"]
---

# 24fps Skills - Setup Guide

**Source:** [misbahsy/24fps-skills](https://www.skills.sh/misbahsy/24fps-skills) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-10-19, two skills in `skills/<name>/SKILL.md` with a shared `engine/`, 18 files.
**Category:** AI motion graphics and video-editor presets (HyperFrames and Remotion)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

misbahsy/24fps-skills pairs an agent skill with the 24fps library of AI motion graphics. The 24fps-motion skill searches 4,600+ motion graphics with their prompts, 2,100+ video-editor presets and 40 explainer styles before building anything from scratch, and renders every preset through one MIT engine in HyperFrames or Remotion. A second skill, 24fps-brief, turns a vague video idea into a confirmed brief and a teleprompter script.

The repo also ships a Claude Code plugin that bundles the skill with an MCP server, so an agent can search 24fps directly from Claude Code.

## Installation

Install with the skills CLI:

```bash
npx skills add misbahsy/24fps-skills
```

As a Claude Code plugin (skill plus the MCP server):

```text
/plugin marketplace add misbahsy/24fps-skills
/plugin install 24fps@24fps
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| 24fps-motion | 139 | Search 4,600+ AI motion graphics and 2,100+ video-editor presets before building, rendered by one MIT engine in HyperFrames or Remotion. |
| 24fps-brief | 112 | Turn a vague video idea into a brief and teleprompter script before anything is recorded or edited. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Motion graphics and video edits are expensive to generate and easy to make badly. An agent asked to "add captions" or "make a transition" normally invents something from scratch each run, with no taste to guide it. The 24fps-motion skill makes the agent search first: thousands of real presets with their prompts and creator credit, rendered deterministically by one MIT engine.

Because every preset is a pure function of time in HyperFrames or Remotion, output is repeatable rather than a one-off guess. The companion 24fps-brief skill closes the front of the pipeline, turning a vague idea into a brief and teleprompter script before anything is recorded.

For a Hermes agent, this means video tasks start from proven references instead of zero, and the search step returns the prompt and credit along with each preset.

## Usage

| You say | What happens |
|---|---|
| "Add styled captions to my Shorts" | Loads 24fps-motion and returns ready caption presets with prompts. |
| "I want to make a talking-head video about my product" | Loads 24fps-brief and writes a brief and teleprompter script. |
| "Find a kinetic typography preset" | Loads 24fps-motion and searches the preset library first. |
| "Give me video ideas for this week" | Loads 24fps-brief and writes topics and sources as files. |
| "Build a logo reveal in Remotion" | Loads 24fps-motion and returns a preset rendered in Remotion. |

## Verification

Confirm the README and a skill file exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/misbahsy/24fps-skills/main/README.md | head -12
curl -fsSL https://raw.githubusercontent.com/misbahsy/24fps-skills/main/skills/24fps-brief/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| 24fps-motion | Pass | Pass | Pass |
| 24fps-brief | Pass | Pass | Warn |

Both indexed listings were sampled, with 5 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell is 24fps-brief (Snyk).

## Limitations

- Snapshot data, verified 2026-12-26: 251 combined installs across 2 indexed listings; 1 GitHub star; MIT; last pushed 2026-10-19. Counts drift over time.
- The 24fps library lives at 24fps.dev, not in this repo; the skills wrap the search and render engine.
- 24fps-brief needs web search and page fetch to research topics; writing a script from what the user already said needs no network.
- The skills are not for converting, trimming or transcribing video files, nor for fixing a framework install.

## Related

- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Bang Motion Skill - Agent Motion Graphics Setup](/hermes/skills/catalog/bang-motion-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the result, not the preset; 24fps-motion searches first and returns ready presets.
- Pair 24fps-brief with a research step so the teleprompter script is grounded in sources.
- Use the Claude Code plugin to get the MCP server alongside the skill.
- Keep creator credit: presets carry prompts and attribution, so preserve them in the output.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
