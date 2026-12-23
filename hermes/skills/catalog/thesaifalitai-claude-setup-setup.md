---
title: "Claude Fullstack Freelancer Setup - 41 Claude AI Skills"
description: "thesaifalitai/claude-setup: 0.9K combined installs across 41 listings; one-script auto-setup of 30+ Claude AI skills for full-stack freelancers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thesaifalitai-claude-setup-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "freelancing", "full-stack"]
---

# Claude Fullstack Freelancer - Setup Guide

**Source:** [thesaifalitai/claude-setup](https://www.skills.sh/thesaifalitai/claude-setup) via skills.sh - 0.9K combined installs across 41 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 10 stars, MIT license, `main` branch, last pushed 2026-11-18, per-skill layout `skills/<name>/SKILL.md` with 41 skill directories plus setup scripts, 109 files.
**Category:** Full-stack freelancing / environment setup (Claude Code, Cursor, Aider, Windsurf, web and desktop)
**Quality Tier:** 🟠 Orange. 20 of 41 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

thesaifalitai/claude-setup is an automated setup for full-stack freelancers: one script installs tools, frameworks and VS Code configuration, and wires up 41 Claude AI skills that auto-trigger the right expert for each task. The scripts cover macOS, Linux and Windows, and the skills work with Claude Code, Cursor, Aider and Windsurf, with an export path for claude.ai web and the Claude Desktop app.

The skills span mobile (React Native/Expo, Flutter), backend (Node.js, NestJS, FastAPI, Django, Laravel), frontend (Next.js, Vue, TypeScript), design (uiux-design, ui-ux-pro-max), DevOps and architecture, plus freelancing and token-cost utilities. The top listings by installs are token-tracker and upwork-freelancer. 19 skills are original to the repo; 21 are adapted from Jeffallan/claude-skills and one from nextlevelbuilder, all under MIT-compatible notices.

## Installation

Clone and run the setup script for your platform:

```bash
git clone https://github.com/thesaifalitai/claude-setup.git
cd claude-setup
chmod +x setup.sh && ./setup.sh
```

On Linux use `setup-linux.sh`; on Windows run the PowerShell script. The script checks each item before installing, so it is safe to re-run. To pick individual skills instead of the full set:

```bash
./install_skills.sh
./install_skills.sh --all
./install_skills.sh --category mobile
./install_skills.sh --skill supabase-expert
```

Each skill is a single `SKILL.md` with no scripts or dependencies, so you can also curl a single skill into `~/.claude/skills/<name>/SKILL.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| token-tracker | 176 | Track token usage and cost per request, with session summaries and budget estimates. |
| upwork-freelancer | 171 | Write Upwork proposals, client messages, scoping and milestone plans. |
| token-optimizer | 37 | Cut tokens and cost through model selection, context management and prompt efficiency. |
| uiux-design | 36 | Implement UI code: Tailwind, shadcn/ui, Radix, dark mode, accessibility, Framer Motion. |
| fullstack-architecture | 22 | Architecture and monorepo setup: system design, database schema, multi-tenancy, auth. |
| nodejs-backend | 19 | Node.js, Express, NestJS and Fastify backends: REST/GraphQL, auth, databases, queues. |
| nextjs-frontend | 16 | Next.js, React and Vue frontends: App Router, server components, data fetching, SEO. |
| nestjs-expert | 15 | NestJS apps: modules, dependency injection, guards, interceptors, TypeORM and Prisma. |
| react-native-expo | 14 | Expo-managed React Native: Expo Router, EAS Build/Submit and OTA updates. |
| project-manager | 14 | Agile planning: sprints, backlogs, retrospectives, status reports and scope changes. |
| vue-expert | 13 | Vue 3 with Composition API, Nuxt 3, Quasar and Pinia. |
| flutter-expert | 13 | Flutter architecture decisions: clean architecture, advanced Riverpod and Bloc, performance. |
| flutter-dev | 13 | Flutter and Dart implementation: widgets, state management, navigation and testing. |
| fastapi-expert | 13 | High-performance async Python APIs with FastAPI and Pydantic V2. |
| devops-engineer | 13 | Platform engineering and SRE: GitOps, Kubernetes, observability and incident response. |
| supabase-expert | 12 | Supabase: auth, database, row-level security, storage, edge functions and migrations. |
| stripe-expert | 12 | Stripe payments: checkout, subscriptions, webhooks, Connect and billing portals. |
| secure-code-guardian | 12 | OWASP Top 10 and secure coding: injection, XSS/CSRF, secrets and dependency audits. |
| react-native-expert | 12 | Bare React Native CLI: Turbo Modules, JSI bridging, native modules and Hermes. |
| python-pro | 12 | Python 3.11+ with type safety, async, pytest and mypy configuration. |
| django-expert | 12 | Production Django apps with Django REST Framework, Celery and PostgreSQL. |
| cto-advisor | 12 | Tech strategy, build-vs-buy decisions, DORA metrics and engineering culture. |
| code-reviewer | 12 | Thorough code reviews with actionable feedback. |
| cloud-architect | 12 | AWS, GCP and Azure architecture and multi-cloud patterns. |

The remaining 17 indexed listings range from 9 to 11 installs.

## Why This Matters for Hermes Agents

This repo is a ready-made, opinionated skill library for the full-stack freelance stack. Because each skill is a single `SKILL.md`, a Hermes agent can pull the handful it needs (a framework expert, a token-cost watcher, an Upwork proposal writer) without adopting the whole setup script, which is useful when the agent runs in an environment the scripts do not manage.

The token-tracker and token-optimizer pair is notable for agent work: one measures per-request cost and session totals, the other selects models, manages context and writes token-efficient prompts. The upwork-freelancer skill carries concrete client-communication templates (proposals, scoping, rate negotiation) that are rarely covered by generic coding skills.

## Usage

| You say | What happens |
|---|---|
| "How much did this request cost?" | Runs token-tracker and reports input/output tokens and cost. |
| "Which model should I use for this task?" | Runs token-optimizer and maps the task to a Claude model. |
| "Write an Upwork proposal for this job" | Runs upwork-freelancer and produces a proposal from its templates. |
| "Scaffold a Next.js SaaS app" | Runs scaffold.sh to generate a configured project, or nextjs-frontend for guidance. |
| "Add Stripe subscriptions to my app" | Runs stripe-expert with checkout, webhooks and billing guidance. |
| "Audit this code for security issues" | Runs secure-code-guardian against the OWASP Top 10. |
| "Check my dev environment" | Runs doctor.sh to verify the whole stack. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/thesaifalitai/claude-setup/main/skills/token-tracker/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/thesaifalitai/claude-setup/main/skills/upwork-freelancer/SKILL.md | head -12
```

After installing, run `./doctor.sh` to verify the environment, and read each `skills/<name>/SKILL.md` frontmatter `description` to confirm the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| token-tracker | Pass | Pass | Pass |
| upwork-freelancer | Pass | Pass | Warn |
| token-optimizer | Pass | Pass | Pass |
| uiux-design | Pass | Pass | Pass |
| fullstack-architecture | Pass | Pass | Pass |
| nodejs-backend | Pass | Pass | Pass |
| nextjs-frontend | Pass | Pass | Pass |
| nestjs-expert | Pass | Pass | Pass |
| react-native-expo | Pass | Pass | Warn |
| project-manager | Pass | Pass | Pass |
| vue-expert | Pass | Pass | Pass |
| flutter-expert | Pass | Pass | Pass |
| flutter-dev | Pass | Pass | Fail |
| fastapi-expert | Pass | Pass | Pass |
| devops-engineer | Pass | Pass | Pass |
| supabase-expert | Pass | Pass | Pass |
| stripe-expert | Pass | Pass | Pass |
| secure-code-guardian | Pass | Pass | Pass |
| react-native-expert | Pass | Pass | Pass |
| python-pro | Pass | Pass | Pass |

The sample covers 20 of 41 indexed listings. One listing carries a Snyk Fail (flutter-dev) and two carry a Snyk Warn (upwork-freelancer, react-native-expo); every other verdict is Pass. These are prompt-and-workflow skills, so flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 863 combined installs across 41 indexed listings; 10 GitHub stars; MIT license; last pushed 2026-11-18. Counts drift over time.
- The skills target Claude Code as the primary engine; Cursor, Aider and Windsurf only get shared coding standards, not the full skill system.
- The ui-ux-pro-max skill uses a Python BM25 search engine that only runs in Claude Code CLI; on web and desktop it falls back to embedded knowledge.
- 21 skills are adapted from Jeffallan/claude-skills and one from nextlevelbuilder, so authorship varies; upstream notices live in THIRD_PARTY_NOTICES.md.
- The one-line install (`curl | bash`) does not copy skills locally; use the git clone method to get all 41 skills.

## Related

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Han Skills - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/han-setup)
- [Patterns.dev Skills - UI and Rendering Patterns Setup](/hermes/skills/catalog/patterns-dev-skills-setup)
- [PeterHdd Agent Skills - Role-Based Engineering Setup](/hermes/skills/catalog/peterhdd-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the git clone method rather than the one-liner so the 41 skills actually land on disk.
- Run `./doctor.sh` after setup to catch missing tools the same way `flutter doctor` does.
- Install token-tracker and token-optimizer together: one measures, the other reduces.
- Use `./install_skills.sh --category <name>` to install only the skills you need instead of all 41.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
