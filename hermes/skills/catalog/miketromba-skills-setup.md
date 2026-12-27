---
title: "Mike Tromba Skills - Agent Skills Collection Setup"
description: "miketromba/skills: 0.4K combined installs across 28 listings; agent skills for SaaS tooling, legal docs, cloud and code review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/miketromba-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "saas tooling", "legal docs", "cloud", "code review"]
---

# Mike Tromba Skills - Setup Guide

**Source:** [miketromba/skills](https://www.skills.sh/miketromba/skills) via skills.sh - 0.4K combined installs across 28 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `master` branch, last pushed 2026-08-26, one skill per folder (`skills/<skill>/SKILL.md`), 43 files.
**Category:** SaaS tooling, legal docs, cloud and infrastructure, code review
**Quality Tier:** 🟠 Orange. 20 of 28 sampled skills, 3 scanners each: 55 Pass, 4 Warn, 1 Fail.

miketromba/skills is a collection of open-source agent skills for AI coding assistants such as Cursor, Claude Code and GitHub Copilot. The 28 indexed listings span documentation references for popular SaaS and cloud tools (Drizzle, Fumadocs, PostHog, Mintlify, Supabase, Railway, Hetzner, Bun, TanStack Query, Vercel), legal drafting (legal-tos-privacy), and review loops (code-review, review-fix-loop, partitioned-review-fix-loop).

The README's Available Skills table documents eight skills; the rest are described in each skill's own SKILL.md and listed on skills.sh. Most of the suite is reference documentation an agent loads on demand, with a few that bundle scripts, such as the calculator CLI and the legal drafting workflow.

## Installation

Install one skill or all of them:

```bash
npx skills add miketromba/skills --skill railway-cli
npx skills add miketromba/skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| legal-tos-privacy | 210 | Draft Terms of Service and Privacy Policy documents for SaaS apps from a codebase audit. |
| calculator | 20 | Precise arithmetic via a bundled CLI so the agent never does mental math. |
| railway-cli | 17 | Manage Railway deployments, services, variables and domains from the CLI. |
| fumadocs | 17 | Build and configure Fumadocs documentation for Next.js and other frameworks. |
| bun | 13 | Bun runtime, bundler, package manager and test runner documentation. |
| drizzle | 9 | Drizzle ORM documentation for schema, migrations, queries and RLS. |
| supabase | 7 | Supabase docs for Postgres, auth, storage, edge functions and realtime. |
| quickjs-sandbox | 7 | Run untrusted JS/TS in an isolated QuickJS WebAssembly sandbox. |
| qa-testing | 7 | Autonomously QA and verify an application with browser automation. |
| vercel-platforms | 6 | Vercel for Platforms docs for multi-tenant and multi-project apps. |
| tanstack-query | 6 | TanStack Query docs for fetching, caching and server state management. |
| openclaw | 6 | OpenClaw docs for deploying agents across messaging channels. |
| hetzner-cloud | 6 | Hetzner Cloud API docs for servers, networks, volumes and DNS. |

The remaining 15 indexed listings range from 3 to 5 installs.

## Why This Matters for Hermes Agents

This suite is a grab bag of on-demand reference skills for the tools a SaaS builder already touches. Instead of an agent guessing an API, the drizzle, supabase, fumadocs, mintlify, tanstack-query and hetzner-cloud skills load the vendor's own guidance with trigger wording, so the agent answers from documentation rather than memory.

Two skills stand out as genuine workflows rather than references. legal-tos-privacy audits a codebase, infers company details and drafts ready-to-publish Terms of Service and Privacy Policy documents, which is a high-stakes task agents normally do badly. calculator routes arithmetic through a bundled CLI script so a Hermes agent never does mental math, matching the deterministic-computation rule.

The review skills (code-review, review-fix-loop, partitioned-review-fix-loop) give builders a structured loop for iterating on changes until no actionable findings remain, which pairs well with any feature work.

## Usage

| You say | What happens |
|---|---|
| "Draft our ToS and privacy policy" | Loads legal-tos-privacy, audits the codebase and drafts ready-to-publish legal documents. |
| "What is 12 percent of 1840?" | Loads calculator and runs the bundled CLI so the answer is not mental math. |
| "Deploy this service to Railway" | Loads railway-cli and drives the Railway CLI for services, variables and logs. |
| "Set up docs for my Next.js app" | Loads fumadocs and guides the Fumadocs setup and MDX content source. |
| "QA this change in the browser" | Loads qa-testing and verifies the change with browser automation. |
| "Add Supabase auth and storage" | Loads supabase and guides auth, storage, RLS and edge functions setup. |

## Verification

Confirm skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/miketromba/skills/master/skills/railway-cli/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/miketromba/skills/master/skills/legal-tos-privacy/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| legal-tos-privacy | Pass | Pass | Pass |
| calculator | Pass | Pass | Pass |
| railway-cli | Fail | Pass | Warn |
| fumadocs | Pass | Pass | Pass |
| bun | Pass | Pass | Pass |
| drizzle | Pass | Pass | Pass |
| supabase | Pass | Pass | Pass |
| quickjs-sandbox | Pass | Pass | Pass |
| qa-testing | Pass | Pass | Pass |
| vercel-platforms | Pass | Pass | Pass |
| tanstack-query | Pass | Pass | Pass |
| openclaw | Pass | Pass | Pass |
| hetzner-cloud | Pass | Pass | Pass |
| vercel-sandbox | Pass | Pass | Warn |
| sprites-dev | Pass | Pass | Warn |
| saas-website-copy | Pass | Pass | Pass |
| saas-email-marketing | Pass | Pass | Pass |
| posthog | Pass | Pass | Pass |
| mintlify | Pass | Pass | Pass |
| loops | Pass | Pass | Warn |

The sample covers 20 of 28 indexed listings with 55 Pass, 4 Warn and 1 Fail. The single Fail is railway-cli on Gen Agent Trust Hub; the four Snyk Warns sit on railway-cli, vercel-sandbox, sprites-dev and loops. The other 8 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-27: 398 combined installs across 28 indexed listings; 2 GitHub stars; MIT; last pushed 2026-08-26. Counts drift over time.
- Only 20 of 28 listings carry a sampled security verdict; the other 8 are unreviewed here.
- The README's Available Skills table documents only 8 of the 28 indexed listings; the rest are described in each skill's own SKILL.md.
- The repo's default branch is `master`, not `main`; keep that in every raw URL.
- Most skills are reference documentation that spawn a research sub-agent, so they add knowledge rather than execute scripts.

## Related

- [Privacy and Data Protection Skills - 282 Procedures](/hermes/skills/catalog/privacy-data-protection-skills-setup)
- [Supabase Skills - API Operations Setup for Claude Code](/hermes/skills/catalog/nice-wolf-studio-claude-code-supabase-skills-setup)
- [Oakoss Agent Skills - Curated Web Dev Skills Setup](/hermes/skills/catalog/oakoss-agent-skills-setup)
- [ElysiaJS Skill - Bun Web Framework Setup](/hermes/skills/catalog/elysiajs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--skill <name>` to pull one reference at a time; loading all 28 makes a long skill list.
- Use calculator for any arithmetic so the agent never does mental math.
- Pair legal-tos-privacy with a codebase audit before publishing any legal document.
- The reference skills spawn a documentation research sub-agent, so they answer better with a detailed prompt.
- Treat `master` as the canonical branch and do not switch raw URLs to `main`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
