---
title: "iOS Accessibility Agent Skill - VoiceOver and Dynamic Type"
description: "dadederk/ios-accessibility-agent-skill: 1.0K combined installs across 1 listing; expert iOS accessibility guidance for VoiceOver and Dynamic Type."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dadederk-ios-accessibility-agent-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "ios", "accessibility", "voiceover", "swiftui"]
---

# iOS Accessibility Agent Skill - Setup Guide

**Source:** [dadederk/ios-accessibility-agent-skill](https://www.skills.sh/dadederk/ios-accessibility-agent-skill) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 178 stars, MIT license, `main` branch, last pushed 2026-03-09, one skill at ios-accessibility/SKILL.md with 16 references/ files and an agents/openai.yaml (22 files).
**Category:** iOS accessibility / assistive technologies
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

iOS Accessibility Agent Skill is a single-listing skill by Daniel Devesa Derksen-Staats that adds expert iOS accessibility guidance to any agent supporting the Agent Skills open format. It covers VoiceOver, Dynamic Type, Voice Control, Switch Control and Full Keyboard Access across UIKit and SwiftUI, plus cross-cutting practices like touch target sizes, contrast and Reduce Motion support.

The skill is deliberately honest about its limits: accessibility is not deterministic, and the README says the skill is a work in progress and an aid, not a substitute for testing with real users and assistive technologies.

## Installation

```bash
npx skills add https://github.com/dadederk/iOS-Accessibility-Agent-Skill --skill ios-accessibility
```

Manual install: clone the repository and install or symlink the `ios-accessibility/` folder following your tool's skills installation docs. The README links save-location docs for Codex, Claude Code and Cursor.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ios-accessibility | 1,044 | VoiceOver, Dynamic Type and assistive-technology guidance for accessible UIKit and SwiftUI development. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Accessibility bugs on iOS are easy to ship and hard to notice without the right mental model, because they rarely fail a unit test. This skill gives the agent platform-specific patterns for VoiceOver and Dynamic Type in both UIKit and SwiftUI, plus Voice Control, Switch Control and Full Keyboard Access, so an agent can audit a screen for real assistive-technology users.

The reference layout is progressive: one SKILL.md entry point plus sixteen focused reference files, so an agent loads only the guide it needs. The testing guidance is honest about automation's limits, which matters for a builder who might otherwise trust a UI test to prove accessibility.

## Usage

| You say | What happens |
|---|---|
| "Review this SwiftUI view for VoiceOver support" | Loads the VoiceOver SwiftUI reference and lists missing labels, traits and grouping. |
| "Make this UIKit label scale with Dynamic Type" | Loads the Dynamic Type UIKit reference and applies text styles and UIFontMetrics. |
| "Audit my screen for Switch Control" | Loads switch-control.md and checks scanning, grouping and custom actions. |
| "Are my touch targets large enough?" | Applies the cross-cutting good-practices reference on 44x44 point targets. |
| "How do I test this manually with VoiceOver?" | Loads testing-manual.md and walks the assistive-technology workflow. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dadederk/iOS-Accessibility-Agent-Skill/main/ios-accessibility/SKILL.md | head -12
```

The README validates the skill against the Agent Skills reference format with `npx skills-ref ios-accessibility/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ios-accessibility | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. The skill carries Pass on all three scanners with no Warn or Fail verdicts.

## Limitations

- Snapshot data, verified 2026-12-17: 1,044 combined installs across 1 indexed listing; 178 GitHub stars; MIT license; last pushed 2026-03-09. Counts drift over time.
- The skill is a work in progress and has not been exhaustively tested; the developer is responsible for validating any change it suggests before shipping.
- Accessibility is not deterministic: there is rarely a single correct fix, so evaluate options in context.
- Scope is iOS only; it is not a legal compliance service, a replacement for real-user testing, or a guide for web, Android or desktop platforms.

## Related

- [Apple Accessibility Skills - SwiftUI and AppKit Audit Setup](/hermes/skills/catalog/rgmez-apple-accessibility-skills-setup)
- [SwiftUI Skills - Apple Xcode Guidance for Agents Setup](/hermes/skills/catalog/ameyalambat-swiftui-skills-setup)
- [SwiftUI Design Skill - Anti-AI Slop Design Setup](/hermes/skills/catalog/wholiver-swiftui-design-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the skill as a guide to learn accessibility, not as a magic fix; validate with assistive technologies and real users.
- Load only the reference file you need; the sixteen guides are meant to be read selectively.
- Compare multiple valid options before choosing, since accessibility fixes trade off differently.
- Keep manual testing in the loop; automated checks cannot prove accessibility.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
