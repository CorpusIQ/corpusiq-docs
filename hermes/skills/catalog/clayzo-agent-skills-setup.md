---
title: "Clayzo Agent Skills - Animation Authoring and Shipping Setup"
description: "clayzo/agent-skills: 1.1K combined installs across 2 indexed listings; author and ship Clayzo animations in TypeScript, iOS and web."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/clayzo-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "typescript", "motion design"]
---

# Clayzo Agent Skills - Setup Guide

**Source:** [clayzo/agent-skills](https://www.skills.sh/clayzo/agent-skills) via skills.sh - 1.1K combined installs across 2 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-12-13, two skills at `skills/clayzo-animation-authoring/` and `skills/clayzo-animation-shipping/` with references and a release.json (35 files).
**Category:** Animation / motion design authoring
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 2 Fail.

Clayzo ships two official agent skills for animation work. clayzo-animation-authoring routes authoring work to typed mechanics, motion, visual craft, effects, preview and review references; clayzo-animation-shipping routes integration and export work to shipping, preflight, review and loop references.

The top-level router files stay concise, and detailed references load only when a request needs them. The authoring skill covers motion direction and timing, vector morphs, product interactions, 2.5D parallax, 3D scenes, particles, custom shaders and revision-bound self-review; the shipping skill covers renderer selection, React or Next integration, SwiftUI, assets and fonts, deployment and export preflight.

## Installation

Install the two public skills with the open agent skills installer:

```bash
npx skills add clayzo/agent-skills
```

The installer detects supported agents and prompts for project or global scope. To target an agent or run non-interactively, use the standard `--agent`, `--global` and `--yes` flags.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| clayzo-animation-authoring | 532 | Author or edit Clayzo animations in TypeScript: motion, morphs, 2.5D, 3D, shaders. |
| clayzo-animation-shipping | 529 | Ship an animation as web, iOS or macOS, or rendered media; preflight and export. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Animation authoring is heavy on tacit knowledge: timing curves, morph construction, shader parameters, preview discipline and self-review are all decisions that are hard to encode in a prompt and easy to get wrong by hand. Clayzo packages that knowledge as progressive-disclosure references that load only when a specific task needs them.

The split between authoring and shipping is the useful part for builders. Authoring owns the creative decisions; shipping owns everything after the animation exists, from renderer selection through export preflight to approving the exact revision being released. Keeping those two skills separate stops an agent from conflating "make it move well" with "make it deploy cleanly".

The self-review and loop-verification references are worth studying even if you never touch Clayzo: they encode the discipline of checking an animation against its own intent before shipping, which is the motion-design equivalent of a pre-publication gate.

## Usage

| You say | What happens |
|---|---|
| "Animate this hero section" | clayzo-animation-authoring routes to motion recipes, timing and preview references. |
| "Make a 2.5D parallax scene" | The authoring skill loads orbit camera and 2.5D references for the scene. |
| "Add a custom shader to this" | The authoring skill applies shader and effect parameter references. |
| "Ship this animation to the web" | clayzo-animation-shipping selects a renderer and packages the playback artifact. |
| "Put this animation in an iOS app" | The shipping skill applies SwiftUI integration and asset or font references. |
| "Is this revision ready to release?" | The shipping skill runs export preflight and loop verification on the exact revision. |

## Verification

Confirm the authoring skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/clayzo/agent-skills/main/skills/clayzo-animation-authoring/SKILL.md | head -12
```

Both skills live at `skills/<name>/SKILL.md`; the installer discovers them from the repository root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| clayzo-animation-authoring | Pass | Pass | Fail |
| clayzo-animation-shipping | Pass | Pass | Fail |

The sample covers 2 of 2 indexed listings: 4 Pass, 0 Warn and 2 Fail. Both skills carry a Fail on Snyk, so review the dependencies and the reference files before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,061 combined installs across 2 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2026-12-13. Counts drift over time.
- The repository carries no LICENSE file and GitHub reports no license; treat licensing as unconfirmed before shipping the skills into client work.
- Both skills carry a Snyk Fail verdict; the authoring and shipping reference files should be reviewed before trusting them in production.
- The suite is two skills; there is no umbrella router, so name the skill you want or install both.
- The repo is young (5 stars, first push late 2026); the reference set may still be evolving.

## Related

- [Callicrate Skills - AGENTS.md & Documentation Authoring](/hermes/skills/catalog/callicrate-skills-setup)
- [Cypress AI Toolkit - E2E Testing Skills](/hermes/skills/catalog/cypress-ai-toolkit-setup)
- [Hermes Agent Self-Evolution - Auto-Learning Skill Framework](/hermes/skills/catalog/hermes-agent-self-evolution-setup)
- [Pulumi Agent Skills - Infrastructure as Code Setup](/hermes/skills/catalog/pulumi-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Route authoring questions to clayzo-animation-authoring and deployment or export questions to clayzo-animation-shipping; do not mix them.
- Let the reference files load on demand rather than reading the whole suite up front; the routers stay concise for a reason.
- Run the self-review reference before asking for changes, so feedback lands on the current revision.
- Use export preflight and loop verification as a release gate; approve the exact revision being released, not a fresh render.
- Check the skill's release.json when version-specific behavior matters.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
