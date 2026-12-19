---
title: "Mobile App Design Standards - iOS and Android UI Setup"
description: "awesome-skills/mobile-app-design: 1.1K combined installs across 1 listing; mobile UI/UX guidance for iOS, Android, accessibility and React Native."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/awesome-skills-mobile-app-design-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "mobile", "ui/ux", "accessibility", "react native"]
---

# Mobile App Design Standards - Setup Guide

**Source:** [awesome-skills/mobile-app-design](https://www.skills.sh/awesome-skills/mobile-app-design) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 120 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-02-05, a root `SKILL.md` with `references/` (7 files), `examples/` (4) and `scripts/` (3), 16 files.
**Category:** Mobile UI/UX design
**Quality Tier:** 🟡 Yellow. No parsed skills.sh verdicts for the sampled skill; treat as community code pending your own review.

The skills.sh listing is titled "Mobile App Design Standards" (repo slug mobile-app-design). It is a single comprehensive skill that turns an agent into a mobile app design reviewer, covering the iOS Human Interface Guidelines, Android Material Design 3, WCAG 2.1 AA accessibility standards and React Native best practices.

The repo uses progressive disclosure: a lean SKILL.md core with the principles, and detailed references for iOS, Android, accessibility, performance, common mistakes, platform differences and UI library selection. Four working code examples and three validation scripts round it out, so the skill can both advise and audit.

## Installation

The README's install path is a clone into the Claude Code skills directory:

```bash
cd ~/.claude/skills
git clone https://github.com/awesome-skills/mobile-app-design.git
```

The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add awesome-skills/mobile-app-design
```

The skill is discovered automatically on the next agent session.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mobile-app-design | 1,091 | Mobile UI/UX design standards: iOS HIG, Material Design 3, WCAG 2.1 AA accessibility and React Native performance patterns. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Mobile review work is full of small, checkable rules that agents get wrong from memory: 44 pt versus 48 dp touch targets, 4.5:1 contrast for body text, FlatList virtualization flags. This skill turns those into references plus three runnable validators, so the agent can check a screen instead of guessing.

The validation scripts are the standout: a Python contrast checker, a bash touch-target validator and an accessibility auditor that emits fix suggestions. Giving an agent executable checks instead of prose advice is what turns a reviewer into an auditor, and Hermes can reuse that pattern for its own UI work.

The progressive-disclosure layout (lean SKILL.md, heavy references, code examples) is also a good skill-authoring template: context stays cheap until a topic actually needs the deep docs.

## Usage

| You say | What happens |
|---|---|
| "Design a profile screen following iOS guidelines" | The skill loads the iOS reference and applies HIG navigation, type and spacing. |
| "Review my app's accessibility" | The skill checks labels, roles, contrast and touch targets against WCAG 2.1 AA. |
| "What is the minimum touch target size on Android?" | The skill answers 48 by 48 dp (44 by 44 pt on iOS). |
| "Optimize this FlatList performance" | The skill applies getItemLayout, windowSize and other virtualization flags. |
| "Check contrast ratios in my color palette" | The agent runs the contrast checker script against your foreground/background pairs. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/awesome-skills/mobile-app-design/main/SKILL.md | head -12
```

After cloning, exercise the three validators:

```bash
python scripts/check-contrast.py "#FFFFFF" "#000000"
./scripts/validate-touch-targets.sh src/screens
./scripts/accessibility-audit.sh src/components --fix-suggestions
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| Mobile App Design Standards | not parsed | not parsed | not parsed |

The single indexed listing has no parsed verdicts on any scanner (all three read not parsed), so there is no scanner data to report; treat the skill as community code and review its scripts before running them.

## Limitations

- Snapshot data, verified 2026-12-19: 1,091 combined installs across 1 indexed listing; 120 GitHub stars; no LICENSE file (the README states MIT); last pushed 2026-02-05. Counts drift over time.
- The skills.sh listing name ("Mobile App Design Standards") contains spaces; the repo slug is mobile-app-design.
- There is no LICENSE file in the repo even though the README states MIT; treat it as unlicensed until confirmed.
- The skill is guidance text plus three small validation scripts; it does not modify code itself.
- Last pushed 2026-02-05, so the guidance may lag current iOS and Android releases.
- The security scanners returned "not parsed" for the listing, so there is no independent security signal yet.

## Related

- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [React Native Update Skill - OTA Update Integration Setup](/hermes/skills/catalog/react-native-update-skill-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the contrast checker before finalizing any palette: `python scripts/check-contrast.py "#FG" "#BG"`.
- Validate touch targets with `./scripts/validate-touch-targets.sh src/screens --strict` to catch undersized buttons.
- Point the accessibility auditor at a component directory with `--fix-suggestions` to get concrete fixes.
- Keep SKILL.md lean and push detail to references/, matching the skill's progressive-disclosure design.
- Use the platform-differences reference when a screen must feel native on both iOS and Android.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
