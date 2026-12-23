---
title: "Unlearn Skills - Product Development Workflow Setup"
description: "unlearndev/skills: 2.5K combined installs across 17 listings; product development workflow skills from spec to ship."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/unlearndev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "spec", "code review", "ship gate"]
---

# Unlearn Skills - Setup Guide

**Source:** [unlearndev/skills](https://www.skills.sh/unlearndev/skills) via skills.sh - 2.5K combined installs across 17 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 123 stars, no LICENSE file, `main` branch, last pushed 2026-11-09, `skills/<skill-name>/SKILL.md` layout with 19 files.
**Category:** Product development workflow skills for coding agents
**Quality Tier:** 🟠 Orange. 17 of 17 sampled skills, 3 scanners each: 47 Pass, 3 Warn, 1 Fail.

Unlearn Skills is a collection of Claude Code skills for product development workflows, published by unlearn.dev. The 17 skills walk a change through the full lifecycle: turning a vague idea into a spec, expanding it into features, building, reviewing, testing, and gating a merge. Each skill is a standalone directory under `skills/` that the agent picks up automatically from its prompts.

The suite clusters into a planning tier (spec-generator, feature-generator), a review tier (code-review, review-order, first-five, triage, judge-arch), a safety tier (ship-gate, preflight, warm, is-it-dead, cruft-hunt, leftovers) and a QA tier (qa-checklist, zombies). The top listings are spec-generator (235 installs), checklist (225) and code-review (215).

## Installation

Install all skills:

```bash
npx skills add unlearndev/skills
```

Install a single skill:

```bash
npx skills add unlearndev/skills --skill spec-generator
```

Skills install into `.claude/skills/`; the agent detects and uses them from your prompts.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| spec-generator | 235 | Generate a detailed product specification document from a vague idea, rough description or supporting materials. |
| checklist | 225 | Convert a plan, review or structured context into a persistent markdown checklist under `.claude/plans/`. |
| code-review | 215 | Review staged changes or a specific area, optionally delegating to a chosen agent, with severity-classified findings. |
| feature-generator | 206 | Generate a `features.md` from a `spec.md`, or sync the two files when either changes. |
| zombies | 193 | Suggest tests worth writing using the ZOMBIES heuristic (Zero, One, Many, Boundaries, Interface, Exceptions, Simple). |
| preflight | 192 | Read the diff against main and produce a production pre-flight checklist of everything to do once the change merges. |
| first-five | 187 | Scan a branch against the First Five checklist (Error Handling, Input Boundaries, External Calls, State Mutations, Assumed Dependencies). |
| triage | 182 | Group a branch's changed files into feature areas with High, Medium and Low risk tiers. |
| review-order | 172 | Prepare a scannable review checklist grouped by feature, applying the four-pass order (Types, Data Flow, Business Logic, Edge Cases). |
| warm | 156 | Evaluate newly added or upgraded dependencies against the WARM check (Worth it, Alive, Right-sized, Maintained securely). |
| qa-checklist | 108 | Read a change's diff and produce a short manual QA checklist of plain-English click-through steps. |
| ship-gate | 102 | Scan the staged diff for secrets, debug code, large commented-out blocks and stray files, ending in a PASS or BLOCK verdict. |
| judge-arch | 90 | Judge the current branch's changes against the design decisions in the repo's `DECISIONS.md`. |
| cruft-hunt | 75 | Hunt the codebase for what coding agents leave behind and return a ranked, evidence-backed deletion list. |
| is-it-dead | 68 | Prove whether one file, function, endpoint or package is really dead before deleting it, using the DEAD checks. |
| trace | 67 | Trace one journey through an unfamiliar codebase end to end and draw it as a cited flow diagram. |

The remaining 1 indexed listing is leftovers (62 installs), end-of-branch cleanup for finished work.

## Why This Matters for Hermes Agents

This suite is a complete change pipeline in skill form, so a Hermes agent can carry a feature from a one-line idea to a reviewed, gated merge without inventing process at each step. spec-generator and feature-generator turn ambiguity into structured artifacts, and the review tier then checks the implementation against those artifacts.

The safety tier is what separates this from generic code review. ship-gate blocks commits that should never land, preflight lists production work before it bites, and is-it-dead plus cruft-hunt clean up the residue agents themselves leave behind. These are read-only or gate-oriented skills that report first and act only on confirmation, which suits agent workflows that must not surprise a human.

## Usage

| You say | What happens |
|---|---|
| "Turn this idea into a spec" | spec-generator writes a structured markdown spec covering overview, stories, data model, API, UI and edge cases. |
| "Generate features from the spec" | feature-generator expands `spec.md` into `features.md` ordered by implementation dependency. |
| "Review my staged changes" | code-review returns severity-ranked findings (Critical, Error, Warning, Suggestion, Nitpick). |
| "Anything I shouldn't commit?" | ship-gate scans the staged diff and returns a PASS or BLOCK with file and line for each problem. |
| "What needs doing in production before this merges?" | preflight emits a checklist grouped by Database, Infrastructure, Configuration and Operational. |
| "Is the old CSV exporter dead?" | is-it-dead runs the DEAD checks and returns DEAD, ALIVE or NOT PROVEN before touching anything. |
| "Hunt for cruft" | cruft-hunt ranks deletion candidates by evidence and payoff, read-only. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/unlearndev/skills/main/skills/spec-generator/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/unlearndev/skills/main/skills/code-review/SKILL.md | head -12
```

After installing, confirm the chosen skill directory exists under `skills/` and read its `SKILL.md` frontmatter to check the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| spec-generator | Pass | Pass | Pass |
| checklist | Pass | Pass | Pass |
| code-review | Fail | Pass | Pass |
| feature-generator | Pass | Pass | Pass |
| zombies | Pass | Pass | Pass |
| preflight | Pass | Pass | Pass |
| first-five | Warn | Pass | Pass |
| triage | Pass | Pass | Pass |
| review-order | Pass | Pass | Pass |
| warm | Pass | Pass | Pass |
| qa-checklist | Pass | Pass | Pass |
| ship-gate | Pass | Pass | Pass |
| judge-arch | Pass | Pass | Pass |
| cruft-hunt | Pass | Pass | Warn |
| is-it-dead | Pass | Pass | Warn |
| trace | Pass | Pass | Pass |
| leftovers | Pass | Pass | Pass |

The sample covers all 17 indexed listings. One listing carries a Gen Agent Trust Hub Fail (code-review), and three Warn verdicts sit across three listings; everything else passes. The delete-oriented skills (is-it-dead, cruft-hunt) act only after confirmation, but review them before trusting automated deletion.

## Limitations

- Snapshot data, verified 2026-12-22: 2,535 combined installs across 17 indexed listings; 123 GitHub stars; no LICENSE file; last pushed 2026-11-09. Counts drift over time.
- The repository carries no LICENSE file and GitHub reports no license, so treat the skills as source-available until the author clarifies terms.
- code-review carries a Gen Agent Trust Hub Fail; read its security page before relying on it.
- Several skills reference Claude Code conventions (sub-agents, `.claude/plans/`); a Hermes agent can read the instruction layer but should treat those paths as guidance.

## Related

- [Goal Workflow Skills - AI-Driven Dev Workflow Setup](/hermes/skills/catalog/smallnest-goal-workflow-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [DotClaude Skills - Claude Code Plugin Collection Setup](/hermes/skills/catalog/fradser-dotclaude-setup)
- [Jorge Rosal WordPress Skills - Review Suite Setup](/hermes/skills/catalog/jorgerosal-wordpress-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run spec-generator before feature-generator; features are ordered by implementation dependency for an agent to build in sequence.
- Drop ship-gate into a pre-commit or pre-push hook so a BLOCK stops the commit before it lands.
- Use is-it-dead before cruft-hunt; the former proves a single item, the latter ranks candidates across the codebase.
- Pass a free-text feature description to zombies, or omit arguments to use the current branch's diff.
- Trace draws a cited flow diagram for one journey, which is the fastest way to map an unfamiliar codebase.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
