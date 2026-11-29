---
title: "Vercel Workflow SDK Skills - Durable Workflows Setup"
description: "vercel/workflow: 6.4K combined installs across 6 indexed listings. Official Workflow SDK skills for durable TypeScript workflows and AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vercel-workflow-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "typescript", "vercel"]
---

# Vercel Workflow SDK Skills - Setup Guide

**Source:** [vercel/workflow](https://www.skills.sh/vercel/workflow) via skills.sh - 6.4K combined installs across 6 indexed listings; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [vercel/workflow](https://github.com/vercel/workflow) - 2,546 stars, Apache-2.0 license, branch main, last pushed 2026-11-27; published skills live under `skills/<name>/SKILL.md` (workflow-init, migrating-to-workflow-sdk, internal-dev-workbench, migrating-workflow-v4-to-v5, migrating-world-v4-to-v5), with web-guidelines under `.agents/skills/web-guidelines/SKILL.md` and an extra unindexed skill at `skills/workflow/SKILL.md`.

**Category:** Development

**Quality Tier:** 🟡 Yellow - Apache-2.0 and 2,546 stars, but two of the six sampled listings carry a Warn cell on Snyk (migrating-world-v4-to-v5, web-guidelines); four pass all three auditors.

vercel/workflow is the repository for Vercel's Workflow SDK, which makes TypeScript and JavaScript functions durable: it persists workflow progress, retries failed steps, and ships built-in observability, letting workflows suspend without using compute while they wait. The skills.sh index lists 6 skills at 6,399 combined installs, dominated by workflow-init at 3,990.

The published skills cover first-time setup, migrating existing orchestration systems (Temporal, Inngest, Trigger.dev, AWS Step Functions) to the SDK, and contributor tooling for the repository itself. web-guidelines, which governs changes to the observability UI, lives under `.agents/skills/` and is documented as not published for SDK users.

## Installation

Add the whole pack from skills.sh:

```bash
npx skills add vercel/workflow
```

Install the SDK in an existing project, then open the local observability UI:

```bash
npm install workflow
npx workflow web
```

For Next.js the README wraps the framework config with `withWorkflow` from `workflow/next`, then starts workflows from `workflow/api`. The workflow-init skill walks the framework-specific getting-started guide for Next.js, Express, Hono, Fastify, NestJS, Nitro, Nuxt, Astro, SvelteKit or Vite, auto-detecting the framework from `package.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| workflow-init | 3,990 | Install and configure Vercel Workflow SDK before it exists in node_modules, auto-detecting the framework (Next.js, Express, Hono, Fastify, NestJS, Nitro, Nuxt, Astro, SvelteKit or Vite) and following its getting-started guide. |
| migrating-to-workflow-sdk | 829 | Migrate Temporal, Inngest, Trigger.dev and AWS Step Functions workflows to the Workflow SDK, porting activities, workers, signals, task tokens and child workflows. |
| internal-dev-workbench | 740 | Spin up a portless plus tmux dev session with worktree-isolated localhost URLs for the Next.js workbench and observability UI, plus a Claude statusline. |

The remaining 3 indexed listings range from 35 to 417 installs.

## Why This Matters for Hermes Agents

Vercel Workflow SDK skills are a worked example of a vendor shipping agent skills alongside a production SDK in one repository, split by audience: five published skills under `skills/` for SDK users and web-guidelines under `.agents/skills/` for contributors only. The migration skill is the most instructive for builders: it encodes the conversion of four competing orchestration systems (Temporal, Inngest, Trigger.dev, AWS Step Functions) into a single target, with a codemod for Inngest (`workflow migrate inngest`) that the skill finishes by hand. workflow-init shows the durable setup pattern of detecting a framework from `package.json` and delegating to versioned getting-started guides. The Workflow SDK itself is relevant to durable Hermes tooling: it makes long-running, multi-step work resumable across restarts, with hooks and webhooks for external events, which maps directly to long-lived agent workflows that must survive a process restart.

## Usage

| You say | What happens |
|---|---|
| "Set up Workflow SDK in my Next.js app" | Uses workflow-init to detect Next.js and follow its getting-started guide through install, config and a first workflow. |
| "Migrate my Temporal workflow to Workflow SDK" | Uses migrating-to-workflow-sdk to port activities, workers and signals to workflows and steps. |
| "Migrate my Inngest workflow" | Uses migrating-to-workflow-sdk to run the `workflow migrate inngest` codemod first, then finish the TODOs it leaves. |
| "Give me a portless dev session for workflow" | Uses internal-dev-workbench to spin up the tmux layout with worktree-scoped localhost URLs. |
| "Upgrade Workflow SDK 4.x to 5.0" | Uses migrating-workflow-v4-to-v5 to handle the removed v4 APIs such as `runStep` and `stepEntrypoint`. |
| "What rules apply to the observability UI?" | Uses web-guidelines to apply the package rules for packages/web and packages/web-shared before a PR. |

## Verification

The published skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/vercel/workflow/main/skills/workflow-init/SKILL.md
```

After a clone, list the skill directories to confirm the set:

```bash
git clone --depth 1 https://github.com/vercel/workflow.git /tmp/vercel-workflow
ls /tmp/vercel-workflow/skills/
ls /tmp/vercel-workflow/.agents/skills/
```

Five published skill directories ship under `skills/` (workflow-init, migrating-to-workflow-sdk, internal-dev-workbench, migrating-workflow-v4-to-v5, migrating-world-v4-to-v5) plus an unindexed `workflow` skill; web-guidelines ships under `.agents/skills/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| workflow-init | Pass | Pass | Pass |
| migrating-to-workflow-sdk | Pass | Pass | Pass |
| internal-dev-workbench | Pass | Pass | Pass |
| migrating-workflow-v4-to-v5 | Pass | Pass | Pass |
| migrating-world-v4-to-v5 | Pass | Pass | Warn |
| web-guidelines | Pass | Pass | Warn |

Two listings carry a Warn on Snyk (migrating-world-v4-to-v5, web-guidelines) and none carry a Fail; four pass all three auditors. This guide is Yellow because of those Warns, so review each skill's Snyk page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-11-29: 6,399 combined installs across 6 indexed listings; 2,546 GitHub stars; Apache-2.0 license; last pushed 2026-11-27. Counts drift over time.
- The tree carries an extra skill, `skills/workflow/SKILL.md` (the `/workflow` slash command that reads version-matched docs from `node_modules/workflow/docs`), which is not one of the 6 indexed listings in this snapshot.
- web-guidelines is contributor-only: it lives under `.agents/skills/` and the repo's AGENTS.md documents it as not published for SDK users.
- internal-dev-workbench is opt-in contributor tooling that requires tmux and portless installed; the standard dev path (`pnpm dev`) is unaffected.
- Install counts are concentrated in workflow-init (3,990); the four migration and contributor skills together account for under 2,400 installs.

## Related

- [components.build - UI Component Standards Setup](/hermes/skills/catalog/vercel-components-build-setup)
- [M. Collina Node Skills - Fastify & Node.js Agent Suite Setup](/hermes/skills/catalog/mcollina-node-skills-setup)
- [Webhook Skills - Provider Webhook Receivers and Verification](/hermes/skills/catalog/webhook-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing; the curl path above gives you the whole skill to review.
- Prefer `npx skills add vercel/workflow` for reproducibility; the workflow-init skill then routes you to the right getting-started guide.
- Let workflow-init hand off to the `/workflow` skill after setup, which reads the docs bundled in `node_modules/workflow/docs`.
- For Inngest migrations, run the `workflow migrate inngest` codemod first so the migration skill only finishes what it leaves as TODOs.
- web-guidelines and internal-dev-workbench are contributor tooling; skip them unless you are working inside the vercel/workflow repository itself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
