---
title: "Xzhih App Icon Skill - Icon Packaging Suite Setup"
description: "xzhih/app-icon-skill: 0.5K combined installs across 3 listings; generate, package, repair and verify layered app icons from briefs and brand assets."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xzhih-app-icon-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "app icons", "icon design", "apple icon composer"]
---

# Xzhih App Icon Skill - Setup Guide

**Source:** [xzhih/app-icon-skill](https://www.skills.sh/xzhih/app-icon-skill) via skills.sh - 0.5K combined installs across 3 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 141 stars, no LICENSE file, `main` branch, last pushed 2026-12-13, two skills under `skills/<skill>/SKILL.md` with scripts, references and examples, 106 files.
**Category:** App icon design and packaging (generation, repair, verification, Apple Icon Composer)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

xzhih/app-icon-skill packages app icon work as two skills: app-icon-gen creates, converts, repairs and verifies layered app icons, and app-icon-template-creator extracts a reusable style template from reference icons. It supports generic SVG/PNG output plus optional Apple Icon Composer bundles.

The workflow is verification-first: it keeps source evidence, separates preview assets from app assets, and runs structured verification reports so a result can be inspected, repaired and reused rather than trusted on sight.

## Installation

Install one skill by name with the skills CLI:

```bash
npx skills@latest add xzhih/app-icon-skill --skill app-icon-gen
npx skills@latest add xzhih/app-icon-skill --skill app-icon-template-creator
```

The scripts require Node.js 22+ and npm. For template work, install both skills and use a raster image generator; the README asks you to test at least three different app concepts and verify an Apple package for at least one of them.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| app-icon-gen | 280 | Create, convert, repair and verify layered app icons from a brief, brand mark, SVG or existing package. |
| app-icon-template-creator | 171 | Extract a reusable style template from reference icons and test it across app concepts. |
| app-icon-skill | 2 | Repository-level listing; the source that bundles app-icon-gen and app-icon-template-creator. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

App icons are small but high-stakes: a bad mark ships everywhere, and a flattened PNG cannot be edited or repaired. This suite matters because it treats the icon as a package, not a picture, keeping source evidence, layered assets and a verification report alongside the render so a Hermes agent can re-open and fix a result instead of starting over.

The template skill is the reusable half of the loop: extract a style from a reference icon, reconstruct it, then test the template across different app concepts before trusting it. That is exactly the discipline a builder wants when a brand mark must stay consistent across a whole portfolio of apps.

## Usage

| You say | What happens |
|---|---|
| "Create an app icon package for a finance app named Ledgerly" | Loads app-icon-gen and produces rounded and unrounded assets plus a verification report. |
| "Convert this SVG logo into a verified icon package" | Loads app-icon-gen to rebuild the logo as clean layers with source evidence. |
| "Repair this Icon Composer package" | Loads app-icon-gen to inspect geometry, material and package checks, then regenerate. |
| "Turn this reference icon into a reusable template" | Loads app-icon-template-creator to reconstruct the style and test it across apps. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xzhih/app-icon-skill/main/skills/app-icon-gen/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/xzhih/app-icon-skill/main/skills/app-icon-template-creator/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory. The scripts under each skill's `scripts/` folder run locally and need Node.js 22+ and npm.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| app-icon-gen | Pass | Pass | Pass |
| app-icon-template-creator | Pass | Pass | Pass |
| app-icon-skill | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings, with 9 Pass, 0 Warn and 0 Fail across the three scanners. Every sampled skill clears all three scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 453 combined installs across 3 indexed listings; 141 GitHub stars; no LICENSE file; last pushed 2026-12-13. Counts drift over time.
- The repository has no LICENSE file, so treat it as unlicensed until the owner clarifies terms.
- The app-icon-skill listing (2 installs) is the repository-level source; only app-icon-gen and app-icon-template-creator have dedicated SKILL.md files.
- Apple-rendered PNG exports need the local `ictool` and target platforms; native packages need a dedicated adapter.
- The scripts require Node.js 22+ and npm.

## Related

- [Design Playful App Icons - App Icon Design Skill Setup](/hermes/skills/catalog/chunkithwang-design-playful-app-icons-setup)
- [Better Icons - Icon Search Skill Setup](/hermes/skills/catalog/better-auth-better-icons-setup)
- [Logo Design Skill - Brand Mark Generation Framework](/hermes/skills/catalog/logo-design-skill-setup)
- [IP as Logo - Mascot Logo Design Skill Setup](/hermes/skills/catalog/ip-as-logo-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the result, not the skill name; app-icon-gen handles generation, repair and packaging in one flow.
- For templates, install both skills and test the template across at least three app concepts.
- Keep source evidence: request origin files and verification reports, not just the final PNG.
- Repair from the spec and regenerate, instead of patching generated assets by hand.
- Request Icon Composer output only when you need a layered Apple bundle.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
