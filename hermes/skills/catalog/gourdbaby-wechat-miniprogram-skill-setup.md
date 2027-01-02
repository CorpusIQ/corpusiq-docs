---
title: "WeChat Mini Program Skill - Setup Guide"
description: "gourdbaby/wechat-miniprogram-skill: 1.6K combined installs across 2 listings; native JavaScript engineering rules for WeChat Mini Program development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gourdbaby-wechat-miniprogram-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "wechat", "miniprogram", "native javascript"]
---

# WeChat Mini Program Skill - Setup Guide

**Source:** [gourdbaby/wechat-miniprogram-skill](https://www.skills.sh/gourdbaby/wechat-miniprogram-skill) via skills.sh - 1.6K combined installs across 2 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 9 stars, no LICENSE file, `main` branch, last pushed 2026-01-23, a single root `SKILL.md` plus three rules files (`.antigravityrules`, `.cursorrules`, `.opencode-rules`), 6 files.
**Category:** WeChat Mini Program development (native JavaScript engineering rules)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

gourdbaby/wechat-miniprogram-skill is a single standardized rules skill that injects native JavaScript engineering constraints for WeChat Mini Program development into AI coding assistants such as Cursor, Antigravity and OpenCode. It exists because Mini Programs use a dual-thread architecture where generic web prompts routinely produce broken code.

The skill enforces the fixes for the common failure modes: partial `setData` updates through data paths instead of full calls, `rpx` units instead of `px`, `wx:key` on loops, `new Date()` date handling that replaces hyphens with slashes for iOS, and no TypeScript or cross-platform frameworks.

## Installation

The README installs the rules with the `add-skill` tool:

```bash
npx add-skill https://github.com/Gourdbaby/wechat-miniprogram-skill
```

The README carries no `npx skills add` line. The skills.sh listing command is `npx skills add gourdbaby/wechat-miniprogram-skill`, which installs the single root SKILL.md the same way.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wechat-miniprogram-skill | 1,576 | Native WeChat Mini Program engineering rules for performance, code size and compatibility: setData data paths, rpx, wx:key, Component over Page, and iOS date handling. |
| WeChat Mini Program Expert (Native JS) | 1 | The same skill indexed under its human-readable title; injects the same native JavaScript rules. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

WeChat Mini Programs are a big share of the Chinese app ecosystem, and their dual-thread architecture breaks assumptions a general coding prompt makes. A Hermes agent pointed at a Mini Program will otherwise default to web idioms, producing slow `setData` calls, `px` layouts that misrender on other devices, and `new Date()` crashes on iOS.

This skill is small and prescriptive: a fixed set of rules the agent applies before writing code, not a large workflow. That makes it cheap to load and reliable to follow, and it directly encodes the platform-specific pitfalls that are otherwise easy to get wrong.

## Usage

| You say | What happens |
|---|---|
| "Build a Mini Program page that lists products" | Loads the skill and writes WXML/WXSS/JS using rpx, wx:key and partial setData updates. |
| "Why is my date picker crashing on iOS" | The agent applies the hyphen-to-slash date fix and explains the compatibility rule. |
| "Make this list update without lag" | The agent switches to setData data paths for partial updates. |
| "Refactor this page into a reusable component" | The agent uses Component() over Page() for better setData performance. |
| "Check my Mini Program code for native issues" | The agent audits against the skill's bug-prevention rules and reports violations. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gourdbaby/wechat-miniprogram-skill/main/SKILL.md | head -8
```

After installing, read the SKILL.md frontmatter for the description and confirm the rules files landed in your project.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wechat-miniprogram-skill | Pass | Pass | Pass |
| WeChat Mini Program Expert (Native JS) | not parsed | not parsed | not parsed |

The primary listing carries Pass across all three scanners; the title-variant listing returned no parsed verdicts, so it is unreviewed. The skill itself is a static rules file with no bundled scripts or network calls.

## Limitations

- Snapshot data, verified 2027-01-01: 1,577 combined installs across 2 indexed listings; 9 GitHub stars; no LICENSE file; last pushed 2026-01-23. Counts drift over time.
- The README displays an MIT badge but the repository has no LICENSE file and GitHub reports no license, so reuse terms are ambiguous.
- Both indexed listings point at the same root SKILL.md; the title variant is not a separate skill.
- The rules are native JavaScript only; TypeScript, Taro and Uni-app are explicitly out of scope.
- The README install command uses `npx add-skill`, not the skills.sh CLI, so the two differ in casing and tooling.

## Related

- [WeChat Skyline Skills - Mini Program Rendering Setup](/hermes/skills/catalog/wechat-skyline-skills-setup)
- [Tencent CloudBase Agent Skills - WeChat Dev](/hermes/skills/catalog/tencent-cloudbase-agent-skills-setup)
- [WeChat Use Skill - Background WeChat Send CLI Setup](/hermes/skills/catalog/leeguooooo-wechat-use-setup)
- [md2wechat - WeChat Official Account Publishing Setup](/hermes/skills/catalog/geekjourneyx-md2wechat-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load the skill before writing any Mini Program code, not after; the rules prevent the bugs rather than fix them.
- Keep a copy of the rules files in the project so the constraints survive editor restarts.
- Treat the MIT badge as unverified until a LICENSE file actually appears in the repository.
- Use the skill's bug-prevention list as a review checklist even when the agent wrote code without it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
