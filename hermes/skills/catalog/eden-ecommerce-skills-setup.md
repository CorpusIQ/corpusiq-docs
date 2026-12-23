---
title: "Eden E-Commerce Skills - Cursor Orchestration Setup"
description: "eden-ecommerce/skills: 0.7K combined installs across 33 listings; plan, build and deploy orchestration skills for Cursor."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/eden-ecommerce-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "planning", "cursor", "orchestration"]
---

# Eden E-Commerce Skills - Setup Guide

**Source:** [eden-ecommerce/skills](https://www.skills.sh/eden-ecommerce/skills) via skills.sh - 0.7K combined installs across 33 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 1 star, no LICENSE file, `main` branch, last pushed 2026-11-30, `skills/<category>/<skill-name>/SKILL.md` layout (blueprints/, orchestration/, documentation/, optimisations/ and more) with 188 files.
**Category:** Plan, build and deploy orchestration skills for Cursor
**Quality Tier:** 🟠 Orange. 20 of 33 sampled skills, 3 scanners each: 54 Pass, 3 Warn, 3 Fail.

Eden E-Commerce Skills is a Cursor-focused orchestration suite built around one principle: one master plan is the only build input. The README walks a strict daily loop of Plan, Build and Deploy, where `/construct-master-plan` writes a single `{feature}-master-plan.md`, `/implement-plan` builds each sub in order, and `/merge-plan` records what shipped. The skills are organized by category under blueprints/, orchestration/, documentation/, optimisations/, design/ and database/.

The suite layers blueprint playbooks (add-publisher-panel, generate-sanity-panels), planning and review skills, documentation skills (changelog, flow, database, handoff) and optimization skills (bundles, Core Web Vitals). The top listings are generate-changelog (38 installs), document-flow (36) and document-database (36). Two indexed listings, sync-plan and code-review, carry install counts but have no counterpart in the current tree or README.

## Installation

Install with the skills CLI for Cursor:

```bash
npx skills@latest add eden-ecommerce/skills -a cursor --global --skill '*' -y
```

The README also installs three companion repos alongside (mattpocock/skills, JuliusBrussee/caveman and DietrichGebert/ponytail) and then instructs you to choose Global when prompted and reload Cursor.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| generate-changelog | 38 | Generate a deploy note from the git diff, with semver from the changes and a release doc plus package.json. |
| document-flow | 36 | Document control flow as a sequence or activity mermaid diagram from code and user flow. |
| document-database | 36 | Trace code to tables and joins and output an ER mermaid, using only user-approved commands. |
| document-current-state | 36 | Write a business-facing constraints page for PM or sales, with optional vault MCP. |
| construct-test-plan | 36 | Design tests for one sub-plan before build: edge cases, security cases, automated specs and a manual checklist. |
| refine-rules | 32 | Critically review and refine PROJECT_RULES.md into clear, code-led hidden knowledge gaps. |
| generate-handoff-doc | 29 | Explore a file or process and write a handoff a developer can trust, with credentials, routes, data flow and external IDs. |
| review-implementation | 28 | Post-build review of one sub-plan diff covering scope, repo rules, gates, secrets and a ponytail review. |
| merge-plan | 28 | Write what shipped back into the master plan and a merge request body per sub. |
| handoff-plan | 28 | Produce a copy-paste handoff when a thread switches: master, active sub, ready gate and next command. |
| construct-sub-plan | 28 | Write a build-ready plan for one master-plan sub row, no code. |
| construct-master-plan | 28 | Research, explain the current state with a flow and matrix, settle open choices and write one master plan. |
| construct-query | 25 | Build or speed up MySQL SELECTs with frozen semantics, using Percona PMM and EXPLAIN before and after. |
| clarity-with-stakeholder | 25 | Turn a technical update into a plain-English PM or stakeholder summary with Q&A, steps and open questions. |
| sync-plan | 22 | Indexed listing with no counterpart in the current tree or README; no description shipped in the repository. |
| optimise-bundles | 22 | Debug and cut route JavaScript via measure, chunk diff, grep, import-graph surgery and a regression class. |
| code-review | 22 | Indexed listing with no counterpart in the current tree or README; no description shipped in the repository. |
| add-publisher-panel | 22 | End-to-end publisher panel across API registry, hub form, packages/ui, Storybook and the storefront renderer. |

The remaining 15 indexed listings range from 4 to 19 installs.

## Why This Matters for Hermes Agents

The master-plan loop is a disciplined answer to agent scope creep: one plan file is the build and deploy record, and the agent does not open a second plan or add scope during build. That single-source-of-truth discipline transfers directly to a Hermes agent that must carry a feature across sessions without drifting.

The suite also encodes hard human gates. The agent fetches the latest base before editing a plan, never works on `main` or `master`, pushes only its feature branch, opens the merge request but does not merge it. That split, agent proposes and human lands, is exactly the safety boundary an autonomous workflow needs.

The documentation tier is the quiet strength: changelog, flow, database and handoff skills turn a finished change into artifacts the next session can trust, closing the loop on continuity.

## Usage

| You say | What happens |
|---|---|
| "Plan this feature from the brief" | construct-master-plan writes one master plan with a briefing, flow diagram and a matrix of choices. |
| "Build the master plan" | implement-plan builds each sub in order on a feature branch and opens the merge request. |
| "Deploy giftnotes" | merge-plan writes an As built section and a merge request body per sub into the master plan. |
| "Document how this flow works" | document-flow renders a sequence or activity mermaid from the code and user flow. |
| "Write a handoff for the next dev" | generate-handoff-doc produces a handoff with routes, data flow and external IDs. |
| "Why is our route JS over budget?" | optimise-bundles measures, diffs chunks and proposes import-graph surgery. |
| "Switch this to a new thread" | handoff-plan emits a copy-paste handoff with the active sub and the next command. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/eden-ecommerce/skills/main/documentation/generate-changelog/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/eden-ecommerce/skills/main/orchestration/construct-master-plan/SKILL.md | head -12
```

After installing, confirm the chosen skill directory exists under its category folder and read its `SKILL.md` frontmatter to check the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| generate-changelog | Pass | Pass | Pass |
| document-flow | Pass | Pass | Pass |
| document-database | Pass | Pass | Pass |
| document-current-state | Pass | Pass | Pass |
| construct-test-plan | Pass | Pass | Pass |
| refine-rules | Pass | Pass | Fail |
| generate-handoff-doc | Pass | Pass | Pass |
| review-implementation | Pass | Pass | Fail |
| merge-plan | Pass | Pass | Pass |
| handoff-plan | Pass | Pass | Pass |
| construct-sub-plan | Pass | Pass | Pass |
| construct-master-plan | Pass | Pass | Warn |
| construct-query | Pass | Pass | Pass |
| clarity-with-stakeholder | Pass | Pass | Pass |
| sync-plan | Pass | Pass | Pass |
| optimise-bundles | Pass | Pass | Pass |
| code-review | Pass | Warn | Pass |
| add-publisher-panel | Pass | Pass | Pass |
| optimise-core-web-vitals | Pass | Pass | Warn |
| generate-sanity-panels | Pass | Fail | Pass |

The sample covers 20 of 33 indexed listings. Three listings carry a Fail (refine-rules and review-implementation on Snyk, generate-sanity-panels on Socket), and three Warn verdicts sit across three listings; everything else passes. The orchestration skills drive branch creation and merge requests, so review them before granting repository write access.

## Limitations

- Snapshot data, verified 2026-12-22: 682 combined installs across 33 indexed listings; 1 GitHub star; no LICENSE file; last pushed 2026-11-30. Counts drift over time.
- Two indexed listings (sync-plan and code-review) carry install counts but have no counterpart in the current tree or README; treat them as unverified.
- The repository carries no LICENSE file and GitHub reports no license, so the terms are unclear.
- The workflow is Cursor-centric (the install targets `-a cursor` and reads `.cursor/rules/`), so a Hermes agent on another harness should treat the setup steps as guidance.
- The publisher installs three companion repos (caveman, ponytail, mattpocock/skills) for the full daily loop; those are not part of this catalog listing.

## Related

- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [PMA Skills - Project Lifecycle and Code Review Setup](/hermes/skills/catalog/zzci-skills-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [WordPress Performance Skill - Core Web Vitals Setup](/hermes/skills/catalog/bartekmis-wordpress-performance-best-practices-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let construct-master-plan own the plan; do not hand-edit it unless you then run refine-plan.
- Keep one master plan per feature and treat it as the build and deploy record, not a draft.
- Run vertically-slice-changes only when merge-plan flags a sub over roughly 300 changed lines.
- Add the docs/AGENTS.md to the target repo root so subagents read the same rules across repos.
- Use handoff-plan on context loss so a new session resumes from the master plan rather than re-planning.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
