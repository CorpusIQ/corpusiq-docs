---
title: "Ken Guru Skills - Presentation and Devcontainer Suite Setup"
description: "ken-guru/skills: 0.8K combined installs across 22 listings; presentation planning, drafting, rendering, review plus devcontainer and research skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ken-guru-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "presentations", "slide deck", "devcontainer", "diagrams"]
---

# Ken Guru Skills - Setup Guide

**Source:** [ken-guru/skills](https://www.skills.sh/ken-guru/skills) via skills.sh - 0.8K combined installs across 22 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-18, standalone skills under `skills/<name>/SKILL.md` and a presentation suite nested under `skills/presentation/<name>/SKILL.md`, 247 files.
**Category:** Presentation building and development-environment setup (slide decks, diagrams, charts, sources, devcontainers)
**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 45 Pass, 14 Warn, 1 Fail.

ken-guru's skills collection ships a presentation suite and a set of standalone skills for building and reviewing slide decks, plus a family of devcontainer setup skills. The presentation suite plans, drafts, renders and reviews a Marp slide deck with speaker notes, using standalone skills for sources, diagrams, charts and generated images.

skills.sh indexes 22 listings, but several high-install names in the index (structure-agenda, build-presentation, discover-presentation, generate-slides, generate-images, proofread-presentation, generate-diagrams and presentation-validation) have no matching directories in the current tree; the repository was restructured into the presentation suite and standalone skills after those listings were indexed.

## Installation

```bash
npx skills@latest add ken-guru/skills --skill unslop
npx skills@latest add ken-guru/skills --skill setup-devcontainer
npx skills@latest add ken-guru/skills --skill setup-claude-devcontainer
```

The README documents installing standalone skills one at a time with `npx skills@latest add ken-guru/skills --skill <name>`. Standalone skills live at `skills/<name>/SKILL.md`; suite members live one level deeper at `skills/<suite>/<name>/SKILL.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| structure-agenda | 85 | Indexed listing with no matching directory in the current tree. |
| build-presentation | 85 | Indexed listing with no matching directory in the current tree. |
| discover-presentation | 84 | Indexed listing with no matching directory in the current tree. |
| generate-slides | 83 | Indexed listing with no matching directory in the current tree. |
| generate-images | 70 | Indexed listing with no matching directory in the current tree; the tree ships a `generating-images` skill. |
| proofread-presentation | 60 | Indexed listing with no matching directory in the current tree. |
| generate-diagrams | 58 | Indexed listing with no matching directory in the current tree; the tree ships a `creating-diagrams` skill. |
| unslop | 52 | Edits prose to remove AI tells while preserving meaning, tone, technical precision, structured output and explicit user style preferences. |
| presentation-validation | 51 | Indexed listing with no matching directory in the current tree. |
| setup-devcontainer | 46 | Generates a shared devcontainer baseline (Ubuntu, Node, GitHub CLI, one persistent config volume), optionally with SSH deploy-key automation and a default-deny egress firewall. |
| setup-copilot-devcontainer | 21 | Installs GitHub Copilot CLI into an existing shared devcontainer, idempotently, with optional skill sync. |
| setup-codex-devcontainer | 21 | Installs Codex into an existing shared devcontainer, idempotently, with a sandbox capability grant and optional skill sync. |
| setup-claude-devcontainer | 21 | Installs Claude Code into an existing shared devcontainer, idempotently, with an optional YOLO alias and optional skill sync. |
| setup-antigravity-devcontainer | 21 | Installs Antigravity into an existing shared devcontainer, idempotently, with optional skill sync. |

The remaining 8 indexed listings range from 3 to 3 installs (reviewing-presentation, researching-sources, rendering-slides, planning-presentation, generating-images, drafting-slides, creating-diagrams and creating-charts).

## Why This Matters for Hermes Agents

Building a slide deck is a pipeline, not a prompt: planning, drafting, rendering and reviewing each need different checks, and this suite gives each step its own skill with evals that assert when the skill should not fire. A Hermes agent that plans first and drafts only after the storyline is approved produces decks whose claims are cited and whose slides pass a legibility and accessibility review.

The standalone skills matter for agents that render outputs: creating-charts and creating-diagrams build accessible Vega-Lite charts and D2 diagrams with alt text and source captions, and researching-sources vets and organizes sources into a Source Set, flagging prompt-injection content as untrustworthy. The devcontainer family is a rare operational asset: one skill generates a hardened, default-deny shared devcontainer, and four companion skills install each AI CLI idempotently with network allowlists derived from a Network Manifest.

The drift between the install index and the current tree matters for builders who install by name: several high-install names no longer exist in the tree, so install by the current README skill names rather than the indexed names.

## Usage

| You say | What happens |
|---|---|
| "Plan a talk on our launch" | Loads planning-presentation, interviews you until audience, goal and premises are clear, and writes an approved storyline. |
| "Turn this storyline into slides" | Loads drafting-slides and drafts a Marp deck with headings, speaker notes and citations per slide. |
| "Export the deck to PDF" | Loads rendering-slides and renders HTML, a tagged PDF and a speaker-notes script. |
| "Review my deck before I present" | Loads reviewing-presentation and reports factual, legibility and accessibility fixes. |
| "Find credible sources for this report" | Loads researching-sources and builds a vetted Source Set, flagging conflicting or untrustworthy claims. |
| "Set up a devcontainer for our repo" | Loads setup-devcontainer and generates a shared, firewall-hardened devcontainer baseline. |
| "Add Claude Code to that devcontainer" | Loads setup-claude-devcontainer and installs Claude Code idempotently with optional skill sync. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ken-guru/skills/main/skills/unslop/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ken-guru/skills/main/skills/presentation/drafting-slides/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| structure-agenda | Pass | Pass | Pass |
| build-presentation | Pass | Pass | Pass |
| discover-presentation | Pass | Pass | Warn |
| generate-slides | Pass | Pass | Warn |
| generate-images | Fail | Pass | Pass |
| proofread-presentation | Pass | Pass | Pass |
| generate-diagrams | Pass | Pass | Pass |
| unslop | Pass | Pass | Pass |
| presentation-validation | Pass | Pass | Pass |
| setup-devcontainer | Pass | Warn | Pass |
| setup-copilot-devcontainer | Pass | Warn | Warn |
| setup-codex-devcontainer | Warn | Warn | Warn |
| setup-claude-devcontainer | Warn | Warn | Warn |
| setup-antigravity-devcontainer | Pass | Warn | Pass |
| reviewing-presentation | Pass | Pass | Pass |
| researching-sources | Pass | Pass | Warn |
| rendering-slides | Pass | Pass | Warn |
| planning-presentation | Pass | Pass | Pass |
| generating-images | Pass | Pass | Pass |
| drafting-slides | Pass | Pass | Pass |

The sample covers 20 of 22 indexed listings, with 45 Pass, 14 Warn and 1 Fail across the three scanners. The single Fail lands in generate-images (Gen Agent Trust Hub), and the devcontainer skills carry the most Warnings, with setup-codex-devcontainer and setup-claude-devcontainer at Warn across all three scanners. The other two listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 782 combined installs across 22 indexed listings; 1 GitHub star; MIT; last pushed 2026-12-18. Counts drift over time.
- Eight indexed listings (structure-agenda, build-presentation, discover-presentation, generate-slides, generate-images, proofread-presentation, generate-diagrams and presentation-validation) carry install counts but have no matching directories in the current tree.
- Only 20 of the 22 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The presentation suite members live under `skills/presentation/<name>/SKILL.md`, one nesting level deeper than the standalone skills.
- The suite is young (1 GitHub star at snapshot), so treat the workflows as opinionated but lightly battle-tested.

## Related

- [PPT Agent Skills - Code-Driven Presentation Generation Setup](/hermes/skills/catalog/sunbigfly-ppt-agent-skills-setup)
- [Slide Design Skill - AI Presentation Engine Setup](/hermes/skills/catalog/slidespeak-slide-design-skill-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)
- [Guizang PPT Skill - Editorial HTML Slide Decks](/hermes/skills/catalog/guizang-ppt-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install standalone skills one at a time with `--skill <name>`; the suite members are not listed as top-level skills.
- Plan before drafting: the suite refuses to build slides until the storyline is approved.
- Let researching-sources gate external facts; it flags conflicting and prompt-injection content.
- The devcontainer family installs idempotently, so re-running a setup skill after the container exists is safe.
- Install by the current README names, not the stale indexed names, since several indexed names no longer exist in the tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
