---
title: "Paperclip Skills - AI Agent Orchestration Setup"
description: "paperclipai/paperclip: 23.4K combined installs across 75 listings; skills to create, run and govern teams of AI agents from a Paperclip control plane."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/paperclipai-paperclip-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "agent orchestration", "agent governance", "paperclip"]
---

# Paperclip Skills - Setup Guide

**Source:** [paperclipai/paperclip](https://www.skills.sh/paperclipai/paperclip) via skills.sh - 23.4K combined installs across 75 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 125,069 stars, MIT license, `master` branch, last pushed 2026-12-29, skills under `.agents/skills/<name>/SKILL.md` (with several under `skills/` and one under `.claude/skills/`), 20,490 files.
**Category:** AI agent orchestration and governance (creating agents, plugins, adapters, releases, PR workflows and company packages)
**Quality Tier:** 🟠 Orange. 20 of 75 sampled skills, 3 scanners each: 42 Pass, 16 Warn, 2 Fail.

paperclipai/paperclip is the Paperclip control plane, an open-source orchestration platform for teams of AI agents published by Paperclip Labs. With 125,069 GitHub stars it is one of the largest agent-infrastructure repositories on skills.sh, and its 75 indexed listings span the full agent-operations lifecycle: creating agents, plugins, adapters and company packages, coordinating releases and PR workflows, maintaining docs, and running a company through chat.

The skills double as a working paper-trail of how the Paperclip team operates the product itself. Governance-aware hiring, security-advisory response, PR check loops and release coordination all ship as installable skills, which makes the suite a reference for builders wiring their own agents into a governed multi-agent environment.

## Installation

Install the skills with the skills CLI:

```bash
npx skills add paperclipai/paperclip
```

The GitHub README carries no `npx skills add` line of its own; its install commands target the Paperclip app (`npx paperclipai@latest onboard --yes`, or a manual `git clone` plus `pnpm install` and `pnpm dev`). The skills operate against that control plane.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| paperclip | 4,093 | Read task context, deliver files, update completion or blockers, delegate work and follow company governance. |
| paperclip-create-agent | 3,743 | Create new agents with governance-aware hiring and hire requests. |
| paperclip-create-plugin | 3,209 | Scaffold, develop and install external Paperclip plugins. |
| para-memory-files | 1,952 | Store and recall durable knowledge with a file-based PARA memory system. |
| design-guide | 512 | Build consistent frontend components with the Paperclip design system. |
| create-agent-adapter | 432 | Add or modify agent adapters across server, UI and CLI surfaces. |
| release-changelog | 405 | Generate the stable release changelog from commits and changesets. |
| company-creator | 389 | Scaffold agent company packages that conform to agentcompanies/v1. |
| pr-report | 374 | Produce a maintainer-grade PR or contribution report as HTML or Markdown. |
| doc-maintenance | 369 | Audit docs against git history and make minimal PR-ready edits. |
| paperclip-converting-plans-to-tasks | 368 | Turn an authorized plan into owned, dependency-linked tasks. |
| release | 365 | Coordinate a full release across verification, npm, GitHub and smoke testing. |
| diagnose-why-work-stopped | 309 | Diagnose why work stopped, stalled or looped, routing to the full fix workflow. |
| prcheckloop | 308 | Iterate on a PR until latest-head checks pass or a blocker is named. |
| deal-with-security-advisory | 308 | Triage and respond to confidential GitHub security advisories. |
| paperclip-board | 306 | Manage onboarding, agents, approvals, tasks and costs through chat. |

The remaining 59 indexed listings range from 1 to 282 installs.

## Why This Matters for Hermes Agents

Most agent skills teach a single task; this suite teaches the surrounding machinery that makes autonomous work trustworthy. Governance-aware agent creation, adapter configuration and approval flows are the parts builders tend to reinvent badly, and Paperclip ships them as reviewed, versioned skills instead of folklore.

The cheap-before-expensive discipline also appears throughout: skills that hire agents or create plugins compare existing configs first, and PR check loops iterate against real check results rather than guessing. For a Hermes agent that already runs multi-step work, these skills add the governance layer that turns execution into something auditable and reversible.

Because the suite is one of the most-installed on skills.sh, its conventions are a de facto reference for how agent-orchestration skills should be structured, which is worth studying even for builders who do not run Paperclip itself.

## Usage

| You say | What happens |
|---|---|
| "Create a new agent for my team" | Loads paperclip-create-agent, compares existing configs and submits a governance-aware hire request. |
| "Coordinate this release" | Loads release and walks verification, npm, GitHub, smoke testing and the announcement. |
| "Generate the changelog for this stable release" | Loads release-changelog and builds the release note from commits and changesets. |
| "Review this PR before merge" | Loads pr-report and writes a maintainer-grade review with a merge recommendation. |
| "Keep the docs current" | Loads doc-maintenance, diffs docs against git history and makes minimal PR-ready edits. |
| "Turn this plan into work" | Loads paperclip-converting-plans-to-tasks and links tasks to owners and dependencies. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/paperclipai/paperclip/master/skills/paperclip/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/paperclipai/paperclip/master/skills/para-memory-files/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| paperclip | Pass | Pass | Fail |
| paperclip-create-agent | Pass | Pass | Warn |
| paperclip-create-plugin | Pass | Pass | Warn |
| para-memory-files | Pass | Pass | Pass |
| design-guide | Pass | Pass | Pass |
| create-agent-adapter | Pass | Pass | Warn |
| release-changelog | Pass | Pass | Warn |
| company-creator | Pass | Pass | Warn |
| pr-report | Pass | Pass | Warn |
| doc-maintenance | Pass | Pass | Warn |
| paperclip-converting-plans-to-tasks | Pass | Pass | Pass |
| release | Pass | Pass | Warn |
| diagnose-why-work-stopped | Pass | Pass | Warn |
| prcheckloop | Pass | Pass | Warn |
| deal-with-security-advisory | Pass | Warn | Warn |
| paperclip-board | Pass | Pass | Fail |
| terminal-bench-loop | Pass | Pass | Warn |
| release-changelog-discord-message | Pass | Pass | Warn |
| paperclip-dev-workspace-run-verify-fix | Pass | Pass | Warn |
| create-issue-interaction-ui | Pass | Pass | Warn |

The sample covers 20 of 75 indexed listings, with 42 Pass, 16 Warn and 2 Fail across the three scanners. The two Fail cells (Snyk) land in paperclip and paperclip-board, and deal-with-security-advisory carries a Warn on Gen Agent Trust Hub. The other 55 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 23,401 combined installs across 75 indexed listings; 125,069 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- Only 20 of the 75 indexed listings carry a sampled security verdict above; the other 55 are unreviewed here.
- The skills are distributed across several in-repo locations (`.agents/skills/`, `skills/`, `.claude/skills/`), so a single install path does not cover every listing.
- Most skills operate against a running Paperclip control plane, so they need a Paperclip instance to be useful.
- The `master` branch is the default; future editors should not assume `main`.

## Related

- [Agentix CEO Skill - AI Worker Team Orchestration Setup](/hermes/skills/catalog/agentix-ceo-skill-setup)
- [Agent Workbench Skills - Multi-Agent Orchestration Setup](/hermes/skills/catalog/onsager-ai-agent-workbench-setup)
- [C-Suite Skills - Executive Agent Team Setup](/hermes/skills/catalog/pollow-c-suite-skills-setup)
- [Headcount - Agent Company Skills Suite Setup](/hermes/skills/catalog/cbrock84-headcount-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the skills a job needs rather than all 75; a shorter list loads faster and routes more reliably.
- Pair paperclip with paperclip-create-agent and paperclip-converting-plans-to-tasks to run the full plan-to-work loop.
- Read the SKILL.md frontmatter before first use; the trigger wording is what the agent matches on.
- Keep the Paperclip control plane reachable, since most skills delegate work through it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
