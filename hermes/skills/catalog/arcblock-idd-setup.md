---
title: "IDD Skills - Intent Driven Development Setup"
description: "arcblock/idd: 1.2K combined installs across 13 listings; Intent Driven Development skills for spec-to-code workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/arcblock-idd-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "sdd", "tdd", "spec-driven", "intent driven development"]
---

# IDD Skills - Setup Guide

**Source:** [arcblock/idd](https://www.skills.sh/arcblock/idd) via skills.sh - 1.2K combined installs across 13 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 17 stars, MIT license, `main` branch, last pushed 2026-02-07, one skill per folder under `skills/<name>/SKILL.md` plus `agents/` and `docs/`, 65 files.
**Category:** Spec-driven development methodology (Intent as source of truth, from interview through TDD build and sync)
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 38 Pass, 1 Warn, 0 Fail.

arcblock/idd is the IDD (Intent Driven Development) toolkit, a core practice of the AINE methodology. Its central claim is "Intent is the new source code": where SDD treats a spec as reference and TDD treats a test as contract, IDD treats Intent as the source of truth, reviewed by humans while code review is left to AI.

The 13 skills map onto one lifecycle: evaluate fit, initialize the project, interview ideas into an Intent, critique and review it, build under strict test-first discipline with an autonomous agent team, then sync the implementation back and generate reports. Chinese documentation ships alongside the English docs.

## Installation

Install every skill with the quick installer, or add the plugin marketplace by hand:

```bash
npx add-skill arcblock/idd
```

Manual install: run `/plugin marketplace add git@github.com:ArcBlock/idd.git` then `/plugin install idd` (or the `claude plugin marketplace add` and `claude plugin install idd` equivalents).

The README carries no `npx skills add` line; it uses `npx add-skill arcblock/idd`. The skills.sh listing command is `npx skills add arcblock/idd`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| intent-init | 105 | Initialize the IDD structure: check existing state, create the directory layout and generate templates. |
| intent-review | 102 | Interactively approve Intent sections, marking each locked, reviewed or draft. |
| intent-assess | 101 | Evaluate whether IDD fits your project, or learn the methodology. |
| intent-plan | 100 | Turn an approved Intent into an executable phased plan with strict test-first steps. |
| intent-story | 99 | Interview you into a blog post about your IDD adoption, in multiple languages. |
| intent-report | 99 | Generate a human-readable report from Intent files for stakeholders or documentation. |
| intent-check | 99 | Run Intent validation and sync checks by triggering the validate and sync agents. |
| intent-sync | 97 | Sync confirmed implementation details back to the Intent after tests pass. |
| intent-critique | 97 | Critically review Intent design quality for over-engineering, YAGNI violations and premature abstraction. |
| intent-changes | 88 | Manage structured change proposals for design documents with a PR-like review flow. |
| intent-build-now | 85 | Validate Intent completeness, then start building via TDD phases or TaskSwarm. |
| intent-interview | 59 | Turn vague ideas into an implementation-ready INTENT.md through structured interviewing. |
| intent-normalize | 47 | Scan and normalize existing intent and planning files to the IDD standard. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

The suite's value is that it replaces an ad-hoc "spec then code" instinct with a documented state machine. A Hermes agent gets a fixed artifact (INTENT.md) as the source of truth, a set of commands that each transform that artifact one step, and a team of agents that turn an approved Intent into a tested implementation.

The test-first constraint is structural, not advisory: every intent-plan step requires happy, bad, edge and security cases written before the implementation. That forces the agent to commit to behavior up front, which is where agentic builds usually drift.

The review split is the other notable idea: code review stays with AI, while humans approve Intent sections. For a builder wiring this into a Hermes workflow, that means the human approval gate sits at the design layer, not in the code.

## Usage

| You say | What happens |
|---|---|
| "Set up IDD in this project" | Loads intent-init and creates the directory structure and templates. |
| "Interview me about my feature idea" | Loads intent-interview and produces a decisions file, then composes INTENT.md under budget constraints. |
| "Review my Intent" | Loads intent-review and steps through sections for lock, review or draft status. |
| "Build this now" | Loads intent-build-now, validates completeness and launches the TDD agent team. |
| "Make a plan for this Intent" | Loads intent-plan and generates a phased test-first execution plan. |
| "Sync my changes back to the Intent" | Loads intent-sync and captures the finalized interfaces and decisions. |
| "Write a report from the Intent" | Loads intent-report and converts the specs into stakeholder-readable documents. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/arcblock/idd/main/skills/intent-init/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/arcblock/idd/main/skills/intent-review/SKILL.md | head -8
```

After installing, check the skill is present in your agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| intent-init | Pass | Pass | Pass |
| intent-review | Pass | Pass | Pass |
| intent-assess | Pass | Pass | Pass |
| intent-plan | Pass | Pass | Pass |
| intent-story | Pass | Warn | Pass |
| intent-report | Pass | Pass | Pass |
| intent-check | Pass | Pass | Pass |
| intent-sync | Pass | Pass | Pass |
| intent-critique | Pass | Pass | Pass |
| intent-changes | Pass | Pass | Pass |
| intent-build-now | Pass | Pass | Pass |
| intent-interview | Pass | Pass | Pass |
| intent-normalize | Pass | Pass | Pass |

The sample covers all 13 indexed listings, with 38 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell is the Socket scanner on intent-story; every other cell passes.

## Limitations

- Snapshot data, verified 2027-01-01: 1,178 combined installs across 13 indexed listings; 17 GitHub stars; MIT; last pushed 2026-02-07. Counts drift over time.
- The repository has not been pushed since February 2026, so the skills reflect that point in the IDD methodology.
- IDD is one practice inside the larger AINE methodology; the toolkit assumes that context rather than teaching it.
- The autonomous TDD agent team (idd-task-execution-master, idd-test-master, idd-code-guru, idd-e2e-test-queen) is described in the README but shipped as agents, not as skills.sh listings.
- The skills.sh source uses lowercase arcblock while the README uses ArcBlock casing in the marketplace URL.

## Related

- [Atelier - Spec-Driven Agent Skills Setup](/hermes/skills/catalog/martinffx-atelier-setup)
- [Agent Teams Lite - Spec-Driven Development Skills Setup](/hermes/skills/catalog/gentleman-programming-agent-teams-lite-setup)
- [Swain Skills - Spec-Driven AI Project Governance Setup](/hermes/skills/catalog/cristoslc-swain-setup)
- [Trellis - Agent Harness and Spec-Driven Dev Setup](/hermes/skills/catalog/mindfold-ai-trellis-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run intent-assess first when you are unsure whether IDD fits the project.
- Keep the human approval at intent-review, not in the code, to match the methodology's split of labor.
- Use intent-normalize to bring an existing project's planning files up to standard before starting the workflow.
- Let intent-build-now report gaps instead of pre-validating by hand; it lists what is missing before launching the build.
- Load one skill per lifecycle stage rather than installing the whole suite blindly.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
