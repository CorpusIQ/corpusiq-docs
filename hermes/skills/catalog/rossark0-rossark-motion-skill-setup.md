---
title: "Rossark Motion Skill - SVG to 60fps Animation Setup"
description: "rossark0/rossark-motion-skill: 1.5K combined installs across 1 listing; turns any SVG into a 60 fps animation for React Native and SwiftUI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rossark0-rossark-motion-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "svg", "motion", "react native", "swiftui"]
---

# Rossark Motion Skill - Setup Guide

**Source:** [rossark0/rossark-motion-skill](https://www.skills.sh/rossark0/rossark-motion-skill) via skills.sh - 1.5K combined installs across 1 indexed listing; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 1,079 stars, MIT license, `main` branch, last pushed 2026-12-13, one skill at the repo root (SKILL.md with MOTION.md, plus templates, tools and demo), 26 files.
**Category:** Motion animation for SVG and code-driven UI (characters, scenes, interface motion, live faces, React Native and SwiftUI)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

rossark0/rossark-motion-skill is a single Claude Code skill that turns any SVG into a professional 60 fps animation. It brings drawings to life with live faces, full-body acting and whole scenes, and it also covers motion inside an interface, with templates for React Native and SwiftUI.

The repository grew out of the method the author used to animate his own app illustrations, then generalized into a reusable skill. It lists the mistakes agents make when animating (swapped drawings, dead stops at poses, machine-synced motion) and the fixes (one clock, real pivots, trailing parts, idle life, smooth paths through key poses). It also ships a shared motion engine and demo scenes rendered entirely in code.

## Installation

Install the skill with the skills CLI:

```bash
npx skills@latest add rossark0/rossark-motion-skill
```

The skill is a single SKILL.md, so you can also read it directly and copy its instructions into a chat.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rossark-motion-skill | 1,472 | Turn any SVG into a 60 fps animation with live faces, full-body acting and whole scenes in React Native and SwiftUI. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The hard part of animating a drawing is not making it move, but making it feel alive: a character has to breathe, blink, look around and shift its weight without freezing or jumping. Agents asked to animate typically swap one drawing for another, ease each pose independently so the body stops dead, and move everything in sync like a machine. This skill packages the corrections as principles: one clock for the whole scene, parts turning around their real pivots, trailing parts that follow a beat later, and idle life that never stops.

For interface motion it follows Emil Kowalski's rules and Benji Taylor's Family values, so a Hermes agent gets a known-good motion vocabulary instead of inventing easing curves per project. Working from a reference video, the skill measures the motion frame by frame before building, because what makes a reference feel alive is often too small to see.

## Usage

| You say | What happens |
|---|---|
| "Bring this character to life" | Loads the skill and animates the SVG with live faces, full-body acting and idle life on one clock. |
| "Animate my logo as a looping intro" | Applies the motion principles to a logo or icon reveal with seeded timing. |
| "Add subtle motion to my app's interface" | Follows Emil Kowalski's interface-motion rules for React Native or SwiftUI. |
| "Study this reference video first" | Measures the reference motion frame by frame before building anything. |
| "Check my render for motion too small to see" | Runs track_edges.py to catch a 2% jiggle, float or sway. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rossark0/rossark-motion-skill/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording. The repository also carries MOTION.md, the project notes file the skill reads first.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rossark-motion-skill | Pass | Pass | Pass |

The single indexed listing carries Pass across all three scanners (3 Pass, 0 Warn, 0 Fail). There are no Fail or Warn cells to account for. The skill ships a few Python and shell tools (track_edges.py, sheet.sh, sample_colors.py), so review them before pointing them at untrusted media.

## Limitations

- Snapshot data, verified 2026-12-30: 1,472 combined installs across 1 indexed listing; 1,079 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- The demo scenes render on macOS 14+ with the Swift toolchain and ffmpeg, so the shipped renderer is Apple-only even though the motion principles and templates are portable.
- Interface-motion guidance leans on Emil Kowalski's rules and Benji Taylor's Family values, so UI motion quality depends on those external references.
- It is a single skill, not a suite, so the 1,472 installs represent one listing.

## Related

- [IART Web Animation Skills - GSAP and SVG Suite](/hermes/skills/catalog/iart-web-animation-skills-setup)
- [React Native Ease - Declarative Animation Setup](/hermes/skills/catalog/appandflow-react-native-ease-setup)
- [Vibe Motion Skills - SVG & Motion Renders Setup](/hermes/skills/catalog/vibe-motion-skills-setup)
- [SVG Creator Skill - Illustration and Animation Setup](/hermes/skills/catalog/upbrew-tech-svg-creator-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Measure before you build: run the reference video through sheet.sh or track_edges.py when motion quality matters.
- Copy MOTION.md next to your art and fill in Part 2 as you go; the skill reads it first.
- Keep one clock for the whole scene and let trailing parts follow a beat later.
- Approve a low-res preview before rendering the full 60 fps output.
- The no-key path renders locally with Swift and ffmpeg; the skill itself needs no account.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
