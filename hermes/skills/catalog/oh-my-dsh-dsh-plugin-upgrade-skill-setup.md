---
title: "DSH Plugin Upgrade Skills - DeepSeek Harness Setup"
description: "oh-my-dsh/dsh-plugin-upgrade-skill: 2.3K combined installs across 12 listings; skills that migrate, test and debug DeepSeek Harness plugins."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/oh-my-dsh-dsh-plugin-upgrade-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "deepseek harness", "plugins", "migration"]
---

# DSH Plugin Upgrade Skills - Setup Guide

**Source:** [oh-my-dsh/dsh-plugin-upgrade-skill](https://www.skills.sh/oh-my-dsh/dsh-plugin-upgrade-skill) via skills.sh - 2.3K combined installs across 12 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 330 stars, MIT license, `main` branch, last pushed 2026-12-19, one folder per skill under `skills/<name>/SKILL.md` with references, scripts and examples, 15,728 files (most under benchmark artifacts).
**Category:** DeepSeek Harness plugin migration, testing, debugging and release
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 29 Pass, 6 Warn, 1 Fail.

oh-my-dsh/dsh-plugin-upgrade-skill is a community-built collection of skills that teach AI agents how to migrate DeepSeek Harness (DSH) plugins across breaking version upgrades. DSH is a framework where every feature is a plugin, and every new release can break old plugins; this repo turns the known traps into AI-readable upgrade cards plus twelve skills that do the inspection, migration, testing and release work.

The suite ships 276 upgrade cards covering version corridors from 0.1.0-rc.8 through 0.2.2-rc.5, a 65-task auto-graded benchmark, and a retrospective paper (arXiv:2609.30120) with full evaluation evidence. A unified workflow skill selects and sequences the other skills, and a framework-agnostic migration skill serves as the controlled comparison. The primary README is Simplified Chinese; an English README.en.md is included.

## Installation

Install from the skills.sh listing:

```bash
npx skills add oh-my-dsh/dsh-plugin-upgrade-skill
```

As a Claude Code plugin:

```bash
/plugin marketplace add oh-my-dsh/dsh-plugin-upgrade-skill
/plugin install dsh-plugin-upgrade-skill
```

Codex registers the marketplace without a direct install subcommand:

```bash
codex plugin marketplace add oh-my-dsh/dsh-plugin-upgrade-skill
```

Gemini CLI installs from the repo with `gemini skills install https://github.com/oh-my-dsh/dsh-plugin-upgrade-skill.git --path skills`, and Cursor users copy `skills/` into `.cursor/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| plugin-upgrade | 261 | Check whether a plugin needs upgrading, run the upgrade, and adapt old plugins to a new DSH version. |
| plugin-write | 236 | Create a DeepSeek Harness plugin with naming validation and central registry lookup. |
| plugin-runtime-debug | 224 | Diagnose a plugin that misbehaves only at runtime in the browser against exact host API semantics. |
| dsh-upgrade-audit | 224 | Audit external compatibility between two DSH versions and detect reverts into an upgrade report. |
| plugin-workflow | 219 | Coordinate the other skills across inspection, migration, testing and release with one status report. |
| plugin-test | 217 | Select the minimum sufficient test levels, including real-API end-to-end and docker smoke tests. |
| plugin-release | 215 | Package, publish and distribute DSH plugins with npm pack validation and release gates. |
| dsh-benchmark-case | 210 | Extract a real upgrade experience into an auto-graded Harbor benchmark exam task. |
| plugin-heavy-dep | 207 | Add a heavyweight browser dependency to a lightweight plugin with lazy-loading safeguards. |
| generic-migration | 123 | Framework-agnostic plugin migration methodology: inventory coupling, stage, verify in layers. |
| plugin-fleet-sweep | 112 | Sweep the whole installed plugin fleet for breaks after a host upgrade, then fix and release per plugin. |
| plugin-fast-adapt | 13 | Fast adaptation pipeline that skips upgrade cards: resolve the target version, fetch the official guide, scan for breaking changes, then smoke-test. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Version migrations are where agent skills earn their keep: the change set is large, the failure modes are subtle, and the correct answer is a contract, not a guess. This suite is built precisely around that, with upgrade cards that record what broke, why, and how to fix it, ordered by version corridor. A Hermes agent doing a DSH plugin migration can load the workflow skill and let it hand off to the right specialist instead of reasoning from raw release notes.

The suite is also unusually evidence-driven: a 65-task benchmark where the same agent runs with and without the skill, and a retrospective paper that checks whether a higher score actually means the migration advice satisfied the target version contract. The paper's own finding is sobering: a scoring bug let a path guard that skipped parent directories earn full marks, so higher scores did not always mean correct advice. That is exactly the kind of honesty a builder should want in a tool they are about to trust.

For builders outside the DSH ecosystem, generic-migration is the portable asset: a framework-agnostic methodology for migrating any plugin across a breaking upstream release, with no DSH-specific facts, which the repo itself uses as the controlled comparison.

## Usage

| You say | What happens |
|---|---|
| "Check this DSH plugin and let me choose whether to upgrade, test or publish." | plugin-workflow loads and offers its capability menu, then generates a staged ledger with confirmation gates. |
| "Upgrade this plugin from 0.1.1 to 0.1.2. What breaking changes are there?" | plugin-upgrade loads, reads the upgrade cards for the corridor, and adapts the plugin after showing a plan. |
| "Compare DSH 0.1.5 and 0.1.7 for breaking changes and reverts." | dsh-upgrade-audit loads and produces an upgrade-report directory. |
| "The host just upgraded. Sweep my installed plugin fleet for silent breaks." | plugin-fleet-sweep loads and runs the per-plugin fix and release loop. |
| "Write a new DSH plugin and check the name does not collide." | plugin-write loads and walks naming validation plus optional registry lookup. |
| "Turn this migration into a benchmark exam task." | dsh-benchmark-case loads and produces a Harbor task with fixture, judge and solution. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/oh-my-dsh/dsh-plugin-upgrade-skill/main/skills/plugin-upgrade/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/oh-my-dsh/dsh-plugin-upgrade-skill/main/skills/plugin-workflow/SKILL.md | head -12
```

After installing, confirm the skills registered and note that the primary README is Simplified Chinese; read README.en.md for the English walkthrough.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| plugin-upgrade | Pass | Warn | Fail |
| plugin-write | Pass | Pass | Warn |
| plugin-runtime-debug | Pass | Pass | Pass |
| dsh-upgrade-audit | Pass | Pass | Warn |
| plugin-workflow | Pass | Pass | Warn |
| plugin-test | Pass | Pass | Warn |
| plugin-release | Pass | Pass | Pass |
| dsh-benchmark-case | Warn | Pass | Pass |
| plugin-heavy-dep | Pass | Pass | Pass |
| generic-migration | Pass | Pass | Pass |
| plugin-fleet-sweep | Pass | Pass | Pass |
| plugin-fast-adapt | Pass | Pass | Pass |

All 12 indexed listings were sampled: 29 Pass, 6 Warn and 1 Fail across the three scanners. The single Fail is a Snyk verdict on plugin-upgrade, the main migration skill, and dsh-benchmark-case carries a Gen Agent Trust Hub Warn, so review those two before relying on them.

## Limitations

- Snapshot data, verified 2026-12-24: 2,261 combined installs across 12 indexed listings; 330 GitHub stars; MIT; last pushed 2026-12-19. Counts drift over time.
- The primary README is Simplified Chinese; the English README.en.md exists but some skill descriptions in the repo are Chinese-only.
- The repo is large (15,728 files), dominated by benchmark result artifacts that are irrelevant to the skills themselves.
- Upgrade cards are corridor-specific and some corridors are still drafts pending upstream review, so coverage is not complete for every version edge.
- plugin-fast-adapt is a snapshot of the separate taxueseek/plugin-fast-adapt repo and is not orchestrated by the unified workflow.

## Related

- [DonnFelker Plugin Marketplace - Dev Workflow Skills Setup](/hermes/skills/catalog/donnfelker-plugin-marketplace-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [FuDesign2008 Open Skills - Jira, Git and Workflow Setup](/hermes/skills/catalog/fudesign-open-skills-setup)
- [Jess Agent Skills - GitHub Workflow Suite Setup](/hermes/skills/catalog/jssblck-agents-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Call plugin-workflow first for any multi-step job; it selects the skills and gates each write, run and publish.
- Prefer the read-only health-check first; it is recommended but never auto-executed, so you stay in control.
- Keep the SKILL.md and its references folder together when copying by hand; do not copy only one file.
- Read the benchmark docs before trusting a score; the paper shows a higher score did not always mean correct advice.
- For an existing plugin crossing versions, use plugin-write's built-in version-adaptation workflow before coding against the target contract.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
