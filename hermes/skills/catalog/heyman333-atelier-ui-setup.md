---
title: "Atelier UI - Apple and Editorial Design Skills Setup"
description: "Setup guide for heyman333/atelier-ui: 1.8K combined installs across 3 listings; Apple UI, iOS glass and editorial design skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/heyman333-atelier-ui-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "Apple UI", "iOS design", "editorial design", "UI design"]
---

# Atelier UI - Apple and Editorial Design Skills Setup

**Source:** [heyman333/atelier-ui](https://www.skills.sh/heyman333/atelier-ui) via skills.sh - 1.8K combined installs across 3 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 44 stars, no license file, `main` branch, last pushed 2026-01-15. Three skills at `skills/<name>/SKILL.md`; the repository is a Claude Code plugin (marketplace.json and plugin.json under `.claude-plugin/`).

**Category:** UI design (Apple and editorial aesthetics)

**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

Atelier UI is a small set of three design skills for premium digital products: apple-ui-designer for native Apple interfaces, ios-glass-ui-designer for iOS material hierarchy with restrained glass effects, and editorial-designer for fashion-magazine editorial layouts. Each skill encodes an aesthetic rather than a component library, so the agent produces interfaces that feel curated instead of generic.

The skills are opinionated: typography-first, monochrome foundations, editorial tension with asymmetry and generous whitespace, and subtle motion. The README's license section states MIT, but the repository carries no LICENSE file and GitHub reports no license, so treat it as unlicensed until confirmed.

## Installation

Via the Claude Code plugin marketplace:

```bash
claude plugin marketplace add heyman333/atelier-ui
claude plugin install heyman333@atelier-ui
```

Update:

```bash
claude plugin marketplace update atelier-ui
```

Codex (project-scoped): add `skills/<skill-name>/` to your repo and register it in README.md or AGENTS.md, then invoke with `$editorial-designer <request>` or `$apple-ui-designer <request>`. Codex (global): copy the folder to `$CODEX_HOME/skills/<skill-name>` (usually `~/.codex/skills/`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| apple-ui-designer | 972 | Redesigning mobile UI to feel native Apple, following iOS Human Interface Guidelines. |
| ios-glass-ui-designer | 529 | iOS-native glass materials (translucency, blur, depth) used with restraint. |
| editorial-designer | 331 | Editorial and fashion-magazine aesthetics for web and product interfaces. |

All 3 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Generic AI aesthetics are the default failure mode for agents that generate UI. Atelier UI attacks that problem from a specific taste position: each skill commits to one aesthetic and teaches the agent its typography, material and composition rules, so a request for an iOS screen or an editorial landing page produces something that looks intentional.

The three skills are complementary rather than overlapping. apple-ui-designer leans on the Apple Human Interface Guidelines and SF Pro typography; ios-glass-ui-designer adds the iOS material system with translucency, blur and depth applied only where it aids hierarchy; editorial-designer brings magazine-style typography, asymmetry and whitespace to web and product work. A Hermes agent can route a design request to the matching aesthetic.

These are design-guidance skills, not code generators. They steer the styling an agent produces across any frontend stack, which makes them useful wherever the agent is writing interface code.

## Usage

| You say | What happens |
|---|---|
| "Make my app feel like a native iOS app" | apple-ui-designer applies Human Interface Guidelines and native components. |
| "Add glass materials to my bottom sheet" | ios-glass-ui-designer layers translucency and blur with restraint. |
| "Redesign my landing page with a magazine aesthetic" | editorial-designer applies editorial typography and layout. |
| "Make my settings screen native iOS style" | apple-ui-designer restyles the screen with system components. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/heyman333/atelier-ui/main/skills/apple-ui-designer/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| apple-ui-designer | Pass | Pass | Pass |
| ios-glass-ui-designer | Pass | Pass | Pass |
| editorial-designer | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,832 combined installs across 3 indexed listings; 44 GitHub stars; no license file; last pushed 2026-01-15. Counts drift over time.
- The README's license section states MIT, but the repository tree contains no LICENSE file and GitHub reports no license; confirm the license before reuse.
- All three skills are design guidance only; they do not ship runnable code, so the security verdicts reflect prompt content rather than dependencies.
- The sample is small (three skills) and the repository has had no push since January 2026.

## Related

- [Mobile App UI Design Skill - Mobile Interface Setup](/hermes/skills/catalog/mobile-app-ui-design-skill-setup)
- [Sleek Design Mobile Apps - AI Mobile App Design Skill](/hermes/skills/catalog/sleek-design-mobile-apps-setup)
- [SwiftUI Design Skill - Anti-AI Slop Design Setup](/hermes/skills/catalog/wholiver-swiftui-design-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Route each design request to the matching skill rather than letting the agent blend the three aesthetics.
- Use ios-glass-ui-designer when the interface needs layered depth, but keep glass out of places where it does not aid hierarchy.
- Pair apple-ui-designer with the iOS Human Interface Guidelines for the most native result.
- For web and marketing surfaces, reach for editorial-designer over a default component style.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
