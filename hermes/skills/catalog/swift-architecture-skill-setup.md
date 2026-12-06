---
title: "Swift Architecture Skill - Eight Pattern Playbook Setup"
description: "efremidze/swift-architecture-skill: 2,158 installs; routes Swift features to the right architecture with per-pattern playbooks and PR checklists."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/swift-architecture-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "swift", "swiftui", "architecture", "ios"]
---

# Swift Architecture Skill - Setup Guide

**Source:** [efremidze/swift-architecture-skill](https://www.skills.sh/efremidze/swift-architecture-skill) via skills.sh - 2.2K combined installs across 1 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [efremidze/swift-architecture-skill](https://github.com/efremidze/swift-architecture-skill), 89 stars, MIT license, branch main, last pushed 2026-09-28, not archived. 1 SKILL.md files in a 75-file tree. Under swift-architecture-skill/, a SKILL.md router plus references/ with one playbook per architecture and a selection guide.

**Category:** Swift Architecture Guidance - MVP, MVVM, MVI, TCA, Clean, VIPER, Coordinator and Reactive playbooks for SwiftUI and UIKit.

**Quality Tier:** 🟡 Yellow - the single sampled skill is all-Pass on the three scanners.

One skill that fixes a specific and very common agent failure: LLMs default to MVVM for every Swift feature, regardless of what the codebase already does. This skill routes instead. Describe the feature, and it selects an architecture from the UI stack, state complexity and existing conventions, or validates the pattern you named before you commit to it. Each of the eight supported patterns - MVP, MVVM, MVI, TCA, Clean Architecture, VIPER, Coordinator and Reactive - has its own playbook in `references/` with code patterns, anti-pattern fixes, a testing strategy and a PR checklist.

The scoping is deliberate: guidance never bleeds across patterns, so a TCA session does not pick up MVVM view-model advice halfway through. Every playbook covers both SwiftUI and UIKit with async/await and actor-based concurrency, and a selection guide handles the case where the architecture is still undecided. CI parses the Swift fences across the playbooks so the examples stay syntactically valid as the guidance evolves.

## Installation

```bash
# Install through the skills CLI
npx skills add efremidze/swift-architecture-skill

# Or copy the folder into your agent
git clone https://github.com/efremidze/swift-architecture-skill
cp -r swift-architecture-skill/swift-architecture-skill ~/.claude/skills/
```

The repository validates its own skill in CI (`validate-skill.yml`), which is a useful signal for a single-file skill: the examples are checked on every push.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| swift-architecture-skill | 2,158 | Routes a feature to one architecture, then applies that pattern s playbook, anti-pattern fixes and PR checklist. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Architecture drift is quiet. An agent that answers every question with MVVM produces a codebase that is individually reasonable and collectively incoherent, and the cost lands months later in review. A router that respects the existing conventions prevents that at the source. The per-pattern PR checklists are also a cheap review gate a Hermes agent can apply before handing work back: they state what a TCA or VIPER change should contain, which is more specific than a generic style review. Because the skill is one file plus references, it costs little context until a Swift feature actually arrives.

## Usage

| You say | What happens |
|---|---|
| "Which architecture fits this feature?" | The skill reads the UI stack and state complexity, then selects a pattern and opens its playbook. |
| "Implement this screen with TCA" | The TCA playbook applies its reducer, dependency and testing conventions. |
| "We use VIPER here, keep it consistent" | The skill validates the fit and applies the VIPER playbook instead of defaulting to MVVM. |
| "Review this change against our architecture" | The pattern s PR checklist is applied to the diff. |
| "Should this be MVVM or MVI?" | The selection guide compares the two against the feature s state model. |

## Verification

```bash
# Confirm the skill landed
ls ~/.claude/skills/swift-architecture-skill/SKILL.md
# Read the router contract
curl -s https://raw.githubusercontent.com/efremidze/swift-architecture-skill/main/swift-architecture-skill/SKILL.md | head -n 20
# List the playbooks
curl -s https://api.github.com/repos/efremidze/swift-architecture-skill/contents/swift-architecture-skill/references | grep \"name\"
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| swift-architecture-skill | Pass | Pass | Pass |

Of the 3 sampled cells, 3 are Pass, 0 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 2,158 combined installs across 1 indexed listings; 89 GitHub stars; MIT; last pushed 2026-09-28. Counts drift over time.
- One skill at this snapshot with 2,158 installs, so the table is a single row by design rather than an incomplete list.
- Last push was 2026-09-28: the playbooks track Swift and SwiftUI as of that date, including Swift 6 concurrency, but not later releases.
- The skill chooses among eight patterns and does not arbitrate project politics; a team standard still has to be stated as a preference.
- The single sampled skill is all-Pass; the content is markdown guidance with no runtime code.
- Reactive and Coordinator coverage is lighter than the TCA and MVVM playbooks, which carry the most examples.

## Related

- [Swift Concurrency Agent Skill - Swift 6 Setup](/hermes/skills/catalog/avdlee-swift-concurrency-setup)
- [Swift iOS Skills - iOS 26 and SwiftUI Suite Setup](/hermes/skills/catalog/dpearson-swift-ios-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- State your team s architecture in the prompt; the skill validates a named pattern instead of overriding it.
- Use the selection guide when the architecture is undecided, then commit to one playbook for the rest of the feature.
- Run the pattern s PR checklist before review; it catches the omissions a style pass misses.
- Keep both SwiftUI and UIKit playbooks in scope on mixed codebases; each covers both stacks.
- Pin the commit: single-author skills change shape without a release note.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
