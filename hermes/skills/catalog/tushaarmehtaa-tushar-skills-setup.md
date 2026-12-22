---
title: "Slashskills - Reusable Agent Workflow Skills Setup"
description: "tushaarmehtaa/tushar-skills: 2.2K combined installs across 67 listings; reusable SKILL.md workflows for Codex, Claude Code and Cursor."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tushaarmehtaa-tushar-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "product", "workflow", "codex", "claude code"]
---

# Slashskills - Setup Guide

**Source:** [tushaarmehtaa/tushar-skills](https://www.skills.sh/tushaarmehtaa/tushar-skills) via skills.sh - 2.2K combined installs across 67 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 12 stars, MIT license, `main` branch, last pushed 2026-11-04, 35 self-contained Agent Skills at the repo root with per-skill references, plus plugin and plugins-labs re-packagings (919 files).
**Category:** Reusable product, marketing and dev workflows as Agent Skills
**Quality Tier:** 🟠 Orange. 20 of 67 sampled skills, 3 scanners each: 50 Pass, 6 Warn, 4 Fail.

Slashskills (repo tushaarmehtaa/tushar-skills) packages reusable SKILL.md workflows from real projects, installable in Codex, Claude Code and Cursor. Each skill owns a meaningful outcome rather than a single code snippet, and ships as a standard Agent Skills package with any references the workflow needs. The public catalog shows required access and supported surfaces, and a QUALITY.md file defines the interaction, evidence, execution and evaluation standard every package must meet.

The README catalog documents 35 focused skills across four groups (Shape, Build, Ship, Grow). The skills.sh index is wider: 67 indexed listings, several of which no longer have a counterpart in the current tree. The repo history shows an August 2026 commit titled "refactor catalog into 30 outcome-driven skills", which folded earlier per-task listings such as wire-auth, ship-credits and landing-copy into the current outcome-driven set; those names still carry install counts on skills.sh.

## Installation

The README installs through the directory installer, with a deterministic global install per runtime:

```bash
# Codex
npx skills add tushaarmehtaa/tushar-skills --skill <slug> -g -a codex -y

# Claude Code
npx skills add tushaarmehtaa/tushar-skills --skill <slug> -g -a claude-code -y

# Cursor
npx skills add tushaarmehtaa/tushar-skills --skill <slug> -g -a cursor -y
```

Omit `--skill <slug>` to install every skill. Claude Code can also install them as plugins (slashskills holds the five skills tested in Claude Code, slashskills-labs holds the rest):

```text
/plugin marketplace add tushaarmehtaa/tushar-skills
/plugin install slashskills@slashskills
/plugin install slashskills-labs@slashskills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remove-ai-slop | 114 | Auditing and removing AI-like design and copy defaults using rendered evidence and confidence scoring. |
| wire-auth | 72 | Implementing auth, user sync, data isolation and route protection for Clerk, NextAuth or Supabase. |
| ship-credits | 71 | Scaffolding credit metering with storage, atomic spending, payments, state, UI, promos and audit history. |
| deploy-check | 68 | Running a production preflight across release scope, tests, builds, secrets, migrations, config, observability and rollback. |
| landing-copy | 61 | Auditing, rewriting or generating landing-page copy across headlines, CTAs, proof, features and objections. |
| changelog | 60 | Turning a verified git range into audience-appropriate changelog copy and optional visual assets. |
| readme | 57 | Auditing, writing and verifying README files for adoption, operation, contribution or internal orientation. |
| rate-limit | 57 | Implementing or auditing Upstash Redis rate limits with trusted user, tenant, API-key or IP identifiers. |
| decision-doc | 55 | Facilitating, researching, writing or auditing decision records with options, evidence and review triggers. |
| seo-ready | 54 | Auditing and fixing SEO and AEO across metadata, schema, sitemaps, robots, content and AI crawler access. |
| economics | 54 | Calculating per-action AI product economics, margins, free-tier costs, caching savings and batch discounts. |
| aeo-ready | 53 | Auditing and improving AI search visibility with schema, llms.txt, crawler rules and answer-first content. |
| segment-users | 51 | Analyzing a database schema and generating behavioral user segments, queries and actions. |
| app-copy | 51 | Auditing or writing UI microcopy for empty, error, loading, onboarding, dialog and success states. |
| teardown | 49 | Analyzing a product, landing page or app across positioning, copy, proof, UX and design. |
| mvp-spec | 49 | Turning a validated product idea into a scoped MVP spec with features, data model, routes, pages and stack. |
| cold-email | 49 | Writing short, signal-based cold emails and follow-ups with deliverability checks. |

The remaining 50 indexed listings range from 1 to 48 installs.

## Why This Matters for Hermes Agents

Most skill collections hand you prompts; Slashskills hands you outcome-shaped workflows with an explicit evidence and evaluation standard. The Ship and Grow groups are the practical core: remove-ai-slop, deploy-check, changelog and rate-limit each encode the checks a shipping product actually needs, so an agent stops at "it looks done" only when the preflight says so.

The economics and aeo-ready skills fill gaps general-purpose agents get wrong: per-action AI cost with caching and batch discounts, and AI-search visibility that goes past classic SEO metadata into schema, llms.txt and crawler rules. For a builder whose agent now has to ship and measure, those are concrete levers rather than vague advice.

There is a documented drift to be aware of: the skills.sh index outruns the repo, so a handful of high-install names (wire-auth, ship-credits, landing-copy) are indexed but no longer ship in the current tree. Treat the README catalog as the source of truth for what actually installs today.

## Usage

| You say | What happens |
|---|---|
| "Run a production preflight before I deploy" | deploy-check walks release scope, tests, builds, secrets, migrations, config and rollback. |
| "Audit my landing page for AI-slop copy" | remove-ai-slop reviews the interface for generic or repetitive patterns with confidence scoring. |
| "Wire up Clerk auth for this Next.js app" | wire-auth implements auth, user sync, data isolation and protected routes. |
| "What should we charge for this AI feature?" | economics computes per-action costs, margins, free-tier spend and caching savings. |
| "Turn last week's commits into a changelog" | changelog reads the git range and writes audience-appropriate release copy. |
| "Which users are about to churn?" | segment-users analyzes the schema and generates behavioral segments and queries. |

## Verification

Confirm a skill file exists on the `main` branch before installing; the removal of earlier skills makes this check worthwhile:

```bash
curl -fsSL https://raw.githubusercontent.com/tushaarmehtaa/tushar-skills/main/remove-ai-slop/SKILL.md | head -12
```

Note that several indexed names no longer resolve: wire-auth, ship-credits and landing-copy return 404 on the current tree, so verify any listing you plan to install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remove-ai-slop | Pass | Pass | Pass |
| wire-auth | Pass | Fail | Pass |
| ship-credits | Pass | Pass | Warn |
| deploy-check | Pass | Pass | Pass |
| landing-copy | Pass | Pass | Pass |
| changelog | Pass | Pass | Pass |
| readme | Pass | Pass | Pass |
| rate-limit | Pass | Pass | Pass |
| decision-doc | Pass | Pass | Pass |
| seo-ready | Pass | Pass | Pass |
| economics | Pass | Pass | Warn |
| aeo-ready | Pass | Pass | Warn |
| segment-users | Pass | Pass | Pass |
| app-copy | Pass | Pass | Pass |
| teardown | Pass | Pass | Warn |
| mvp-spec | Pass | Pass | Pass |
| cold-email | Pass | Fail | Warn |
| supabase | Pass | Pass | Pass |
| ship-email | Pass | Fail | Pass |
| pricing-page | Pass | Fail | Warn |

The sample covers 20 of 67 indexed listings. Every skill passes the Gen Agent Trust Hub, but Socket flags four skills (wire-auth, cold-email, ship-email, pricing-page) and Snyk warns on six. Most skills are documentation plus references with no executable code; the flagged skills touch email sending and payments, so review their reference files before use.

## Limitations

- Snapshot data, verified 2026-12-22: 2,177 combined installs across 67 indexed listings; 12 GitHub stars; MIT license; last pushed 2026-11-04. Counts drift over time.
- The install index outruns the tree: wire-auth, ship-credits, landing-copy, seo-ready, economics, aeo-ready, segment-users, app-copy, teardown, mvp-spec and cold-email carry install counts but have no counterpart in the current repo; they were folded into the outcome-driven refactor.
- The README catalog describes 35 skills, not 67; the four-group (Shape, Build, Ship, Grow) structure is the current source of truth.
- Claude Code plugin skills run with a plugin-name prefix such as /slashskills:deploy-check; standalone installs use the bare name.
- Only chat-capable skills expose a Claude app upload path; skills needing a repository, shell or browser show "local coding agent required".

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install per-runtime with an explicit agent flag (`-a codex`, `-a claude-code`, `-a cursor`) for a deterministic global install.
- Run `npm run catalog:sync` only when editing the repo; the README catalog is generated and should not be hand-edited.
- Read QUALITY.md before authoring a new package; it defines the interaction, evidence, execution and evaluation bar.
- For Claude Code, install the slashskills plugin rather than the standalone set so updates and the plugin prefix are handled for you.
- Treat the README catalog, not the skills.sh index, as the list of what installs today.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
