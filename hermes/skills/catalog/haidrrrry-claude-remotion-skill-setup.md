---
title: "Claude Remotion Skill - Motion Graphics Setup"
description: "haidrrrry/claude-remotion-skill: 3.7K combined installs across 1 listing; a motion-graphics skill teaching Claude to create and edit Remotion videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/haidrrrry-claude-remotion-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "motion graphics", "ai video editing"]
---

# Claude Remotion Skill - Setup Guide

**Source:** [haidrrrry/claude-remotion-skill](https://www.skills.sh/haidrrrry/claude-remotion-skill) via skills.sh - 3.7K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 1,969 stars, MIT license, `main` branch, last pushed 2026-12-08, one skill at `remotion-motion-graphics/SKILL.md` with `references/` and `assets/`, 33 files.
**Category:** Motion graphics and AI video editing (Remotion, React and TypeScript for video)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

haidrrrry/claude-remotion-skill is a free, open-source Claude agent skill that turns Claude Code, Claude Desktop and Claude AI into a real motion-graphics editor. It teaches Claude to create and edit professional AI videos with Remotion, which is React and TypeScript for video: springs, staggered choreography, color grades, film grain, Ken Burns moves, word-synced captions and sound design, all from a single prompt.

The skill encodes motion-design craft as hard rules plus a mandatory render, inspect frames, fix, re-render loop, so Claude verifies its own output instead of shipping blind. It is MIT licensed and needs only Remotion and a Claude subscription or API access.

## Installation

The README installs by hand rather than through the skills CLI. For Claude Code, clone and copy the skill folder:

```bash
git clone https://github.com/haidrrrry/claude-remotion-skill.git
mkdir -p ~/.claude/skills
cp -r claude-remotion-skill/remotion-motion-graphics ~/.claude/skills/
```

For a per-project install, copy the folder into `.claude/skills/` instead. On Claude Desktop or Claude.ai, upload `remotion-motion-graphics.skill` in Settings, Capabilities, Skills. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add haidrrrry/claude-remotion-skill`. Update later by running `git pull` in the clone and copying the folder again.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remotion-motion-graphics | 3,722 | Create and edit professional motion graphics videos with Remotion: intros, outtros, logo animations, Reels, Shorts, promos, captions and B-roll edits. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Generic AI video output fails in predictable ways: linear interpolation, lonely opacity fades, everything entering at once, flat backgrounds, static pasted images and unverified renders. This skill turns each of those tells into a rule, so a Hermes agent producing video gets springs and bezier curves, three-property entrances, staggered choreography and a five-layer background, assets, graphics, grade, grain plus vignette stack by default.

The render, inspect frames, fix, re-render loop is the transferable idea: it makes the agent verify its own output with ffmpeg frame extraction before delivering, which matters for any render-based workflow, not just Remotion. Because everything is real code, the output is deterministic and editable, exact text, exact colors and exact timing, re-renderable forever rather than a pixel hallucination.

## Usage

| You say | What happens |
|---|---|
| "Make me a 3 second logo sting" | The skill loads first, then Claude builds and renders a spring-driven logo animation. |
| "My Remotion video looks generic, fix it" | Claude applies the motion rules, re-renders and inspects frames before delivering. |
| "Add word-synced captions to this clip" | Claude builds animated captions that track the spoken word. |
| "Build a vertical Reel intro, dark tech aesthetic" | Claude produces a 9:16 intro with a graded background and staggered type. |
| "Composite these images and B-roll into a promo" | Claude assembles stills and footage with Ken Burns moves and a grade. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/haidrrrry/claude-remotion-skill/main/remotion-motion-graphics/SKILL.md | head -12
```

After installing, verify it worked by asking Claude to make a short logo sting; it should read the skill before writing code and extract and inspect frames before delivering.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remotion-motion-graphics | Pass | Pass | Pass |

The single sampled skill carries a clean verdict across all three scanners: 3 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 3,722 combined installs across 1 indexed listing; 1,969 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- The skill is model-agnostic but targets Claude Code and Claude Desktop on Sonnet or Opus.
- It depends on Remotion (free and open source) and uses ffmpeg for the frame-extraction and render checks.
- The README offers no skills CLI install; the by-hand clone and copy steps are the documented path.

## Related

- [Motion Video Director - Motion Graphics Skill Setup](/hermes/skills/catalog/mattypark-motion-graphics-skill-setup)
- [OpenFilm - AI Video Agent for Coding Agents Setup](/hermes/skills/catalog/openfilm-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the skill trigger itself: describe the video in plain language and it reads the SKILL.md before writing any Remotion code.
- Keep one `theme.ts` for colors and easings; the rules ban inline colors and easings.
- Derive all timing from `fps`, never magic frame numbers, so compositions stay seek-safe.
- Never ship a render without the frame-inspection pass; a render that skips it means the skill is not loaded.
- Use the `examples/` Remotion project to see four finished compositions built with the same rules.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
