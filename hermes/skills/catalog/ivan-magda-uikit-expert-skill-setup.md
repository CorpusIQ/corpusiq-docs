---
title: "UIKit Expert Skill - Swift UIKit Guidance Setup"
description: "ivan-magda/uikit-expert-skill: 1.2K combined installs across 1 listing; correct, modern UIKit code across lifecycle, memory and iOS 13-27 APIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ivan-magda-uikit-expert-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "uikit", "swift", "ios"]
---

# UIKit Expert Skill - Setup Guide

**Source:** [ivan-magda/uikit-expert-skill](https://www.skills.sh/ivan-magda/uikit-expert-skill) via skills.sh - 1.2K combined installs across 1 indexed listing; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 10 stars, MIT license, `main` branch, last pushed 2026-12-20, `plugin/skills/uikit-expert/SKILL.md` layout with 61 files.
**Category:** Swift UIKit development
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

uikit-expert is a single agent skill that teaches correct, modern UIKit code in Swift, targeting the recurring mistakes AI coding assistants make: geometry work in the wrong lifecycle method, missing weak self in escaping closures, deprecated cell APIs and misconfigured navigation bars. It ships in the Agent Skills format and works with any assistant that reads SKILL.md or AGENTS.md, including Claude Code, Cursor, Windsurf and Codex.

The entry SKILL.md routes the agent through one of three workflows (review, improve, implement) and points it at fourteen self-contained reference files spanning lifecycle, Auto Layout, collection views, memory, concurrency and iOS 13 through 27 APIs. The skill draws a hard line: always and never only for correctness, consider and suggest for optimizations, and it enforces no architecture or formatting.

## Installation

```bash
npx skills add https://github.com/ivan-magda/uikit-expert-skill --skill uikit-expert
```

Claude Code plugin users can instead add the marketplace and install the skill with `/plugin marketplace add ivan-magda/uikit-expert-skill` then `/plugin install uikit-expert@uikit-expert-skill`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| uikit-expert | 1,183 | Write, review or improve UIKit code for view controller lifecycle, Auto Layout, collection views, memory management and modern iOS APIs. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill is a focused antidote to a specific failure mode: LLMs produce plausible but subtly wrong UIKit code. The references are correctness-first, each with correct and incorrect Swift examples, a why for every recommendation and a checklist, which gives an agent the facts it needs to catch geometry, retain-cycle and cell-reuse bugs.

The scope discipline is the transferable lesson. The skill reserves always and never for correctness only, presents optimizations as suggestions, and mandates no architecture or formatting. That framing keeps the guidance useful without imposing an opinionated structure.

For a Hermes agent, the three-workflow router (review, improve, implement) is a clean pattern: one entry point that picks the right reference file for the task, with iOS version coverage from 13 through 27.

## Usage

| You say | What happens |
|---|---|
| "Review this UIKit code for lifecycle and memory issues" | Runs the review workflow and checks the lifecycle and memory references. |
| "Fix a collection view cell that shows the previous image after reuse" | Runs the improve workflow against the cell-reuse and image-loading references. |
| "Build a form that keeps the active field above the floating keyboard" | Runs the implement workflow using the keyboard-scroll reference. |
| "Migrate this view to diffable data sources" | Pulls the modern-collection-views reference with correct examples. |
| "Adopt Swift 6 concurrency in this view controller" | Pulls the concurrency-main-thread reference for MainActor and Task lifecycle. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ivan-magda/uikit-expert-skill/main/plugin/skills/uikit-expert/SKILL.md | head -12
```

After installing, confirm the skill loaded by checking that the agent cites the workflow and checklists from SKILL.md and jumps into a specific reference file for the task. Run `npx skills list` in the project, or `npx skills list -g` for global installs.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| uikit-expert | Pass | Pass | Pass |

The single sampled listing passes all three scanners. The skill is pure guidance with no bundled runtime or network code, so the residual risk is low; review the reference files before relying on them in production code.

## Limitations

- Snapshot data, verified 2026-12-22: 1,183 combined installs across 1 indexed listing; 10 GitHub stars; MIT license; last pushed 2026-12-20. Counts drift over time.
- The skill does not cover SwiftUI-only code.
- Guidance spans iOS 13 through 27, so a given reference may not apply to older deployment targets.
- The top-level `uikit-expert` symlink points to `plugin/skills/uikit-expert`; clones from before 1.4.1 should be updated to 1.4.3 to restore the link.

## Related

- [Swift Concurrency Agent Skill - Swift 6 Setup](/hermes/skills/catalog/avdlee-swift-concurrency-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Cloudflare Security Audit Skill - Agent Code Auditing Setup](/hermes/skills/catalog/cloudflare-security-audit-setup)
- [Core Data Agent Skill - Expert Core Data Guidance Setup](/hermes/skills/catalog/core-data-agent-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Confirm the skill loaded by checking the agent cites the workflow and checklists from SKILL.md and names a specific reference file.
- For collection views, prefer the modern-collection-views reference over deprecated cell.textLabel patterns.
- The skill is correctness-first; it will not mandate MVVM, VIPER or Coordinator architecture.
- If a global update reports "No matching skills found" from a pre-1.4.0 install, reinstall once with the same agents to refresh the saved path.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
