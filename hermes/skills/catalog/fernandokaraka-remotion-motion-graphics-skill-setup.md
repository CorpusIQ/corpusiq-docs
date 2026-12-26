---
title: "Remotion Motion Graphics - Video Graphics Skill Setup"
description: "fernandokaraka/remotion-motion-graphics-skill: 0.1K combined installs across 1 listing; a Claude Code skill for building Remotion video graphics."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fernandokaraka-remotion-motion-graphics-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "motion graphics", "video"]
---

# Remotion Motion Graphics - Setup Guide

**Source:** [fernandokaraka/remotion-motion-graphics-skill](https://www.skills.sh/fernandokaraka/remotion-motion-graphics-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-07-17, one skill under `skills/remotion-motion-graphics/SKILL.md` with four reference files, 7 files.
**Category:** Video motion graphics generation with Remotion (title cards, lower thirds, overlays with alpha export)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

This skill turns Claude Code into a motion-graphics studio. It teaches an agent to build animated graphics, title cards, lower thirds, logo stings, badges, stat reveals, countdowns, end screens and social reels, as real Remotion video, and to export them as MP4 or as transparent ProRes/PNG sequences for Premiere, Final Cut, CapCut, DaVinci or After Effects. No motion-design software is needed: the agent writes React components and Remotion renders them.

The skill spends its budget on three things that do not come for free: diagnosing the real bug before polishing, verifying stills at key frames before a full render, and avoiding silent traps such as a root backgroundColor killing the alpha channel, a JPEG default config, or a hook inside .map(). Craft rules ship as a checklist, not a lecture.

## Installation

The README installs by cloning and copying the folder; it carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add fernandokaraka/remotion-motion-graphics-skill
```

Manual install per the README:

```bash
git clone https://github.com/fernandokaraka/remotion-motion-graphics-skill.git
cp -r remotion-motion-graphics-skill/skills/remotion-motion-graphics ~/.claude/skills/
```

To scope it to one project, copy into `<your-project>/.claude/skills/` instead. Restart Claude Code and the skill triggers on its own when you ask for motion graphics, video overlays or animation work.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remotion-motion-graphics | 108 | Build title cards, lower thirds, logo stings, badges, stat reveals, countdowns and social reels as Remotion video, with MP4 or transparent ProRes/PNG export. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Motion graphics are easy to ask for and easy to get wrong: a number that counts up to the wrong value, an alpha channel that silently disappears, or a full render that reveals a defect too late. This skill encodes the workflow that avoids those costs. It forces diagnosis before decoration (a flat graphic is often a real bug), verification at key frames before burning render time, and a trap list read before animation code is touched. For a Hermes agent, that means video output that is measured rather than just generated. The transparent ProRes/PNG export makes the result drop directly into an editor's timeline, which is the difference between a rendered overlay and a usable asset.

## Usage

| You say | What happens |
|---|---|
| "Set me up to make transparent overlays for my YouTube channel" | Scaffolds a Remotion project with alpha-capable export for Premiere. |
| "Make a lower third: name on top, role underneath, sliding in" | Builds a lower third component and renders it with transparent export. |
| "This stat callout feels flat, the number counts up and just sits there" | Diagnoses the actual bug (often an unclamped interpolate) before adding polish. |
| "Export that badge as a transparent .mov" | Renders ProRes 4444 with alpha for Premiere, Final Cut or DaVinci. |
| "Check one frame before committing to a render" | Renders a single still so the agent verifies before a full render. |

## Verification

Confirm the README and the skill file exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/fernandokaraka/remotion-motion-graphics-skill/main/README.md | head -30
curl -fsSL https://raw.githubusercontent.com/fernandokaraka/remotion-motion-graphics-skill/main/skills/remotion-motion-graphics/SKILL.md | head -12
```

After installing, confirm the folder is in your skills directory; the SKILL.md frontmatter carries the trigger wording, and the references folder holds traps.md, patterns.md, polish.md and scaffold.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remotion-motion-graphics | Pass | Pass | Pass |

The single sampled skill passes all three scanners. The repo ships only markdown (SKILL.md plus four reference files) and a license, with no runtime scripts.

## Limitations

- Snapshot data, verified 2026-12-26: 108 combined installs across 1 indexed listing; 16 GitHub stars; MIT; last pushed 2026-07-17. Counts drift over time.
- Single-purpose: it covers motion graphics only and does not scaffold a full video editing pipeline.
- Rendering requires a Node and Remotion environment; the skill assumes the agent can run npx remotion commands.
- The craft rules are adapted from a third-party starter kit (Pouya Eti via Rangy AI), so techniques carry attribution but no warranty.
- Transparent export depends on correct config (ProRes 4444 with PNG image format); the trap list exists because these fail silently.

## Related

- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [Claude Remotion Skill - Motion Graphics Setup](/hermes/skills/catalog/haidrrrry-claude-remotion-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the result, not the skill name: the skill triggers on its own for motion graphics and animation asks.
- Check a still at the key frames before a full render; a full clip is the slow way to find a defect.
- Read traps.md before writing animation code; the failures look fine in source and throw nothing.
- Export overlays with ProRes 4444 and PNG image format or the alpha channel is lost.
- Pair the skill with a review pass so finished graphics are verified, not just rendered.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
