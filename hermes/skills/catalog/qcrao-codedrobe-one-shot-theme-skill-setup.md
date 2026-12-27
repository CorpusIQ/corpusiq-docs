---
title: "CodeDrobe Skills - Codex Theme Creation and Management"
description: "qcrao/codedrobe-one-shot-theme-skill: 0.4K combined installs across 4 listings; create, install and switch Codex desktop themes from one sentence."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/qcrao-codedrobe-one-shot-theme-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "codex", "theming"]
---

# CodeDrobe Skills - Setup Guide

**Source:** [qcrao/codedrobe-one-shot-theme-skill](https://www.skills.sh/qcrao/codedrobe-one-shot-theme-skill) via skills.sh - 0.4K combined installs across 4 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 1 star, Apache-2.0 license, `main` branch, last pushed 2026-07-18, skills under `skills/<name>/SKILL.md` with references, assets and scripts, 47 files.
**Category:** Codex desktop theming
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 8 Pass, 4 Warn, 0 Fail.

CodexSkins CodeDrobe Skills create, discover, install, switch, verify and submit OpenAI Codex desktop themes on macOS or Windows. The skills use @codedrobe/core as their only theming runtime and add an authoring, restart, watcher and visual-verification workflow.

The public entry point and catalog live at codexskins.org. This repository is derived from the Apache-2.0 licensed CodeDrobe/skills codedrobe-theme skill and keeps its Core-only runtime and safety boundaries.

## Installation

Install one skill at a time, targeting Codex:

```bash
npx skills add qcrao/codedrobe-one-shot-theme-skill \
  --skill codedrobe-one-shot-theme \
  --global \
  --agent codex \
  --yes
```

Replace the skill name with codedrobe-theme-finder, codedrobe-theme-manager or codedrobe-theme-submitter when that is the capability needed; install only one for the current request.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codedrobe-one-shot-theme | 252 | Create, package, apply and verify a new Codex theme from one sentence. |
| codedrobe-theme-manager | 114 | Download with SHA-256 verification, apply or switch through one watcher, verify and restore. |
| codedrobe-theme-submitter | 1 | Validate a preview, require confirmation, and submit to the CodexSkins moderation queue. |
| codedrobe-theme-finder | 1 | Search the machine-readable CodexSkins catalog. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Theming an agent desktop is a small, fiddly task that is easy to get wrong: a theme must be authored, packaged, applied through one watcher and visually verified, and a bad theme can change host appearance settings. CodeDrobe wraps that into four skills so a Hermes agent can produce and verify a theme instead of pasting CSS and hoping.

For builders, the safety boundaries matter. The manager downloads with SHA-256 verification and routes all changes through one owned watcher, and restore stays available through the manager's restore_theme.mjs helper. When a theme changed Codex host settings, full restoration also needs a Codex restart, and the manager reports restart-required.

The submitter is worth calling out: it requires explicit confirmation and submits to the CodexSkins moderation queue without an account or API key, so publishing is a deliberate act rather than an accidental one.

## Usage

| You say | What happens |
|---|---|
| "Create and install a new Codex theme" | Loads codedrobe-one-shot-theme, generates artwork, packages a reversible theme, applies it and verifies the renderer. |
| "Find a theme from the catalog" | Loads codedrobe-theme-finder and searches the machine-readable CodexSkins catalog. |
| "Switch to a different theme" | Loads codedrobe-theme-manager and applies or switches through one owned watcher. |
| "Revert my theme" | Loads codedrobe-theme-manager and restores the previous theme. |
| "Publish my theme" | Loads codedrobe-theme-submitter, confirms, and submits to the moderation queue without an account. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/qcrao/codedrobe-one-shot-theme-skill/main/skills/codedrobe-one-shot-theme/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/qcrao/codedrobe-one-shot-theme-skill/main/skills/codedrobe-theme-manager/SKILL.md | head -8
```

After applying a theme, verify the active Codex renderer visually before declaring it done.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codedrobe-one-shot-theme | Warn | Pass | Warn |
| codedrobe-theme-manager | Warn | Pass | Pass |
| codedrobe-theme-submitter | Pass | Pass | Pass |
| codedrobe-theme-finder | Pass | Pass | Warn |

All 4 indexed listings carry a sampled verdict, with 8 Pass, 4 Warn and 0 Fail across the three scanners. The Warn cells are Gen Agent Trust Hub on codedrobe-one-shot-theme and codedrobe-theme-manager, plus Snyk on codedrobe-one-shot-theme and codedrobe-theme-finder. Re-check the skills.sh pages before production use.

## Limitations

- Snapshot data, verified 2026-12-26: 368 combined installs across 4 indexed listings; 1 GitHub star; Apache-2.0; last pushed 2026-07-18. Counts drift over time.
- Windows support is beta: CodeDrobe Core's Windows launcher is implemented but awaiting published hardware verification.
- macOS installation uses a detached launchctl watcher; Windows uses a hidden detached PowerShell worker.
- The repo is derived from CodeDrobe/skills and keeps a Core-only runtime with the same safety boundaries.

## Related

- [CodexThemes Skills - Theme Build and Install Setup](/hermes/skills/catalog/codexthemes-skills-setup)
- [anydesign - Design System Extraction Skill Setup](/hermes/skills/catalog/uxkero-anydesign-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Canva Skills - Design Workflows for Agents](/hermes/skills/catalog/canva-sdks-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time; each request needs only one capability.
- Use codedrobe-theme-manager for downloads and switching so SHA-256 verification and one watcher stay consistent.
- Approve the restart when the manager reports restart-required, since host appearance changes need a full Codex restart.
- Use the visual-verification workflow to confirm the active renderer before declaring a theme done.
- Keep restore_theme.mjs handy as the reversible escape hatch for any theme change.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*