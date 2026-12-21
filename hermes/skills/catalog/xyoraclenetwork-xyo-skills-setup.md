---
title: "XYO Skills - XL1 and XYO Blockchain Development Setup"
description: "xyoraclenetwork/xyo-skills: 0.8K combined installs across 9 listings; XL1 and XYO blockchain development skills for AI coding assistants."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xyoraclenetwork-xyo-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "blockchain", "web3", "dapp"]
---

# XYO Skills - Setup Guide

**Source:** [xyoraclenetwork/xyo-skills](https://www.skills.sh/xyoraclenetwork/xyo-skills) via skills.sh - 0.8K combined installs across 9 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 4 stars, LGPL-3.0 license, `main` branch, last pushed 2026-12-20, skills at `skills/<name>/SKILL.md` with progressive-loading sub-files (352 files).
**Category:** Blockchain / Web3 development
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 21 Pass, 4 Warn, 2 Fail.

XYO Skills is XYOracleNetwork's domain layer for building on XL1 (XYO Layer One) and the XYO protocol. The repository owns the XYO and XL1 knowledge, pattern, scaffold, testing, and dapp-kit skills, while the two base layers, xy-development and xy-toolchain, are authored in the companion ariestools-skills suite and shipped here only as redirect stubs.

Skills use progressive loading: each SKILL.md is a lightweight router that directs the agent to read sub-files on demand, keeping context small until a specific topic is needed. The repository also ships an evals suite that grades the skills against named behaviors.

## Installation

Name the XYO skills explicitly, and install the base ariestools-skills suite last so its canonical copies of xy-development and xy-toolchain win:

```bash
npx skills add XYOracleNetwork/xyo-skills --skill xyo-knowledge --skill xl1-knowledge --skill xl1-patterns --skill xl1-testing --skill xl1-dapp-kit --skill xl1-scaffold --skill xl1-build -y
npx skills add ariestools/ariestools-skills --skill '*' -y
```

For a global install, add `-g`. The Claude Code and Codex marketplaces ship the eight domain skills through mirror repos (`xyo-claude-plugin` and `xyo-codex-plugin`), but this repository is the source of truth for the skill content.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xyo-knowledge | 186 | XYO Protocol 2.0 domain: payloads, bound witnesses, schemas, and the module system. |
| xl1-knowledge | 156 | XL1 chain, datalakes, gateway, and browser wallet knowledge. |
| xl1-patterns | 155 | Prescriptive design patterns for multi-party XL1 dApps. |
| xl1-testing | 120 | Test and verify XL1 work; owns the dApp Definition of Done gate. |
| xy-toolchain | 65 | Redirect stub; the canonical skill lives in ariestools-skills. |
| xy-development | 65 | Redirect stub; the canonical skill lives in ariestools-skills. |
| xl1-dapp-kit | 38 | Headless XL1 dApp architecture via the dapp-kit packages. |
| xl1-scaffold | 25 | Bootstrap a new XL1 application. |
| xl1-build | 19 | Interactive planning wizard for new XL1 dApps. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

This suite is a worked example of layering domain skills: knowledge and patterns at the bottom, scaffold and testing above, with a Definition of Done gate owned by a single skill. That separation keeps each skill focused and lets the router load only what a task needs.

The progressive-loading design is worth copying for any large knowledge base. Instead of one giant SKILL.md, each entry point is a router that points to sub-files by topic, so an agent pays context cost only for the pages it actually reads.

The redirect-stub pattern is also instructive: when a skill migrates to another suite, a stub that says "canonical lives elsewhere" is safer than a stale copy, but it requires the install order discipline the README spells out.

## Usage

| You say | What happens |
|---|---|
| "How do I build on XL1?" | xl1-knowledge loads chain, datalake, and gateway docs on demand. |
| "Design a multi-party dApp" | xl1-patterns applies the architecture principles and recipes. |
| "Scaffold a new XL1 React app" | xl1-scaffold bootstraps the project from presets. |
| "Plan my vague dApp idea" | xl1-build runs the planning wizard and produces a concrete spec. |
| "Verify this XL1 change" | xl1-testing picks the right local or testnet verification and enforces the Definition of Done. |
| "Check this XYO payload schema name" | xyo-knowledge routes schema naming and cross-SDK conformance. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xyoraclenetwork/xyo-skills/main/skills/xyo-knowledge/SKILL.md | head -12
```

The repo also ships an evals suite and a validate-skills workflow; run the marketplace build scripts or evals to confirm a local checkout is consistent before contributing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xyo-knowledge | Pass | Pass | Fail |
| xl1-knowledge | Pass | Pass | Warn |
| xl1-patterns | Pass | Pass | Fail |
| xl1-testing | Pass | Pass | Warn |
| xy-toolchain | Pass | Pass | Pass |
| xy-development | Pass | Pass | Pass |
| xl1-dapp-kit | Pass | Pass | Warn |
| xl1-scaffold | Pass | Pass | Warn |
| xl1-build | Pass | Pass | Pass |

The sample covers all 9 indexed listings, for 21 Pass, 4 Warn, and 2 Fail across the three scanners. Every skill passes the Gen Agent Trust Hub and Socket; the two Fail verdicts are xyo-knowledge and xl1-patterns on Snyk.

## Limitations

- Snapshot data, verified 2026-12-21: 829 combined installs across 9 indexed listings; 4 GitHub stars; LGPL-3.0 license; last pushed 2026-12-20. Counts drift over time.
- Two skills, xy-development and xy-toolchain, are redirect stubs only; install ariestools-skills last so its canonical copies are not overwritten.
- Two skills carry a Snyk Fail verdict (xyo-knowledge and xl1-patterns); review before production use.
- The skills provide instructions and reference docs, not runtime code; building on XL1 still requires the XYO and XL1 packages.
- A ninth domain skill, xyo-sub-protocol, exists in the tree but is not among the nine skills.sh listings above.

## Related

- [Paperthin - Agentic Design Patterns Toolkit Setup](/hermes/skills/catalog/paperthin-skills-setup)
- [UiPath Skills - RPA and Agent Automation Setup](/hermes/skills/catalog/uipath-skills-setup)
- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always install ariestools-skills last so the canonical xy-development and xy-toolchain copies sit on top of the stubs.
- Avoid `--all` or `--skill '*'` for this suite; name the skills explicitly to keep the stubs out.
- Use `pnpm xy skills defaults` in XY/XYO repos to install both sources with the correct defaults.
- Follow the progressive-loading pointers rather than pasting whole sub-files into context.
- Confirm the dApp Definition of Done gate in xl1-testing before reporting any XL1 work complete.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
