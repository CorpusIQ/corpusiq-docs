---
title: "Super UX Skills - Product Behavior and UX Setup"
description: "ssheleg/super-ux: 4,251 installs across 7 listings; vision, UX scenarios, flows, audits, copywriting and brand-voice skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/super-ux-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "ux", "product design", "copywriting"]
---

# Super UX Skills - Setup Guide

**Source:** [ssheleg/super-ux](https://www.skills.sh/ssheleg/super-ux) via skills.sh - 4.3K combined installs across 7 indexed listings; first seen 2026-12-06 (morning sweep).

**GitHub:** [ssheleg/super-ux](https://github.com/ssheleg/super-ux), 8 stars, MIT license, branch main, last pushed 2026-12-04, not archived. Seven SKILL.md files under plugins/super-ux/skills/, one per skill, packaged as a Claude Code plugin with a plugin.json manifest.

**Category:** Product and UX Skills - vision, scenarios, flows, foundation, audits, copywriting and brand voice.

**Quality Tier:** 🟠 Orange - the trust and Socket scanners pass on every sampled skill, but Snyk flags two Fail cells, so treat the copy skills with review.

This is a small, tightly-scoped product-behavior suite rather than a sprawling prompt library. The seven skills share one idea: the product's intent lives in a set of files under docs/ux/ (vision.md, foundation.md, scenarios.md) and every later skill reads them before acting. `vision` writes what the product is and refuses to become; `ux-foundation` defines personas, actors and jobs-to-be-done; `ux-scenarios` turns a feature or behavior change into reusable scenarios; `ux-flows` designs the screens and states; `ux-audit` checks the codebase against the scenario base and writes an evidence-backed report.

Each skill ships a refusal phrase and a "not for" clause that keeps the agent from over-reaching - copywriting defers voice to brand-voice, ux-flows defers the visual system to a separate design skill. The trigger keywords are bilingual (English and Russian), which is unusual but harmless; the skill bodies are in English. `brand-voice` and `copywriting` are the two practical-commerce skills: one sets tone, terminology and canonical facts, the other writes the UI strings and landing copy that a user actually reads.

## Installation

```bash
# Generic install through the skills.sh CLI
npx skills add ssheleg/super-ux

# Or as a Claude Code plugin
/plugin marketplace add ssheleg/super-ux
/plugin install super-ux@super-ux
```

The plugin path installs all seven skills at once; the CLI path lets you pick individually. Skills land under the agent's skills directory as super-ux-<name> after the plugin install, or under the per-skill folder from the CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ux-flows | 633 | Design how users move through a product: flows, screen states, wireframes and mockups. |
| ux-audit | 622 | Verify the codebase against the UX scenario base with an evidence-backed audit report. |
| ux-scenarios | 618 | Write reusable UX scenarios for a new feature or a user-facing behavior change. |
| ux-foundation | 616 | Define personas, actors, jobs-to-be-done, journeys and churn in docs/ux/foundation.md. |
| copywriting | 591 | Write UI strings, landing copy, store listings, posts, ads and email. |
| brand-voice | 587 | Define tone of voice, terminology, canonical facts and register for a product. |
| vision | 584 | Write the product vision: what it is, why it exists, what it refuses to become. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Most agent output drifts because the agent has no stable statement of what the product is. This suite makes that statement a file the agent reads first. Because every downstream skill defers to vision and foundation, a scenario or a screen the agent writes is traceable back to a stated intent instead of invented on the spot. The audit skill is the useful counterweight: it checks the shipped code against the same scenario base, so the plan and the code are measured against one source. For a builder shipping UI with an agent, the value is consistency across sessions and the ability to point at why a choice was made. The two copy skills round it out but carry the Snyk Fail cells, so review their output rather than trusting it blind.

## Usage

| You say | What happens |
|---|---|
| "Write our product vision" | vision drafts docs/ux/vision.md with an alignment rule and a list of what the product refuses to be. |
| "Define personas and jobs-to-be-done" | ux-foundation writes personas, actors, JTBD and journeys to docs/ux/foundation.md. |
| "Make a scenario for this feature" | ux-scenarios turns the feature into reusable scenarios in docs/ux/scenarios.md. |
| "Design the flows for onboarding" | ux-flows produces flows, screen states and wireframes. |
| "Audit the code against our UX" | ux-audit checks the codebase against the scenario base and writes a report. |
| "Write the landing copy" | copywriting drafts UI strings and landing text against the brand voice. |

## Verification

```bash
# Confirm a skill landed after a plugin install
ls ~/.claude/skills/ | grep super-ux
# Read the ux-flows contract before install
curl -s https://raw.githubusercontent.com/ssheleg/super-ux/main/plugins/super-ux/skills/ux-flows/SKILL.md | head -n 12
# Confirm the plugin manifest
curl -s https://raw.githubusercontent.com/ssheleg/super-ux/main/plugins/super-ux/.claude-plugin/plugin.json
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ux-flows | Pass | Pass | Warn |
| ux-audit | Pass | Pass | Warn |
| ux-scenarios | Pass | Pass | Warn |
| ux-foundation | Pass | Pass | Warn |
| copywriting | Pass | Pass | Fail |
| brand-voice | Pass | Pass | Fail |
| vision | Pass | Pass | Warn |

Of the 21 sampled cells, 14 are Pass, 5 are Warn, and 2 are Fail (both Snyk, on copywriting and brand-voice).

## Limitations

- Snapshot data, verified 2026-12-06: 4,251 combined installs across 7 indexed listings; 8 GitHub stars; MIT; last pushed 2026-12-04. Counts drift over time.
- The suite is opinionated about a docs/ux/ file layout; reconcile it with your own project structure before adoption.
- Two skills carry Snyk Fail cells (copywriting, brand-voice), so treat their output as draft copy that a human reviews.
- Trigger keywords are bilingual English and Russian; if you have other languages in play, add them to the skill notes.
- Last push was 2026-12-04, so the set is current, but individual skills change without a release note.

## Related

- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [UI Skills - Design Engineer Skill Registry Setup](/hermes/skills/catalog/ibelick-ui-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run vision and ux-foundation before any scenario work; the later skills read those files first.
- Keep the docs/ux/ files in version control so the audit has a fixed baseline to check against.
- Use ux-audit as a pre-release gate, not a one-off review; it is cheap to re-run.
- Treat copywriting and brand-voice output as drafts: both carry a Snyk Fail cell.
- The "not for" clauses are the design: let each skill stay in its lane instead of writing one mega-prompt.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
