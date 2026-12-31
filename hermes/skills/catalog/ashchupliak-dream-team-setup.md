---
title: "Dream Team - Claude Code Workflow and Skills Setup"
description: "ashchupliak/dream-team: 0.8K combined installs across 13 listings; Claude Code workflows and skills for Kotlin, Next.js, Prisma and Kubernetes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ashchupliak-dream-team-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "kotlin", "nextjs", "workflows"]
---

# Dream Team - Setup Guide

**Source:** [ashchupliak/dream-team](https://www.skills.sh/ashchupliak/dream-team) via skills.sh - 0.8K combined installs across 13 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 5 stars, no LICENSE file, main branch, last pushed 2025-12-08, skills/<name>/SKILL.md with agents/ and commands/ folders, 54 files.
**Category:** Claude Code workflows (single and multi-agent commands plus Kotlin, Next.js, Prisma and Kubernetes skills)
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 38 Pass, 0 Warn, 1 Fail.

Dream Team is a set of effective Claude Code workflows built on official Anthropic patterns. Version 3.0 ships a /solo command for single-agent work and a /team command for a seven-phase multi-agent flow, plus eight specialist agents and thirteen skills covering Kotlin, Spring Boot, Next.js, Prisma, JOOQ, gRPC, Kubernetes, Helm, OpenTelemetry and the Codex CLI.

The suite is opinionated about ceremony: it builds context automatically, asks questions only when needed, works incrementally and self-reviews, with /team reserved for genuinely complex features. The repository carries no LICENSE file even though the README states MIT.

## Installation

Install the plugin (recommended), or clone and run the installer:

```bash
# Option 1: Plugin (Recommended)
claude plugins add https://github.com/ashchupliak/dream-team

# Option 2: Manual
git clone https://github.com/ashchupliak/dream-team.git
cd dream-team
./install.sh
```

The README carries no npx skills add command; the skills.sh listing command is `npx skills add ashchupliak/dream-team`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kotlin-spring-boot | 156 | Kotlin and Spring Boot 3.x patterns for backend services, REST APIs, dependency injection and controllers. |
| flyway-migrations | 133 | Flyway database migrations for schema changes, data migrations, version management and PostgreSQL DDL. |
| k8s-helm | 114 | Kubernetes and Helm patterns for deployment configs, services, ConfigMaps, Secrets and chart management. |
| grpc-protobuf | 83 | gRPC and Protocol Buffers for service-to-service communication, API definitions and streaming. |
| prisma-patterns | 75 | Prisma ORM patterns for Next.js database access, schema design, migrations and relations. |
| nextjs-patterns | 54 | Next.js 15 App Router patterns for pages, API routes, server and client components and middleware. |
| jooq-patterns | 46 | JOOQ type-safe SQL for database queries, repositories and PostgreSQL-specific features. |
| kotlin-patterns | 42 | Kotlin and Spring Boot patterns for the Orca service's backend features, services and controllers. |
| tanstack-query | 23 | TanStack React Query patterns for data fetching, caching, mutations and server state. |
| api-design | 23 | REST API design principles and patterns for endpoints, DTOs and API structure. |
| systematic-planning | 21 | Systematic feature planning workflow for complex features needing a structured approach. |
| opentelemetry | 19 | OpenTelemetry for distributed tracing, metrics, instrumentation and monitoring. |
| codex | 15 | Delegate coding tasks to the Codex CLI for repetitive generation, refactoring and analysis. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Dream Team encodes a research-backed bet that a single-threaded agent with continuous context outperforms a multi-agent swarm for most day-to-day work, and it ships both paths so the agent can choose. The /solo command builds context, assesses confidence, works incrementally and self-reviews, while /team spins up a seven-phase multi-agent flow only for features that genuinely need parallel exploration.

The thirteen skills are the concrete, reusable layer a Hermes agent invokes by domain: Kotlin and Spring Boot for the backend, Next.js and Prisma for the frontend, JOOQ and Flyway for data, Kubernetes and Helm for deployment, gRPC for inter-service contracts and OpenTelemetry for observability. The codex skill offloads repetitive generation to the Codex CLI, and systematic-planning gives complex features a structured approach up front.

## Usage

| You say | What happens |
|---|---|
| "Fix the login bug" | Runs /solo: builds context, finds the pattern, fixes it incrementally and self-reviews. |
| "Add OAuth with Google and GitHub" | Runs /team, a seven-phase multi-agent flow from discovery through review. |
| "Add a Flyway migration for this schema change" | Loads flyway-migrations for PostgreSQL DDL and version management. |
| "Set up tracing for my service" | Loads opentelemetry for distributed tracing, metrics and instrumentation. |
| "Add rate limiting to the API" | Loads kotlin-spring-boot patterns and applies them to the service layer. |
| "Offload this refactor to Codex" | Loads codex and delegates the repetitive work to the Codex CLI. |

## Verification

Confirm two skill files exist on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ashchupliak/dream-team/main/skills/kotlin-spring-boot/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ashchupliak/dream-team/main/skills/systematic-planning/SKILL.md | head -8
```

After installing, check the skill folder is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kotlin-spring-boot | Pass | Pass | Pass |
| flyway-migrations | Pass | Pass | Pass |
| k8s-helm | Pass | Pass | Pass |
| grpc-protobuf | Pass | Pass | Pass |
| prisma-patterns | Pass | Pass | Pass |
| nextjs-patterns | Pass | Pass | Pass |
| jooq-patterns | Pass | Pass | Pass |
| kotlin-patterns | Pass | Pass | Pass |
| tanstack-query | Pass | Pass | Pass |
| api-design | Pass | Pass | Pass |
| systematic-planning | Pass | Pass | Pass |
| opentelemetry | Pass | Pass | Pass |
| codex | Pass | Pass | Fail |

The sample covers all 13 indexed listings, with 38 Pass, 0 Warn and 1 Fail across the three scanners. The single Fail cell is Snyk on the codex skill; Gen Agent Trust Hub and Socket pass every sampled skill.

## Limitations

- Snapshot data, verified 2026-12-30: 804 combined installs across 13 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2025-12-08. Counts drift over time.
- The repository carries no LICENSE file even though the README states MIT, so treat the license status as uncertain before commercial reuse.
- The last push is 2025-12-08, over a year before this snapshot, so the suite is not actively maintained as of this check.
- The /team flow and its specialist agents are multi-agent by design; the README notes multi-agent systems use roughly 15x more tokens than a single agent.
- The codex skill offloads work to the external Codex CLI, which brings its own dependency and cost outside this repository.

## Related

- [Claude Code Java - Spring and JVM Review Suite](/hermes/skills/catalog/claude-code-java-setup)
- [Research-Plan-Implement Skills - Agent Workflow Setup](/hermes/skills/catalog/maibornwolff-acf-research-plan-implement-skills-setup)
- [BMAD Planning and Orchestrator - Claude Code Plugin](/hermes/skills/catalog/aj-geddes-claude-code-bmad-skills-setup)
- [Multi-Agent Review - Adversarial Code Review Setup](/hermes/skills/catalog/multi-agent-review-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Default to /solo for bug fixes, small features, investigations, reviews and refactors; reach for /team only when you need multiple architecture options.
- Add a project CLAUDE.md with build, test and lint commands so the agent builds context automatically.
- Invoke skills by domain in the request rather than by name; the agent selects the right one from its description.
- Keep the archived specialist commands in commands/archive/ for reference; they are kept for comparison, not active use.
- Tell the agent to proceed with assumptions when it asks too many questions, or to ask more when it guesses where it should not.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
