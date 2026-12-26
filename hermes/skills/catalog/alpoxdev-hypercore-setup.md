---
title: "Hypercore Skills - Korean Agent Skills Suite Setup"
description: "alpoxdev/hypercore: 4.4K combined installs across 92 listings; Korean-first agent skills for architecture, research, docs, git and deployment."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alpoxdev-hypercore-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "korean", "architecture", "codebase workflows", "document generation"]
---

# Hypercore Skills - Setup Guide

**Source:** [alpoxdev/hypercore](https://www.skills.sh/alpoxdev/hypercore) via skills.sh - 4.4K combined installs across 92 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-12-22, skills in `skills/<name>/SKILL.md` (41 skill dirs in the current tree), 1,173 files.
**Category:** Korean-first agent skills for codebase-to-release workflows (architecture, research, docs, git, planning, deployment, document generation)
**Quality Tier:** 🟠 Orange. 20 of 92 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

alpoxdev/hypercore is a Korean-first suite of agent skills covering codebase analysis through release, built on the Vercel Skills structure. The README counts 41 skills in one package, each with an explicit trigger, workflow and verification gate, plus a master `hyper` router that chains the right skills for a stated task. Install commands and the catalog are documented in Korean; the skill files themselves stay in English.

skills.sh indexes 92 listings, but the current tree holds 41 skill directories under `skills/`. The older flat skill names were consolidated into the `hyper-*` suite in early November 2026: for example, `skill-maker` was renamed to `hyper-skill`, and the per-stack architecture skills (`nextjs-architecture`, `hono-architecture`, `vite-architecture`, `tanstack-start-architecture`) were folded into `hyper-architecture` with per-stack guides. The index still carries the legacy names with their install counts, so the table below lists indexed listings that no longer exist as standalone directories.

## Installation

Install every skill globally, or pick specific skills by name:

```bash
npx skills add alpoxdev/hypercore --skill '*' -g -y
npx skills add alpoxdev/hypercore --skill hyper-git hyper-documentation -g -y
npx skills add alpoxdev/hypercore --all -g
```

`--all` is shorthand for `--skill '*' --agent '*' -y` and targets every agent the CLI knows, so prefer `--skill '*'` for a full install. Drop `-g` to install into the current project only. Manage the lifecycle with the same CLI:

```bash
npx skills list -g
npx skills update -g
npx skills remove hyper-git -g
```

You can also clone and copy a skill directory directly (skills have no build step):

```bash
git clone https://github.com/alpoxdev/hypercore.git
cp -R hypercore/skills/hyper-git your-project/.claude/skills/
```

## What It Provides

The 16 highest-install listings (all legacy names now consolidated under the `hyper-*` suite):

| Skill | Installs | Use For |
|---|---|---|
| skill-maker | 86 | Create or refactor a reusable agent skill folder (SKILL.md trigger wording, rules, references, scripts, validation). |
| autoresearch-skill | 86 | Optimize an existing skill through baseline-first experiments, binary evals and one-mutation-at-a-time iteration. |
| tanstack-start-architecture | 84 | Review or change TanStack Start/Router architecture (routes, loaders, server functions, SSR and hydration). |
| hono-architecture | 84 | Build, audit or restructure a Hono app (composition, middleware, validation, Drizzle, OpenAPI, typed RPC). |
| bug-fix | 84 | Diagnose and fix a concrete bug with a symptom, error, failing test or reproducible wrong behavior. |
| pre-deploy | 83 | Run pre-deploy checks and prove a repository is deploy-ready by clearing lint, typecheck and build blockers. |
| version-update | 82 | Bump, set or synchronize a semantic version and commit and push exactly the files it touched. |
| docs-maker | 82 | Create or refactor an AI-readable document, runbook, spec, prompt artifact or rule set. |
| vite-architecture | 81 | Review or change a Vite + TanStack Router project architecture (routes, loaders, services, platform setup). |
| research | 81 | Produce a multi-source, source-backed markdown research report for fact-finding and comparisons. |
| prd-maker | 81 | Create or update a layered product planning package (PRD, feature spec, user flow, low-fidelity wireframe). |
| nextjs-architecture | 75 | Enforce Next.js App Router architecture rules (Server and Client boundaries, Server Actions, Drizzle). |
| git-maker | 75 | Commit and push together and propagate new commits to chained branches with linked worktrees. |
| tanstack-start-security | 74 | TanStack Start security review (auth, sessions, cookies, CSRF, secrets, server boundaries). |
| execute | 71 | Start a task immediately with adaptive thinking depth instead of diagnosis, planning or review. |
| deploy-fix | 71 | Diagnose and fix a failed build, CI job or deployment with a concrete error. |

The remaining 76 indexed listings range from 6 to 70 installs.

## Why This Matters for Hermes Agents

The suite packages codebase work as small, task-scoped skills with an explicit evidence and verification contract, so an agent can route one request to the right procedure instead of improvising. The `hyper` router chains skills for a stated task, which matters for Hermes agents that receive a goal rather than a named command.

The architecture skills encode per-stack rules (Next.js App Router boundaries, Hono composition, TanStack Start server functions) as measurable gates rather than prose, which helps an agent enforce conventions consistently across a codebase. Document and office-file skills (`hyper-docx`, `hyper-pdf`, `hyper-pptx`, `hyper-hwp`, `hyper-excel`) generate artifacts with a render-and-verify loop, useful when a workflow must produce a reviewable file rather than a plan.

The Korean-first posture is a real consideration: user-facing outputs default to Korean while the skill files stay in English, so builders localizing for a Korean audience or team get both. Deploy and git skills gate irreversible actions behind explicit approval, which fits the fail-closed operating style a Hermes agent should keep.

## Usage

| You say | What happens |
|---|---|
| "Refactor this repo into a clean architecture" | Loads hyper-architecture, detects the stack and applies per-stack rules with a verification pass. |
| "Write me a PRD for the new mobile app" | Loads prd-maker and produces a PRD, feature spec, user flow and low-fidelity wireframe package. |
| "Commit and push what I just changed" | Loads git-maker and commits, pushes and propagates the commit to chained branches. |
| "Fix the bug where the checkout crashes" | Loads bug-fix and isolates the smallest repro before applying a minimal fix. |
| "Generate the invoice as a PDF" | Loads hyper-pdf and renders a reviewable PDF, then checks layout before handoff. |
| "Research this market and cite sources" | Loads research and returns a multi-source, source-backed markdown report. |

## Verification

Confirm two current-tree skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/alpoxdev/hypercore/main/skills/hyper-skill/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/alpoxdev/hypercore/main/skills/hyper-git/SKILL.md | head -8
```

After installing, check the skills directory and read a SKILL.md frontmatter for the trigger wording. Legacy listing names resolve to the consolidated `hyper-*` skills, so verify against the current tree rather than the indexed name.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| skill-maker | Pass | Pass | Pass |
| autoresearch-skill | Pass | Warn | Pass |
| tanstack-start-architecture | Pass | Pass | Pass |
| hono-architecture | Pass | Pass | Pass |
| bug-fix | Pass | Pass | Pass |
| pre-deploy | Pass | Pass | Pass |
| version-update | Pass | Pass | Pass |
| docs-maker | Pass | Pass | Warn |
| vite-architecture | Pass | Pass | Pass |
| research | Pass | Pass | Warn |
| prd-maker | Pass | Pass | Pass |
| nextjs-architecture | Pass | Pass | Pass |
| git-maker | Pass | Pass | Pass |
| tanstack-start-security | Pass | Pass | Pass |
| execute | Pass | Pass | Pass |
| deploy-fix | Pass | Pass | Pass |
| seo-maker | Pass | Pass | Warn |
| git-worktree | Pass | Pass | Pass |
| crawler | Pass | Warn | Fail |
| color-cli | Pass | Pass | Pass |

The sample covers 20 of 92 indexed listings with 54 Pass, 5 Warn and 1 Fail. The single Fail is crawler on Snyk; the five Warn cells land on autoresearch-skill (Socket), docs-maker (Snyk), research (Snyk), seo-maker (Snyk) and crawler (Socket). The other 72 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 4,394 combined installs across 92 indexed listings; 16 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- The install index outruns the tree: 92 indexed listings but only 41 skill directories in the current `skills/` tree. The legacy flat names were consolidated into the `hyper-*` suite, so 51 indexed listings have no standalone counterpart.
- Only 20 of the 92 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Install and catalog documentation is Korean-first, so non-Korean readers rely on the English SKILL.md files.
- The sample's one Fail (crawler) predates its consolidation into the hyper suite; treat the legacy verdict as stale and re-check the current skill.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [CC Polymath - Atomic Skills Discovery Setup Guide](/hermes/skills/catalog/rand-cc-polymath-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Ask for the outcome, not the skill name; the `hyper` router picks the right chain for the task.
- Read a skill's SKILL.md before relying on it; the index names may lag the current tree.
- Use `-g` only when you want every agent on the machine to see the skills; otherwise install per project.
- Pair deploy and git skills with their approval gates so irreversible actions stay user-confirmed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
