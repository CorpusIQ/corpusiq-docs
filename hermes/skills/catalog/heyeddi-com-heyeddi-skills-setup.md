---
title: "HeyEddi Skills - Product to PR Agent Toolkit Setup"
description: "HeyEddi-com/heyeddi-skills: 2.8K combined installs across 56 listings; opinionated Cursor skills for product, design, engineering, QA, and PR."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/heyeddi-com-heyeddi-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "cursor", "design systems", "pr review"]
---

# HeyEddi Skills - Setup Guide

**Source:** [heyeddi-com/heyeddi-skills](https://www.skills.sh/heyeddi-com/heyeddi-skills) via skills.sh - 2.8K combined installs across 56 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, main branch, last pushed 2026-12-21, skills under skills/name/SKILL.md with per-skill context/, scripts/, and manifest.json, 1,911 files.
**Category:** Product and engineering workflow skills for Cursor (design, engineering, QA, PR)
**Quality Tier:** 🟠 Orange. 20 of 56 sampled skills, 3 scanners each: 47 Pass, 9 Warn, 4 Fail.

HeyEddi Skills is an open agent toolkit for Cursor, shipped as 50 skills in 11 packages (v3.25.0) that cover product intake, design, engineering, QA, and PR review in one coherent toolkit. A shared .heyeddi/ workspace keeps agents and humans aligned across product docs, design assets, and engineering decisions.

The suite is opinionated about stack: apps on Vue + FastAPI + Firebase and Flutter, with design work routed through the taste-penpot identity gate and heyeddi-design. A sibling CI suite, HeyEddi-com/heyeddi-ci-skills, covers HeyEddi Code Review workflows for config, respond, and failing-check diagnosis.

## Installation

The README documents npx skills add. Install all skills into your project (.agents/skills/):

```bash
npx skills add HeyEddi-com/heyeddi-skills -a cursor -y --skill '*'
```

Or into global Cursor skills (~/.cursor/skills/):

```bash
npx skills add HeyEddi-com/heyeddi-skills -a cursor -g -y --skill '*'
```

The README warns not to use --all with -a cursor, because --all means every skill and all 72 agents. Use --skill '*' to install every skill for Cursor only. Invoke skills in chat with @skill-name (for example @heyeddi-intake).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| primevue-openprops-architect | 110 | Compatibility name for Vue UI checks; follows vue-design-system (Quasar, PrimeVue Aura, spring motion, CSS tokens). |
| flutter-patterns | 110 | FastAPI Dio and Firebase client patterns for Flutter: repositories, Riverpod providers, auth. |
| engineering-excellence | 110 | Always-on audit for KISS, YAGNI, DRY, SOLID, testability, and run cost against a budget. |
| dart-type-bridger | 110 | Sync FastAPI OpenAPI to Dart model stubs and read Firestore schema hints for Flutter. |
| visual-auditor | 109 | Screenshot QA after design or implement: capture, contrast, fix, and document. |
| pre-merge-gate | 109 | Ship gate after review and respond: stack tests, engineering audit, optional CI checks. |
| heyeddi-design | 108 | Product design partner: briefs, wireframes, and craft after taste locks identity. |
| design-system-generalizer | 108 | Scan token and component patterns from a golden page and diff violations on other routes. |
| design-handoff-flutter | 108 | Implement Flutter screens from screenshots and handoff notes using Material 3. |
| heyeddi-product | 101 | Product leadership: user stories, acceptance criteria, backlog, end-to-end review. |
| heyeddi-orchestrator | 101 | Deprecated alias for heyeddi; routes design talk to taste-penpot then heyeddi-design. |
| heyeddi-handoff | 99 | Implement screens from briefs, wireframes, or screenshots; Vue 3 with Quasar and PrimeVue Aura. |
| heyeddi-pr-respond | 98 | Respond to all PR feedback: auto-fix, commit, push, and in-thread replies. |
| heyeddi-ci-config | 82 | Author or update eddi-ci.yaml for HeyEddi Code Review and Spot runners. |
| flutter-engineering | 77 | Ensure Flutter projects have the right stack; scaffold, test, and document dev servers. |
| ux-flow-auditor | 76 | Trace user task flows with Playwright: click depth, step success, and friction. |

The remaining 40 indexed listings range from 2 to 74 installs.

## Why This Matters for Hermes Agents

HeyEddi is a full product-to-PR pipeline expressed as skills, which makes it a reference architecture for builders wiring agents into their own delivery loop. The intake, design, handoff, QA, and review stages are discrete skills with explicit handoff contracts, so the workflow is easy to read and borrow piece by piece.

The .heyeddi/ workspace convention is the transferable idea: a single directory where product, design, and engineering context lives so humans and agents share one source of truth. Even without adopting the Cursor or Vue stack, that pattern transfers to any agent workspace.

The always-on engineering-excellence skill shows how to enforce quality (KISS, YAGNI, DRY, SOLID, cost budget) as a persistent audit rather than a one-off prompt, and the visual-auditor skill makes screenshot QA a mandatory step instead of an afterthought.

## Usage

| You say | What happens |
|---|---|
| "Set up HeyEddi in this project" | Loads heyeddi-setup and writes .heyeddi/stack.json with stack and preferences. |
| "Turn this idea into product docs" | Loads heyeddi-intake and writes product.md, mockups, and skill routing. |
| "Design this login screen" | Loads taste-penpot then heyeddi-design and produces briefs and wireframes. |
| "Implement this screenshot in Vue" | Loads heyeddi-handoff and builds the screen with Quasar and PrimeVue Aura. |
| "Review this PR like a human" | Loads heyeddi-pr-review and leaves inline findings on the committed diff. |
| "Reply to all the PR comments" | Loads heyeddi-pr-respond and auto-fixes, commits, pushes, and replies in-thread. |
| "Check my UI contrast before shipping" | Loads visual-auditor and captures, audits, and fixes at multiple widths. |

## Verification

Confirm the router skill exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/heyeddi-com/heyeddi-skills/main/skills/heyeddi/SKILL.md | head -12
```

After installing, list the skill registry to confirm what the catalog covers, then read the frontmatter of the skill you plan to invoke.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| primevue-openprops-architect | Pass | Pass | Pass |
| flutter-patterns | Pass | Pass | Pass |
| engineering-excellence | Pass | Pass | Pass |
| dart-type-bridger | Pass | Pass | Pass |
| visual-auditor | Pass | Pass | Warn |
| pre-merge-gate | Pass | Pass | Fail |
| heyeddi-design | Pass | Pass | Warn |
| design-system-generalizer | Pass | Pass | Pass |
| design-handoff-flutter | Pass | Pass | Pass |
| heyeddi-product | Pass | Pass | Warn |
| heyeddi-orchestrator | Pass | Pass | Pass |
| heyeddi-handoff | Pass | Pass | Fail |
| heyeddi-pr-respond | Pass | Warn | Warn |
| heyeddi-ci-config | Warn | Pass | Fail |
| flutter-engineering | Pass | Pass | Warn |
| ux-flow-auditor | Pass | Pass | Pass |
| heyeddi-pr-review | Pass | Pass | Warn |
| heyeddi-intake | Pass | Pass | Pass |
| verify-build | Pass | Pass | Warn |
| project-engineering | Pass | Pass | Fail |

The sample covers 20 of 56 indexed listings. 47 of 60 scanner cells pass, with 9 Warn and 4 Fail. The Fail flags sit on pre-merge-gate, heyeddi-handoff, heyeddi-ci-config, and project-engineering; heyeddi-ci-config also carries a Gen Agent Trust Hub Warn.

## Limitations

- Snapshot data, verified 2026-12-23: 2,835 combined installs across 56 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- The suite is opinionated about the Vue + FastAPI + Firebase and Flutter stack; it is not a stack-agnostic marketplace.
- The CI-specific skills ship in the sibling repo HeyEddi-com/heyeddi-ci-skills rather than this hub.
- Several skills are compatibility or alias names (heyeddi-orchestrator, primevue-openprops-architect) that redirect to newer skills.
- Most install counts sit under 30, with only the top sixteen listings clearing the 76-install table cutoff.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Frontend Design Skills - UI Composition and UX Review](/hermes/skills/catalog/hueyexe-frontend-agent-skills-setup)
- [Julianromli Skills - Frontend and Product Craft](/hermes/skills/catalog/julianromli-ai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install per package (core, product, design, vue-ui, review) instead of every skill.
- Run heyeddi-intake first on new projects so product docs and routing exist before design.
- Let taste-penpot lock the identity before heyeddi-design starts, as the skills require.
- Use --skill '*' rather than --all with the cursor agent to avoid installing all 72 agents.
- Keep the .heyeddi/ directory in version control so humans and agents share one workspace.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
