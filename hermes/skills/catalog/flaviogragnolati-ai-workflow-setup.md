---
title: "Quasar AI Workflow Skills - Delivery Suite Setup"
description: "flaviogragnolati/ai-workflow: 2.0K combined installs across 71 listings; Quasar delivery skills for planning, coding, review, and reporting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/flaviogragnolati-ai-workflow-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "software delivery", "workflow orchestration", "code review", "planning"]
---

# Quasar AI Workflow Skills - Setup Guide

**Source:** [flaviogragnolati/ai-workflow](https://www.skills.sh/flaviogragnolati/ai-workflow) via skills.sh - 2.0K combined installs across 71 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 0 stars, NOASSERTION license (custom LICENSE file at repo root), `main` branch, last pushed 2026-11-26, skills under `skills/<group>/<skill>/SKILL.md` across 13 groups (700 files).
**Category:** Software delivery workflow / project orchestration
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 53 Pass, 7 Warn, 0 Fail.

Quasar AI delivery skills is a coordinated catalog of agent skills for starting and delivering software products and consulting engagements. Thirteen groups organize the catalog, six workflows (discovery-proposal, consulting-execution, ai-coding, research, reporting, maintenance) each have one root orchestrator, and a shared governance companion (q-core-contract) keeps every skill narrow, auditable, and honest about what it did.

`skill-manifest.yaml` is the canonical registry for skill IDs, routing, side effects, approval policies, and compatibility; the README is a derived view. The package remains prerelease: CHANGELOG.md records work under Unreleased and no stable release tag is set. The repo ships a custom LICENSE file at the root that GitHub reports as NOASSERTION.

## Installation

Install into any Agent Skills client with the skills.sh CLI:

```bash
npx skills add flaviogragnolati/ai-workflow
npx skills add flaviogragnolati/ai-workflow --list
npx skills add flaviogragnolati/ai-workflow --skill q-code-debug --skill q-review-code
```

The installer copies one skill folder at a time into your project's agent directory. Each skill is self-contained or declares the companion it depends on; install the dependencies listed under the README's Skill dependencies section alongside any skill that requires them. A skill whose companion is missing stops and prints the exact install command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| q-core-contract | 35 | Shared governance companion: routing, single-writer rules, artifact authority, and approval cadence; read before any skill that declares it. |
| q-delivery-workflow | 33 | Root orchestrator for the AI coding workflow: plan, implement, review, release, and deliver software. |
| q-code-tickets | 33 | Convert settled work into durable, traceable tickets for multi-executor or multi-session coordination. |
| q-code-merge-conflicts | 33 | Resolve an in-progress git merge or rebase conflict while preserving intent and stopping before unauthorized staging. |
| q-report-deck | 32 | Plan and produce branded Quasar presentations (Marp, HTML, PDF, PowerPoint) with traceability and render QA. |
| q-proposal-workflow | 32 | Root orchestrator for discovery and commercial proposals from client evidence to close and handoff. |
| q-proposal-web | 32 | Build a professional interactive web proposal from the canonical proposal source, preserving scope and terms. |
| q-proposal-document | 32 | Generate and validate branded Quasar proposal DOCX and PDF files from the canonical proposal source. |
| q-proposal-discovery | 32 | Transform client notes and transcripts into a traceable Discovery Brief with scope, risks, and questions. |
| q-proposal-design | 32 | Create the canonical, versioned, traceable commercial proposal source from a mature Discovery Brief. |
| q-plan-tech-foundation | 32 | Define or reconcile the project stack, versioned tech guidance, NFRs, security, and deployment. |
| q-plan-product-core | 32 | Define the canonical product core (actors, journeys, requirements, scope) from an idea or accepted proposal. |
| q-plan-features | 32 | Decompose architecture into modules, features, vertical slices, and an implementation sequence. |
| q-plan-domain-model | 32 | Create the canonical domain narrative and data dictionary plus ERD sources from product and tech inputs. |
| q-plan-backlog | 32 | Create and maintain the rolling-wave delivery backlog from product, technical, and feature inputs. |
| q-plan-architecture | 32 | Define canonical architecture, ADRs, and application standards plus diagrams from validated inputs. |
| q-code-tdd | 32 | Test-driven development through a red-green loop that produces tests worth keeping. |
| q-code-research | 32 | Investigate a bounded technical question against primary evidence and produce a cited Findings Register. |
| q-code-prototype | 32 | Build an isolated throwaway prototype in a separate worktree to answer one design question. |
| q-code-implementation-plan | 32 | Produce a repository-grounded, file-level execution plan for settled work without writing code. |
| q-code-implement | 32 | Execute settled work from a backlog item, writing production code, tests, and migrations with a mini review. |
| q-code-handoff | 32 | Create a structured, redacted workspace handoff so a fresh agent can continue without history. |
| q-code-grill-simple | 32 | Short alignment for a small, well-contained change, ending in a reduced durable implementation plan. |
| q-code-grill-feature | 32 | Dialogue-based alignment for a bounded feature, ending in an execution-ready implementation plan. |
| q-code-grill-design | 32 | Deep architectural alignment for a large or cross-cutting change, producing a feature architecture document. |
| q-code-fix | 32 | Apply a guarded minimal fix when the cause is confirmed; escalate to q-code-debug if investigation is needed. |
| q-code-explore | 32 | Explore a codebase or module and return a transient, evidence-grounded high-level summary for orientation. |
| q-code-debug | 32 | Diagnose and fix reproducible or hard failures with evidence, ranked hypotheses, and focused tests. |

The remaining 43 indexed listings range from 6 to 31 installs.

## Why This Matters for Hermes Agents

The catalog's core idea is that one workflow has exactly one writer. Root orchestrators route and write global state; stages own their artifact and return a delta the orchestrator validates. That single-writer rule is the antidote to the failure mode Hermes builders see most in multi-agent setups: two agents writing the same state file and corrupting it.

The approval-gate model is also worth studying. Every workflow stops at named human decisions (scope, price, irreversible actions), and generation or release approval never authorizes publication. That separation, between what an agent may generate and what it may send, maps directly onto Hermes guardrail design.

Finally, the artifact-lifecycle table is a ready-made reference for anyone building a durable-record system: canonical versus supporting versus derived, and Working versus Baselined versus Released, with a rule that a derived render never silently becomes semantic truth.

## Usage

| You say | What happens |
|---|---|
| "Plan a new product from this idea" | q-tool-init or q-delivery-workflow starts the ai-coding workflow from the product idea. |
| "Review this TypeScript diff against its ticket" | q-review-code checks the change against its ticket and reports findings. |
| "Prepare a commercial proposal from these meeting notes" | q-proposal-workflow runs discovery into a proposal and its web or document channels. |
| "Set up the project's technical stack" | q-plan-tech-foundation defines stack, NFRs, and security guidance. |
| "Debug this flaky failing test" | q-code-debug ranks hypotheses and validates the fix with focused tests. |
| "Hand this work off to another session" | q-code-handoff writes a redacted handoff with state, risks, and next steps. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/flaviogragnolati/ai-workflow/main/skills/code/q-code-debug/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/flaviogragnolati/ai-workflow/main/skills/core/q-core-contract/SKILL.md | head -12
```

After installing, run `python3 skills/scripts/validate-skills-package.py` from a clone to confirm the package is structurally valid, and check `skill-manifest.yaml` for the routing and approval policy of any skill you plan to invoke.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| q-core-contract | Pass | Pass | Warn |
| q-delivery-workflow | Pass | Pass | Pass |
| q-code-tickets | Pass | Pass | Pass |
| q-code-merge-conflicts | Pass | Warn | Pass |
| q-report-deck | Pass | Pass | Pass |
| q-proposal-workflow | Pass | Pass | Pass |
| q-proposal-web | Pass | Pass | Pass |
| q-proposal-document | Pass | Pass | Pass |
| q-proposal-discovery | Pass | Pass | Warn |
| q-proposal-design | Pass | Warn | Pass |
| q-plan-tech-foundation | Pass | Pass | Warn |
| q-plan-product-core | Pass | Pass | Pass |
| q-plan-features | Pass | Pass | Pass |
| q-plan-domain-model | Pass | Pass | Pass |
| q-plan-backlog | Pass | Pass | Pass |
| q-plan-architecture | Pass | Pass | Pass |
| q-code-tdd | Pass | Pass | Pass |
| q-code-research | Pass | Warn | Warn |
| q-code-prototype | Pass | Pass | Pass |
| q-code-implementation-plan | Pass | Pass | Pass |

The sample covers 20 of 71 indexed listings, with 53 Pass, 7 Warn, and 0 Fail across 60 verdict cells. Every sampled skill Passes the Gen Agent Trust Hub; the Warns sit on Snyk and Socket. The package is procedural and approval-gated by design, so review the specific skills you install before running them against real repositories.

## Limitations

- Snapshot data, verified 2026-12-22: 1,955 combined installs across 71 indexed listings; 0 GitHub stars; NOASSERTION license; last pushed 2026-11-26. Counts drift over time.
- The package is prerelease: no stable version or release tag exists, and CHANGELOG.md tracks work under Unreleased.
- Three skills (q-maint-ai-workflow, q-maint-writing-for-agents, q-maint-skill-quality) are internal-only and not distributed to consumers.
- GitHub reports the license as NOASSERTION; the custom LICENSE file at the repo root is the sole package license and third-party attribution catalog.
- Several skills require the q-core-contract, q-core-identity, or q-tool-mermaid companions; a missing companion stops the skill with an install command rather than proceeding.

## Related

- [PMA Skills - Project Lifecycle and Code Review Setup](/hermes/skills/catalog/zzci-skills-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read skill-manifest.yaml first; it is the canonical registry for routing, side effects, and approvals.
- Install q-core-contract alongside any skill that declares it in requires; the skill will not run without it.
- Use q-tool-init to agree the starting point before invoking a root orchestrator.
- Invoke a stage directly only when standalone output is intentional; it returns reconciliation_required true.
- Check CHANGELOG.md under Unreleased for the current state of this prerelease package.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
