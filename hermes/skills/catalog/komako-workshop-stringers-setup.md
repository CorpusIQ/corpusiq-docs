---
title: "Stringers Skills - Indie Mobile App Stack Setup"
description: "komako-workshop/stringers: 1.3K combined installs across 1 listing; an open-source indie mobile app stack for agents with UI styles and motions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/komako-workshop-stringers-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "mobile", "ios", "swiftui", "aso"]
---

# Stringers Skills - Setup Guide

**Source:** [komako-workshop/stringers](https://www.skills.sh/komako-workshop/stringers) via skills.sh - 1.3K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 2,140 stars, MIT license, `main` branch, last pushed 2026-12-24, one routing skill at `skills/stringers/SKILL.md` with ten reference files and two scripts, 360 files.
**Category:** Indie mobile app design, monetization, ASO and App Store preflight for agents
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 0 Warn, 2 Fail.

komako-workshop/stringers is an open-source indie mobile app stack for AI coding agents, shipped as a single nine-track routing skill. One install gives an agent 300+ iOS UI styles, 100 on-device 60fps SwiftUI and Expo motions, 160 real iPhone paywall flows, 1,000 top-earning storefronts for ASO, a 26-rule offline App Store preflight scanner, and a 520k-app market intelligence API.

The pitch is real-device mobile craft and live App Store commercial truth that coding agents otherwise lack. The skill loads only the track a job needs, and most tracks work zero-login; a free API key unlocks the full 23-tool data set. The repo is the public access layer, with data pipelines and backend services kept private.

## Installation

Install from the skills.sh listing:

```bash
npx skills add komako-workshop/stringers
```

As a Claude Code plugin, use `/plugin marketplace add komako-workshop/stringers` then `/plugin install stringer@stringers`. Nine tracks work zero-login; a free `STRINGERS_API_KEY` from stringers.io unlocks all 23 tools. The bundled preflight scanner runs directly from the skill directory, and an optional market-data CLI installs with a single curl.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| stringers | 1,255 | Route any indie mobile app question across discover, design, motion, paywalls, ASO, preflight, ads and design skills. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Mobile shipping is full of measurements a generic agent invents: paywall pricing, screenshot sizes, App Review rejection rules, and 60fps motion physics. Stringers replaces that guessing with curated data and a deterministic scanner, so a Hermes agent building an iOS or Expo app can load one routing skill and get grounded defaults instead of generic purple-gradient UI.

The preflight scanner is the most agent-friendly piece: a single zero-dependency Python file that reads a project, never modifies it, never touches the network, and scans a 2,000-file repo in about a second, reporting blockers with file, line and the Apple guideline number. That is a clean fit for a pre-commit or pre-submit hook in an agent loop. The 807 tested open-source design skills and the 54 bilingual playbooks are also reusable research for a builder assembling their own skill stack.

The honest framing is also worth copying: revenue, downloads and paywall figures are paired with the billing-backlash percentage, the share of one and two star reviews complaining about paywalls, so an agent studies what earns without blindly copying a high-revenue paywall that triggers review bombs.

## Usage

| You say | What happens |
|---|---|
| "Which mobile app niches still have newcomers earning in the last 3 months?" | The discover track queries the 520k-app database and returns earning niches and early-bird apps. |
| "Redesign this SwiftUI screen so it does not look AI-generated." | The design track shortlists UI styles on a live board and locks a numerical DESIGN.md. |
| "Add a tactile 60fps spring balance counter to this screen." | The motion track pulls a verified SwiftUI or Expo motion source by index. |
| "Benchmark 3 real earning paywalls for my habit app." | The convert track returns paywall flows with monthly revenue and billing-backlash percentages. |
| "Preflight this Expo app for App Store review." | The ship track runs the 26-rule scanner and reports blockers with fixes. |
| "Pull winning video ads for my niche and write a 15-second launch script." | The grow track searches ad plays and teardowns, then drafts the script and hook variants. |

## Verification

Confirm the routing skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/komako-workshop/stringers/main/skills/stringers/SKILL.md | head -12
```

After installing, confirm the bundled scanner runs with `python3 <skill-dir>/scripts/stringer-preflight .` and read `references/preflight.md` for the 26 rules.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| stringers | Fail | Pass | Fail |

The single indexed listing carries 1 Pass, 0 Warn and 2 Fail across the three scanners: a Gen Agent Trust Hub Fail and a Snyk Fail, with Socket passing. Review the stringers security page on skills.sh and the repo's scripts before relying on it in production.

## Limitations

- Snapshot data, verified 2026-12-24: 1,255 combined installs across 1 indexed listing; 2,140 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Only one indexed listing was sampled for the security verdicts above, and it carries two Fail verdicts, so treat it as community code pending your own review.
- The free tier is read-only trial data; five of the 23 tools and higher quota need the free API key, and the underlying data pipelines are not in this repo.
- Articles, teardowns and datasets on stringers.io belong to Stringers and are not MIT; quote with credit and a link.
- The market-data and preflight CLIs are separate single-file tools that are not part of the skill install itself.

## Related

- [Arize Phoenix Skills - LLM Observability for Agents](/hermes/skills/catalog/arize-phoenix-skills-setup)
- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup)
- [Ghost Editor - AI Video Editing for Agents Setup](/hermes/skills/catalog/kurbaitaev-ghost-editor-setup)
- [OpenFilm - AI Video Agent for Coding Agents Setup](/hermes/skills/catalog/openfilm-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load only the track a job needs; the routing skill pulls the reference file for that track rather than all nine.
- Pair paywall research with the billing-backlash percentage so you do not copy a high-revenue flow that earns one-star reviews.
- Run the preflight scanner read-only first and fix only what you approve; it never modifies the project.
- Save your API key to `~/.config/stringers/key` with mode 600 instead of pasting it into chat.
- Use the 807 tested design skills and 54 playbooks as research before assembling your own skill stack.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
