---
title: "Pete K Agent Skills - UI Development and Tuning Setup"
description: "petekp/agent-skills: 3.6K combined installs across 54 listings; UI development, parameter tuning, and design iteration skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/petekp-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "ui development", "typography", "design iteration", "macos"]
---

# Pete K Agent Skills - Setup Guide

**Source:** [petekp/agent-skills](https://www.skills.sh/petekp/agent-skills) via skills.sh - 3.6K combined installs across 54 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [petekp/agent-skills](https://github.com/petekp/agent-skills), 10 stars, no LICENSE file (the README declares MIT), branch main, last pushed 2026-06-04, archived. 54 skills live under skills/<name>/SKILL.md, most with a references directory, plus a Claude plugin marketplace manifest and two helper scripts.

**Category:** UI development, parameter tuning, and design iteration skills for coding agents.

**Quality Tier:** 🟡 Beta. 10 of 54 listings sampled; Gen Agent Trust Hub and Socket both Pass on all 10, Snyk reports 9 Pass and 1 Warn (proposal-review); the repository is archived and ships no LICENSE file (the README declares MIT).

pete's agent skills are a small, opinionated toolkit aimed at the part of UI work where coding agents drift the most: design taste. Instead of an agent improvising a type scale or winging macOS conventions, the suite hands it concrete rules for typography, native macOS app design, interaction design, and aesthetic polish, then adds workflow skills for studying codebases, reviewing proposals, and tuning parameters live. The collection is broad (54 listings), but it is held together by one idea: give the agent a reference to follow rather than a prompt to riff on.

Two skills deserve special mention. tuning-panel scaffolds a live parameter panel (leva for React, tweakpane for vanilla JS, native SwiftUI controls) so a human can drag sliders while the agent watches the change land, which turns design iteration from blind edits into a real feedback loop. And optimize-agent-docs builds a retrieval-optimized manifest over the agent's own documentation, which is the kind of self-maintenance a long-running project quietly needs.

## Installation

The repository documents two install paths: the whole set through the add-skill CLI, or individual skills through Claude Code:

```bash
# Install all skills
npx add-skill petekp/agent-skills

# Or install individually via Claude Code
/plugin install petekp/agent-skills
```

The skill bodies carry the guidance; the `references/` directories hold the supporting catalogs, patterns, and templates each skill draws on.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| typography | 543 | Applying professional typography to build readable, hierarchical interfaces: type scales, font pairing, line height, measure, variable fonts, and dark mode. |
| macos-app-design | 452 | Building native macOS apps with SwiftUI or AppKit that feel like good Mac citizens: menu bars, toolbars, Liquid Glass, and SF Symbols. |
| optimize-agent-docs | 316 | Building a retrieval-optimized knowledge layer over agent docs in dotfiles, with a manifest mapping task contexts to knowledge chunks. |
| codebase-study-guide | 244 | Generating a pedagogically-grounded study guide that onboards you or a team onto an unfamiliar codebase. |
| unix-macos-engineer | 117 | Expert Unix and macOS systems work: shell scripting, launchd, Homebrew, networking, process management, and troubleshooting. |

The remaining 49 skills hold between 1 and 109 installs each and are not tabled here; they span explainer-visuals (109), interaction-design (101), proposal-review (76), dead-code-sweep (62), tuning-panel (55), rust (47), deep-research (47), and dozens more design, research, and workflow helpers.

## Why This Matters for Hermes Agents

This suite targets the exact failure modes that make agent-built UI look machine-made. The typography and macos-app-design skills replace a generic house style with platform-specific rules, so an agent stops producing text-heavy layouts with no hierarchy or web-styled macOS windows. The tuning-panel skill is the standout for iteration: rather than an agent editing values blind and re-running the app, it scaffolds a live panel so a human can drag sliders and watch the change land in real time. optimize-agent-docs and codebase-study-guide shift the agent from consuming context to organizing it, which is what keeps a long-running project from drowning its own context window. For a builder, the collection is a reference more than a dependency: the repository is archived, so treat these skills as starting points to copy and adapt rather than a maintained component to depend on.

## Usage

| You say | What happens |
|---|---|
| Set up a typographic scale for this app | The typography skill applies type scale, line height, and measure guidance for a readable, hierarchical layout. |
| Make this feel like a native macOS app | The macos-app-design skill guides menu bar, toolbar, and Liquid Glass design decisions. |
| Create a tuning panel to tweak these animations | The tuning-panel skill scaffolds a parameter panel with leva, tweakpane, or SwiftUI controls. |
| Optimize my agent docs for retrieval | The optimize-agent-docs skill builds a manifest mapping task contexts to knowledge chunks. |
| Help me learn this codebase | The codebase-study-guide skill generates a structured onboarding study guide. |
| Write a launchd script for this service | The unix-macos-engineer skill applies shell and launchd patterns for the macOS service. |
| Review this design proposal | The proposal-review skill chunks the proposal and produces structured reviewer feedback. |

## Verification

```bash
npx add-skill petekp/agent-skills
curl -sL https://raw.githubusercontent.com/petekp/agent-skills/main/skills/typography/SKILL.md | head -12
curl -sL https://raw.githubusercontent.com/petekp/agent-skills/main/skills/macos-app-design/SKILL.md | head -12
```

The raw SKILL.md paths return 200 (probed 2026-12-11). All 54 skill directories live under `skills/` in the repository, each with its own SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| typography | Pass | Pass | Pass |
| macos-app-design | Pass | Pass | Pass |
| optimize-agent-docs | Pass | Pass | Pass |
| codebase-study-guide | Pass | Pass | Pass |
| unix-macos-engineer | Pass | Pass | Pass |
| explainer-visuals | Pass | Pass | Pass |
| interaction-design | Pass | Pass | Pass |
| proposal-review | Pass | Pass | Warn |
| dead-code-sweep | Pass | Pass | Pass |
| manual-testing | Pass | Pass | Pass |

10 of 54 listings were sampled; all 10 carry real verdicts. The single Warn is proposal-review on Snyk; the other 9 are Pass on all three services.

## Limitations

- Snapshot data, verified December 11, 2026: 3,586 combined installs across 54 indexed listings; 10 GitHub stars; no LICENSE file (the README declares MIT); last pushed 2026-06-04. Counts drift over time.
- The repository is archived, so the skills are frozen at their last push; fork it if you need to evolve any skill.
- Only 10 of 54 listings were sampled for security verdicts; the other 44 are unverified.
- The suite leans toward macOS and UI work, so several skills will be inert in a backend-only or non-Apple codebase.
- The README documents the add-skill and Claude Code installers; it does not ship a LICENSE file despite the MIT statement.

## Related

- [Good CSS - Opinionated Modern CSS Skill Setup](/hermes/skills/catalog/vojtaholik-good-css-setup/)
- [Craft - Design Engineering Concepts](/hermes/skills/catalog/craft-setup/)
- [Apple Design Skill - HIG Review Across Frameworks](/hermes/skills/catalog/apple-design-skill-setup/)
- [Kinetic Typography Skills - Animated Text for Agents](/hermes/skills/catalog/kinetic-typography-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Lift the typography and macos-app-design skills first; they carry the most transferable design rules and are the two most-installed.
- Treat the suite as a fork source: the repo is archived, so copy the skills you want into your own skills directory rather than depending on the upstream.
- Ask for a tuning panel whenever a task involves "tweak these values until it looks right"; the live slider loop beats blind edits.
- Rename or drop the stack-specific skills you will not use so the agent is not nudged toward tools that are absent from your setup.
- Audit proposal-review (the one Snyk Warn) before letting it near documents you have not vetted.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
