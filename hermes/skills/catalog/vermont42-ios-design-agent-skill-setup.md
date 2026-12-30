---
title: "iOS Design Agent Skill - SwiftUI Design Critique Setup"
description: "vermont42/ios-design-agent-skill: 0.2K combined installs across 1 listing; iOS and SwiftUI design critique for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vermont42-ios-design-agent-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "ios", "swiftui", "design critique"]
---

# iOS Design Agent Skill - Setup Guide

**Source:** [vermont42/ios-design-agent-skill](https://www.skills.sh/vermont42/ios-design-agent-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 31 stars, MIT license, `main` branch, last pushed 2026-03-22, skill at the repo root `ios-design-agent-skill/SKILL.md` (not under a skills folder), 31 files.
**Category:** iOS/SwiftUI design critique (typography, color, spatial composition, motion, atmospheric depth)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

vermont42/ios-design-agent-skill is a design-critique skill and plugin that lets coding agents apply rigorous aesthetic standards to iOS and SwiftUI apps. It adapts Anthropic's Frontend Design Skill methodology, organized around five pillars: typography, color and theme, spatial composition, motion, and atmospheric depth.

The skill is deliberately opinionated and enforces an anti-slop mandate, rejecting the iOS equivalent of generic template aesthetics such as unstyled List views, uniform body fonts and flat backgrounds. It produces prioritized audits with exact SwiftUI code for every suggestion, and it is available as a Claude Code plugin, a Gemini CLI skill, and through skills.sh.

## Installation

```bash
npx skills add https://github.com/vermont42/iOS-Design-Agent-Skill --skill ios-design-agent-skill
```

Claude Code plugin: `/plugin marketplace add https://github.com/vermont42/iOS-Design-Agent-Skill` then `/plugin install ios-design-agent-skill`. Gemini CLI: `gemini skills install https://github.com/vermont42/iOS-Design-Agent-Skill.git`. Manual install: copy or symlink the `ios-design-agent-skill/` folder into `.claude/skills/`, `.gemini/skills/` or `.agents/skills/`. The README uses the capitalized repo name iOS-Design-Agent-Skill while the skills.sh source is lowercase.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ios-design-agent-skill | 219 | Audit and improve iOS/SwiftUI aesthetics across typography, color, spatial composition, motion and atmospheric depth, beyond functional correctness. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most iOS guidance targets usability, HIG compliance and accessibility, so a SwiftUI app can pass review and still look like Apple's Settings app. This skill asks a different question, and a Hermes agent using it produces distinctive UI instead of the generic template aesthetic.

The five-pillar structure gives the agent a concrete checklist: typographic contrast via SF Pro design axes, surface variation via secondary system backgrounds, purposeful motion via sensoryFeedback and symbolEffect, and depth via gradient and spacing cues. Every recommendation ships as exact SwiftUI code that compiles and respects Dynamic Type, dark mode and reduced motion.

For builders, the practical value is a review that catches visual defects a correctness review misses, as the skill's own audit showed with message bubbles that only a "does this surface stand out" pass found.

## Usage

| You say | What happens |
|---|---|
| "Audit my app's UI for typography, color, composition, motion and depth" | The agent runs the five-pillar audit and returns prioritized fixes with SwiftUI code. |
| "Critique this screenshot of my login screen" | The agent evaluates the screenshot against the aesthetic standards and lists improvements. |
| "Improve my SwiftUI view beyond functional correctness" | The agent applies the anti-slop mandate and suggests distinctive treatments. |
| "What is the one thing someone will remember about this screen?" | The agent amplifies the app's distinctive feature instead of adding decoration. |
| "Make my verb list less like the Settings app" | The agent proposes card framing, serif titles and row rhythm from the before-and-after playbook. |
| "Review my quiz card layout" | The agent checks framing, progress and focal hierarchy against the skill's standards. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/vermont42/ios-design-agent-skill/main/ios-design-agent-skill/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ios-design-agent-skill | Pass | Pass | Pass |

The single sampled skill carries Pass across all three scanners, with no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-29: 219 combined installs across 1 indexed listing; 31 GitHub stars; MIT; last pushed 2026-03-22. Counts drift over time.
- The skill critiques and suggests code; it is not a design generator and still needs a developer to apply the SwiftUI changes.
- Cursor marketplace approval is pending, so Cursor installation is not yet available through that channel.
- The last push predates this snapshot by several months; the skill's principles are stable but SwiftUI API coverage may lag the latest SDK.

## Related

- [SwiftUI Design Skill - Anti-AI Slop Design Setup](/hermes/skills/catalog/wholiver-swiftui-design-skill-setup)
- [Mobile App Design Standards - iOS and Android UI Setup](/hermes/skills/catalog/awesome-skills-mobile-app-design-setup)
- [Figma to SwiftUI - iOS Implementation Skill Setup](/hermes/skills/catalog/daetojemax-figma-to-swiftui-skill-setup)
- [Xcode 27 Skills - Apple Agent Skills Suite Setup](/hermes/skills/catalog/superagents-lab-xcode27-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair the five-pillar audit with a correctness review; each catches what the other misses.
- Lean on SF Pro design axes (serif, rounded, monospaced) for typographic contrast without bundling custom fonts.
- Use `Color(.secondarySystemBackground)` for card surfaces to build depth in both light and dark mode.
- Respect reduced motion and Dynamic Type in every suggestion; the skill's examples already do.
- Run the audit before shipping, not after; the anti-slop pass is cheapest early.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
