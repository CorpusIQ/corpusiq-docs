---
title: "SaaS Builder Skills - End to End SaaS Lifecycle Setup"
description: "martinolivero/saas-builder: 0.7K combined installs across 21 listings; lifecycle skills to build a secure SaaS end to end with a CLI agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/martinolivero-saas-builder-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "saas", "secure coding", "payments", "auth"]
---

# SaaS Builder Skills - Setup Guide

**Source:** [martinolivero/saas-builder](https://www.skills.sh/martinolivero/saas-builder) via skills.sh - 0.7K combined installs across 21 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 19 stars, MIT license, `main` branch, last pushed 2026-12-18, one skill per folder under `skills/` (some with a `references/field-notes.md`), shipped as a multi-CLI plugin, 48 files.
**Category:** SaaS and web-app development lifecycle (design, architecture, data, auth, payments, security and pre-ship review)
**Quality Tier:** 🟠 Orange. 20 of 21 sampled skills, 3 scanners each: 53 Pass, 3 Warn, 4 Fail.

martinolivero/saas-builder is a lifecycle suite for building a SaaS end to end with a CLI agent. The repo carries 22 skills (21 of them indexed on skills.sh), orchestrated by a router that figures out what you are actually building before any code is written, then routes across discovery, architecture, backend, security, payments, polish and deploy. The author frames it as field notes from production apps that passed every test, and it is designed to pair with Superpowers.

Security is the through-line: secure-coding applies OWASP prevention while you write, rls-audit proves Postgres row-level security from outside with the public key, and pre-ship-security runs a fast pre-deploy check that escalates to deep-audit tools only for high-risk apps. The `deployment` skill exists in the repo but is not among the 21 indexed listings.

## Installation

```bash
npx skills add martinolivero/saas-builder
```

This is the skills.sh listing command; the README carries no `npx skills add` line. The README's own install is per-CLI, via each platform's plugin manifest. For Claude Code:

```text
/plugin marketplace add MartinOlivero/saas-builder
/plugin install saas-builder
```

For Codex and the Gemini CLI:

```bash
codex plugin marketplace add MartinOlivero/saas-builder
gemini extensions install https://github.com/MartinOlivero/saas-builder
```

OpenCode has no marketplace, so the README has you clone the repo and link the `skills/` folder. After installing, skills activate automatically based on what you ask.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-performance | 125 | Hit Core Web Vitals targets (LCP, INP, CLS) with Vite chunking, code splitting and image or font fixes. |
| landing-page | 121 | Build a landing or sales page: ask up to 3 questions, apply a proven section order, generate copy and produce ready-to-use components. |
| ui-design | 120 | Make visual design decisions and build components with a design system generated before code, avoiding generic AI aesthetics. |
| image-to-code | 120 | Generate a design image, analyze it, then implement a website to match it closely (image-first website to code). |
| accessibility | 113 | Build or review UI for WCAG 2.2 AA: keyboard, screen readers, ARIA, contrast, focus states and accessible forms. |
| pwa | 12 | Turn a web app into an installable, offline-capable PWA with vite-plugin-pwa and the right caching strategy. |
| data-modeling | 12 | Design a Postgres schema, model multi-tenancy safely and enforce migration and indexing discipline. |
| architecture-primer | 12 | Decide system architecture from scratch: discovery, a decision tree and concrete decisions with trade-offs. |
| secure-coding | 11 | Prevent vulnerabilities while writing backend, API, auth and data code with OWASP Top 10 rules, validation and secrets hygiene. |
| api-design | 11 | Design an API with REST conventions, a REST-vs-GraphQL decision, pagination, error formats and env-config validation. |
| product-discovery | 10 | Separate the problem from the solution, validate the market and define a prioritized MVP. |
| saas-router | 9 | The entry point: ask 2-3 questions and route any product request to the right specialist skill. |
| technical-seo | 9 | Make a web app discoverable and shareable: meta tags, OpenGraph, sitemap, robots.txt, JSON-LD and SPA prerendering. |
| pre-ship-security | 9 | Run a fast pre-deploy security review (npm audit, secret scan, OWASP checklist) and escalate only for high-risk apps. |
| payments | 9 | Wire Stripe correctly: checkout to signature-verified webhook to idempotent fulfillment, plus a sane pricing model. |
| auth | 9 | Add authentication and authorization, picking a provider and pattern instead of rolling auth from scratch. |

The remaining 5 indexed listings range from 6 to 7 installs.

## Why This Matters for Hermes Agents

Most AI coding help jumps straight to implementation, and the result is a gradient UI on a stack nobody chose, with a string-concatenated query and a checkout that fulfills on a client redirect. This suite does the thinking before the building and bakes the safe default in as you go, which is the difference between a demo and something you can actually ship. The router-first design matters for agents: instead of every skill fighting to answer, one entry point asks a couple of questions and hands off with full context. For Hermes builders, the two-pass security model is the standout idea, prevention while you write and verification before you ship, rather than an audit after the vulnerability already exists. The field notes are the other reusable asset: each failure is written as symptom, cause and how to check for it in your app, so an agent can look for known production bugs instead of only passing a linter.

## Usage

| You say | What happens |
|---|---|
| "I want to build a SaaS for freelancers." | The router asks 2-3 questions, then routes through discovery, architecture, data modeling, API, auth and UI design. |
| "Build me a sales page for my course." | Loads landing-page, asks about offer and audience, and generates copy plus components. |
| "Add an endpoint to update a user's profile." | Loads secure-coding and adds validation, an authz check and a mass-assignment guard as it writes. |
| "Add Stripe subscriptions with monthly and annual plans." | Loads payments and wires checkout, webhook and idempotent fulfillment plus the customer portal. |
| "Can someone read my tables with the public key?" | Loads rls-audit and proves every gap in the live policies from outside. |
| "Is this safe to ship?" | Loads pre-ship-security and runs a fast npm audit, secret scan and OWASP checklist. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/martinolivero/saas-builder/main/skills/saas-router/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/martinolivero/saas-builder/main/skills/secure-coding/SKILL.md | head -8
```

After installing, confirm the skills folder is present in the agent's skills directory and read a SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-performance | Pass | Pass | Pass |
| landing-page | Pass | Pass | Fail |
| ui-design | Pass | Pass | Pass |
| image-to-code | Pass | Pass | Pass |
| accessibility | Pass | Pass | Pass |
| pwa | Pass | Pass | Pass |
| data-modeling | Pass | Pass | Warn |
| architecture-primer | Pass | Pass | Pass |
| secure-coding | Pass | Pass | Pass |
| api-design | Pass | Pass | Pass |
| product-discovery | Pass | Pass | Pass |
| saas-router | Pass | Pass | Warn |
| technical-seo | Pass | Pass | Pass |
| pre-ship-security | Pass | Pass | Fail |
| payments | Pass | Pass | Fail |
| auth | Pass | Pass | Fail |
| rls-audit | Pass | Pass | Warn |
| multi-tenancy | Pass | Pass | Pass |
| design-taste-frontend | Pass | Pass | Pass |
| integrations | Pass | Pass | Pass |

The sample covers 20 of 21 indexed listings, with 53 Pass, 3 Warn and 4 Fail across the three scanners. Every Gen Agent Trust Hub and Socket cell is Pass; the four Fail cells and three Warn cells all land in Snyk, on landing-page, pre-ship-security, payments and auth (Fail) and data-modeling, saas-router and rls-audit (Warn). The one unsampled listing (ai-features) has no verdict here.

## Limitations

- Snapshot data, verified 2026-12-25: 745 combined installs across 21 indexed listings; 19 GitHub stars; MIT; last pushed 2026-12-18. Counts drift over time.
- The repo ships 22 skills, but only 21 are indexed on skills.sh; `deployment` exists in the tree with no install count.
- Only 20 of the 21 indexed listings carry a sampled security verdict above; ai-features is unreviewed here.
- Install coverage is tested on Claude Code and OpenCode; the Gemini, Codex and Copilot manifests are packaged to spec but not run end to end.
- `design-taste-frontend` and `image-to-code` are vendored from leonxlnx/taste-skill under its MIT license.

## Related

- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)
- [Julianromli Skills - Frontend and Product Craft](/hermes/skills/catalog/julianromli-ai-skills-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair it with Superpowers: saas-builder owns product building, Superpowers owns the dev process (brainstorm, TDD, git), so install both.
- Let the router lead; asking for the product, not the skill name, is how the right specialist gets picked.
- Read the field notes in a skill's `references/` folder before a release, they describe bugs no linter or test caught.
- For apps touching money or sensitive data, heed the pre-ship gate's escalation to deep-audit tools.
- Install `design-taste-frontend` explicitly if it does not arrive as a plugin dependency, the design skills get sharper with it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
