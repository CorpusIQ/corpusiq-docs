---
title: "Harness Engineering - Agent-First Repo Playbook Setup"
description: "broomva/harness-engineering: 0.4K combined installs across 1 listing; harness playbook for smoke, tests, boundaries and entropy checks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/broomva-harness-engineering-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "harness", "agent engineering", "ci", "reliability"]
---

# Harness Engineering - Setup Guide

**Source:** [broomva/harness-engineering](https://www.skills.sh/broomva/harness-engineering) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 26 stars, MIT license, `main` branch, last pushed 2026-06-28, skill at .skills/harness-engineering-playbook/SKILL.md with a root SKILL.md and asset templates for workflows, docs and scripts.
**Category:** Agent harness engineering and reliability
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

broomva/harness-engineering packages the harness-engineering-playbook skill, which implements OpenAI Harness Engineering practices in any repository. It is for setting up or refactoring agent-first workflows: writing or upgrading AGENTS.md and PLANS.md, creating deterministic smoke/test/lint/typecheck harness commands, defining strict architecture boundaries and data-shape contracts, wiring observability, and adding entropy-control checks with CI automation for reliable autonomous runs.

The repo is deprecated and has migrated to the broomva/skills monorepo, with a six-month deprecation window that ends 2026-12-27. The old install command still resolves during the window, but new installs should point at the monorepo, which fixes a remote root-install script-drop hazard.

## Installation

New installs should use the monorepo:

```bash
npx skills add broomva/skills --skill harness-engineering-playbook
```

The old command continues to resolve through the deprecation window:

```bash
npx skills add broomva/harness-engineering
```

The skill content remains under skills/harness-engineering-playbook/ in the monorepo.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| harness-engineering-playbook | 389 | Implement deterministic smoke/test/lint/typecheck harness commands, strict architecture boundaries and data-shape contracts, observability, and entropy-control checks for reliable autonomous agent runs. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Autonomous agents drift when nothing enforces what "done" and "still correct" mean on a given run. This playbook turns that into tooling: deterministic harness commands that pass or fail identically, boundaries that stop an agent from reaching across architecture seams, and entropy checks that flag when a run is sliding out of bounds.

For Hermes builders, the playbook is a ready-made reliability layer for agent-first repos. Instead of inventing smoke, lint and typecheck conventions per project, an agent can lay down the shipped templates, wire CI from day one, and get observability plus control-system docs for free.

## Usage

| You say | What happens |
|---|---|
| `Set up a deterministic smoke/test/lint/typecheck harness for this repo.` | Scaffolds the four harness scripts and the GitHub Actions workflow from the shipped templates. |
| `Write an AGENTS.md and PLANS.md for agent-first development.` | Generates the agent operating and planning documents using the playbook conventions. |
| `Add entropy-control checks so autonomous runs stay in bounds.` | Adds the entropy check script and CI automation to flag drift. |
| `Define strict architecture boundaries and data-shape contracts.` | Documents boundary and contract rules the harness will enforce. |
| `Wire observability from day one.` | Adds the observability and control-system docs and templates. |
| `Bootstrap a harness on an existing repo.` | Runs the bootstrap script to lay down the standard harness layout. |

## Verification

Probe the SKILL.md before installing. The entrypoint under .skills/harness-engineering-playbook/SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/broomva/harness-engineering/main/.skills/harness-engineering-playbook/SKILL.md | head -20
```

A root SKILL.md also exists; confirm which one your installer reads. The skill ships scripts (smoke, test, lint, typecheck, entropy_check, bootstrap, wizard) and asset templates for AGENTS.md, Makefile and GitHub Actions workflows.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| harness-engineering-playbook | Pass | Warn | Pass |

The sample covers 1 of 1 indexed listings. The harness-engineering-playbook skill carries Pass on the Gen Agent Trust Hub and Snyk, and Warn on Socket; there is no Fail cell.

## Limitations

- Snapshot data, verified 2026-12-16: 389 combined installs across 1 indexed listing; 26 GitHub stars; MIT; last pushed 2026-06-28. Counts drift over time.
- Deprecated: the skill migrated to the broomva/skills monorepo, and the six-month deprecation window ends 2026-12-27.
- The old `npx skills add broomva/harness-engineering` command only resolves during the deprecation window; after it closes, use the monorepo command.
- The repo ships a root SKILL.md in addition to the .skills/ entrypoint, so confirm which one your installer reads.
- Socket returns Warn on the skill; re-check the security page before production use.

## Related

- [Agents Best Practices - Harness Design Skill Setup](/hermes/skills/catalog/denissergeevitch-agents-best-practices-setup)
- [Codely Agent Harness - Spec and Commit Workflow Skills](/hermes/skills/catalog/codelytv-agent-harness-setup)
- [ECC - Agent Harness Performance Optimization](/hermes/skills/catalog/ecc-agent-harness-setup)
- [Vigiles - Agent Harness Quality Suite Setup](/hermes/skills/catalog/vigiles-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install from the broomva/skills monorepo to get the fixed layout; the old root-install command is on its way out.
- Use the bootstrap script or wizard (harness_wizard.py) to scaffold rather than hand-writing harness files.
- Pull the asset templates under .skills/harness-engineering-playbook/assets/templates/ for AGENTS.md, Makefile and GitHub Actions.
- Treat the Socket Warn as a review item before adopting the playbook in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
