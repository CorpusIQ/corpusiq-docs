---
title: "SwiftUI Design Skill - Anti-AI Slop Design Setup"
description: "wholiver/swiftui-design-skill: 1.4K combined installs across 1 indexed listing; SwiftUI design rules to keep agent-built UIs from looking AI-made."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wholiver-swiftui-design-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "swiftui", "ios", "design"]
---

# SwiftUI Design Skill - Setup Guide

**Source:** [wholiver/swiftui-design-skill](https://www.skills.sh/wholiver/swiftui-design-skill) via skills.sh - 1.4K combined installs across 1 indexed listing; surfaced in the December 10, 2026 sweep

**GitHub:** [wholiver/swiftui-design-skill](https://github.com/wholiver/swiftui-design-skill), 223 stars, MIT license, branch main, last pushed 2026-05-01, not archived. One skill lives at the repository root as SKILL.md with five reference files under references/ and a brand-spec template under templates/.

**Category:** SwiftUI visual design and anti-AI-slop review for agents.

**Quality Tier:** 🟡 Beta. 2 Pass, 1 Warn, 0 Fail across 1 sampled skill; Snyk flags a Warn on the single listing.

wholiver/swiftui-design-skill is a single-skill repository that turns a one-line prompt into a SwiftUI interface that does not look AI-generated. The skill bundles four mechanisms: the Anti-AI Slop 6 Iron Rules, a Design Direction Advisor, a Brand Asset Protocol, and a 5-Dimension Review that scores every design before delivery.

It is agent-agnostic by design, documented for Claude Code, Cursor, Codex, OpenCode and Hermes. The author pairs it with a separate swiftui-expert-skill, where this skill decides what to build and the expert skill checks how the code is built.

## Installation

```bash
npx skills add wholiver/swiftui-design-skill -g -y
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| swiftui-design-skill | 1,415 | SwiftUI interface design with anti-slop rules, design direction, brand assets, and a five-dimension review. |

No indexed listings fall below the threshold; the single indexed listing appears above.

## Why This Matters for Hermes Agents

SwiftUI work from a generic agent tends to land in the same visual rut: purple-blue gradients, emoji icons, and rounded cards. This skill encodes six hard rules against that slop, so the agent starts from existing context instead of inventing from a blank canvas, offers variants instead of one final answer, and prefers a clean placeholder over a bad implementation.

The Design Direction Advisor replaces model taste with a deterministic menu of five design schools, and the Brand Asset Protocol forces the agent to search, download, verify, and record real brand assets before styling. The 5-Dimension Review turns an aesthetic judgment into a scored checklist with keep, fix, and quick-win items.

For a builder, the layout is also a clean pattern to copy: one SKILL.md plus focused reference files for rules, layouts, typography, review, and Swift extensions, so the core prompt stays small and the detail is loaded on demand.

## Usage

| You say | What happens |
|---|---|
| Design a settings screen for my iOS app | The skill asks about your design system and brand first, then proposes two or three directions before writing code. |
| Give my app a distinctive look | The Design Direction Advisor recommends three directions from five design schools with visual anchors. |
| Make sure this screen does not look AI-generated | The Anti-AI Slop review runs the six iron rules and returns concrete fixes. |
| Review my SwiftUI screen | The 5-Dimension Review scores philosophy, hierarchy, detail, function, and originality, then lists keep, fix, and quick wins. |
| We have a brand palette | The Brand Asset Protocol searches official assets, verifies colors, and writes a brand-spec.md. |
| I need a layout for a feed | The layout-patterns reference provides nine common layouts with copy-paste SwiftUI code. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/wholiver/swiftui-design-skill/main/SKILL.md | head -20
```

The SKILL.md path resolves (HTTP 200). After installing, confirm the skill landed in the agent skills directory:

```bash
ls ~/.claude/skills/swiftui-design-skill
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| swiftui-design-skill | Pass | Pass | Warn |

1 of 1 sampled listings carries real verdicts; Snyk reports a Warn on it.

## Limitations

- Snapshot data, verified 2026-12-10: 1,415 combined installs across 1 indexed listing; 223 GitHub stars; MIT license; last pushed 2026-05-01. Counts drift over time.
- The whole listing is one skill scoped to SwiftUI visual design; code quality and correctness are out of scope and the author defers those to a separate swiftui-expert-skill.
- Snyk reports a Warn on the single listing; re-check the security pages on skills.sh before production use.
- The repository was last pushed on 2026-05-01, so the guidance may not reflect the newest SwiftUI and iOS releases.

## Related

- [Swift Architecture Skill - Eight Pattern Playbook Setup](/hermes/skills/catalog/swift-architecture-skill-setup)
- [Finesse Skills - High-Craft Web Interface Design](/hermes/skills/catalog/finesse-skill-setup)
- [Avoid AI Design - De-Slop AI-Generated Frontends](/hermes/skills/catalog/avoid-ai-design-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give the skill your brand palette before a big build so the Brand Asset Protocol has real assets to work from.
- Pair it with the author's swiftui-expert-skill when you need both design direction and code-level review.
- Ask for variants explicitly; the skill is built to propose two or three directions instead of one final answer.
- Load the reference files on demand rather than pasting them into the prompt to keep context small.
- Run the 5-Dimension Review as the last step before delivery so every screen ships with a keep, fix, and quick-wins list.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
