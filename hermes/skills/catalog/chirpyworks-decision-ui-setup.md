---
title: "Decision UI - Decision-First Dashboard Skill Setup"
description: "chirpyworks/decision-ui: 0.1K combined installs across 1 listing; a decision-first UI skill that turns dashboards into decision interfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chirpyworks-decision-ui-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "dashboards", "data visualization", "product design"]
---

# Decision UI - Setup Guide

**Source:** [chirpyworks/decision-ui](https://www.skills.sh/chirpyworks/decision-ui) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-10-10, one skill at `skills/decision-ui/SKILL.md` with `house-style.md` and a `references/` directory, 67 files.
**Category:** Data product design (decision-first dashboards and analytics interfaces)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Decision UI is a single open Agent Skill for data-heavy product design. It teaches coding agents to organize dashboards, admin tools, operations consoles and analytics products around the decision a person must make, instead of defaulting to equal-weight KPI cards and decorative chart collections.

The method runs four operating modes (build, audit, reframe, chart) over a six-layer hierarchy from attention to verification, and it ships four synthetic before/after field studies as designed demonstrations. This is a pre-1.0 release (0.1.0-rc.3) with a clean, no-key, no-network runtime.

## Installation

Install the skill with the skills CLI, or run it once without keeping a local install:

```bash
npx skills add chirpyworks/decision-ui
npx skills use chirpyworks/decision-ui --skill decision-ui
```

The GitHub README also documents a verified non-interactive install form (`npx skills@1.7.0 add chirpyworks/decision-ui --skill decision-ui -a <agent> -y`). Install smoke tests pass for Claude Code, Codex, Cursor, Gemini CLI and GitHub Copilot targets. The skill needs no API key, telemetry, runtime service or network request after installation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| decision-ui | 128 | Design, audit or reframe data-heavy dashboards and consoles as decision interfaces instead of metric collections. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Generated dashboards tend to look complete while leaving the reasoning to the user: every KPI gets equal weight, charts are picked for variety, and anomalies are highlighted with no path to action. Decision UI starts from the actor, the decision, the time horizon and the available action, then selects hierarchy and visualization. For a Hermes agent building an analytics or operations screen, that is the difference between a card wall and a tool someone can actually act with.

The method is opinionated but honest: it distinguishes observed association from validated cause, requires every layer of the default hierarchy to earn its space, and treats accessibility as part of decision integrity. The four operating modes give an agent a clear entry point whether it is building from a brief, auditing an existing screen, reframing metric-first layout, or choosing a chart.

## Usage

| You say | What happens |
|---|---|
| "Build a retention dashboard" | Loads decision-ui in BUILD mode and structures the screen around the decision to make. |
| "Audit my analytics screen" | Loads decision-ui in AUDIT mode and finds the highest-impact structural problems. |
| "Reframe this KPI wall" | Loads decision-ui in REFRAME mode and replaces metric-first layout with decision-first IA. |
| "Which chart fits this question" | Loads decision-ui in CHART mode and picks a chart from the analytical question. |
| "Design an SRE incident console" | Loads decision-ui and walks the six-layer hierarchy from attention to verification. |

## Verification

Confirm the canonical skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chirpyworks/decision-ui/main/skills/decision-ui/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger and mode wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| decision-ui | Pass | Pass | Pass |

The single sampled listing is clean across all three scanners: 3 Pass, 0 Warn and 0 Fail. The skill needs no API key, telemetry or network access after installation.

## Limitations

- Snapshot data, verified 2026-12-30: 128 combined installs across 1 indexed listing; 0 GitHub stars; MIT license; last pushed 2026-10-10. Counts drift over time.
- This is a pre-1.0 release (0.1.0-rc.3); the repository notes client-level activation and behavior are still being evaluated.
- The four before/after field studies are designed demonstrations, not measured agent benchmarks or evidence of faster decisions.
- The method is opinionated and may be too prescriptive for screens where a decision-first framing does not fit.

## Related

- [Arco Design Skill - React and Vue Component Reference Setup](/hermes/skills/catalog/arco-design-arco-design-skill-setup)
- [Lucian UX/UI Skills - Interactive UI Elements Setup](/hermes/skills/catalog/seokwoooo-lucian-uxui-setup)
- [affectUI - React UI for AI Agents Setup](/hermes/skills/catalog/flohoeller-affectui-setup)
- [Claude Code UI UX Skill - AI Design Intelligence Setup](/hermes/skills/catalog/nicohodt-claude-code-ui-ux-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Fork the skill when the team needs persistent house rules, and keep those in skills/decision-ui/house-style.md.
- Complete the core test sentence (the user opens this view to decide X before Y) before designing any page.
- Choose charts by analytical question, not by visual variety; an exact lookup stays a table.
- Use REFRAME to keep the data and business goal while replacing metric-first layout.
- Do not collapse the small evaluation set into claims of universal superiority.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
