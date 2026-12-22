---
title: "JetBrains Skills - Curated Agent Skills Collection"
description: "jetbrains/skills: 4.2K combined installs across 88 listings; JetBrains-verified catalog of Kotlin, Spring and web development agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jetbrains-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "kotlin", "spring", "jetbrains", "software engineering"]
---

# JetBrains Skills - Setup Guide

**Source:** [jetbrains/skills](https://www.skills.sh/jetbrains/skills) via skills.sh - 4.2K combined installs across 88 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 411 stars, no LICENSE file, `main` branch, last pushed 2026-10-21, 129 skills in a flat top-level directory layout with one directory per skill and a `metadata.source` link in each SKILL.md.
**Category:** Software engineering / Kotlin, Spring and web development agent skills
**Quality Tier:** 🟡 Yellow. 20 of 88 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

JetBrains Skills is a JetBrains-filtered and JetBrains-verified snapshot of upstream GitHub agent skills, collected into a flat local directory layout for easier discovery and reuse. The repository holds 129 skills sourced from 15 upstream repositories, with 88 of them indexed on skills.sh.

The catalog is weighted toward Kotlin and Spring backend work. Most of the top-installed skills come from the Kotlin org's kotlin-backend-agent-skills repo and cover Gradle builds, code review, transaction boundaries, schema migrations, Spring Security and serialization. JetBrains' own Rider-oriented skills, such as debugging-code, sit alongside web, Vue, Google Workspace, OpenAI and Anthropic skills. Every SKILL.md keeps an exact `metadata.source` link to its original upstream skill path, so the provenance of each listing is explicit.

Security is a first-class concern: CI runs Cisco's skill-scanner on push and pull request, and a manual dispatch triggers a full-repo audit that uploads the report artifact.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add jetbrains/skills
```

The repository is also structured for direct use: each skill sits in its own top-level directory at the repo root, so any SKILL.md-capable agent can read the skill layer in place. To run the repo's own security scanner locally:

```bash
./.scripts/run-skill-scanner.sh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gradle-kotlin-dsl-doctor | 90 | Repair Kotlin and Spring Gradle builds with minimal, compatible changes to build scripts, plugins and dependency management. |
| spring-kotlin-code-review | 87 | Review Kotlin plus Spring changes for regressions, transaction and proxy bugs, serialization mistakes and missing tests. |
| frontend-design | 86 | Create distinctive, production-grade web interfaces, components and landing pages without generic AI aesthetics. |
| transaction-consistency-designer | 68 | Design safe transaction boundaries, rollback behavior and idempotency for Kotlin plus Spring workflows. |
| schema-migration-planner | 68 | Plan zero-downtime database schema evolution with Flyway, Liquibase or equivalent tooling. |
| spring-security-configurator-auditor | 66 | Design and audit Spring Security config, filter chains, JWT or OAuth2 resource servers and method security. |
| dependency-conflict-resolver | 66 | Diagnose Gradle and Spring classpath conflicts, version drift and binary incompatibilities in Kotlin apps. |
| performance-concurrency-advisor | 65 | Improve performance and concurrency in Kotlin plus Spring services from real metrics, traces and SQL evidence. |
| kotlin-idiomatic-refactorer-spring-aware | 65 | Refactor Kotlin toward idiomatic design without breaking Spring proxies, Jackson, JPA or public contracts. |
| test-suite-builder | 64 | Generate layered Kotlin plus Spring tests across unit, slice and integration levels with correct MockK idioms. |
| kotlin-spring-proxy-compatibility | 64 | Diagnose and prevent Kotlin plus Spring proxy failures around @Transactional, @Cacheable and method security. |
| debugging-code | 61 | Debugger-driven runtime root-cause analysis in Rider-supported .NET, C#, Unity and Unreal projects. |
| integration-resilience-engineer | 59 | Design resilient HTTP, messaging and scheduled integrations with timeouts, retries and idempotency. |
| stacktrace-log-triage | 58 | Diagnose Kotlin plus Spring failures from stack traces and logs, separating root cause from wrapper exceptions. |
| project-context-ingestion | 58 | Inspect a Kotlin plus Spring repo before changes to map modules, versions and architectural boundaries. |
| ci-cd-containerization-advisor | 58 | Design reproducible build, image and deployment pipelines for Kotlin plus Spring services. |

The remaining 72 indexed listings range from 35 to 57 installs.

## Why This Matters for Hermes Agents

Kotlin and Spring are where generic AI output fails most visibly: a naive patch can break a transaction boundary, trip a proxy, drift from the Spring Boot BOM, or silently change JSON serialization. This catalog packages that domain knowledge into focused skills, each with an explicit trigger and a tight scope.

The layout is the real asset. Every skill is a self-contained directory with its own SKILL.md, and the repo carries a `metadata.source` pointer per skill, so you can trace any listing back to its upstream publisher instead of trusting a repacked blob. For a builder wiring these into an agent, that provenance and the per-skill directory layout make selective installation straightforward.

The security posture also stands out: the repo runs Cisco's skill-scanner in CI and blocks changed-skill error-level findings, which is a stronger default than most skill aggregators ship.

## Usage

| You say | What happens |
|---|---|
| "My Kotlin build fails with a dependency conflict" | Uses dependency-conflict-resolver and gradle-kotlin-dsl-doctor to pin down the conflicting version and propose a safe patch. |
| "Review this Spring PR for real bugs" | Runs spring-kotlin-code-review to flag transaction, proxy and serialization risks beyond style. |
| "Add OAuth2 to this Spring service" | Uses spring-security-configurator-auditor to design the filter chain and resource server setup. |
| "Why does @Transactional do nothing here?" | Uses kotlin-spring-proxy-compatibility to diagnose the proxy or self-invocation issue. |
| "Plan a schema change without downtime" | Uses schema-migration-planner to lay out a backward-compatible Flyway migration. |
| "What does this repo even do before I change it?" | Runs project-context-ingestion to map modules, versions and boundaries first. |
| "Debug a runtime crash in this Rider C# project" | Uses debugging-code for breakpoint-driven root-cause analysis. |

## Verification

Confirm a sample SKILL.md exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/JetBrains/skills/main/gradle-kotlin-dsl-doctor/SKILL.md | head -12
```

Each SKILL.md carries a `metadata.source` field pointing to the original upstream skill path; spot-check that field on any listing you plan to rely on.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gradle-kotlin-dsl-doctor | Pass | Pass | Pass |
| spring-kotlin-code-review | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| transaction-consistency-designer | Pass | Pass | Pass |
| schema-migration-planner | Pass | Pass | Pass |
| spring-security-configurator-auditor | Pass | Pass | Pass |
| dependency-conflict-resolver | Pass | Pass | Pass |
| performance-concurrency-advisor | Pass | Pass | Pass |
| kotlin-idiomatic-refactorer-spring-aware | Pass | Pass | Pass |
| test-suite-builder | Pass | Pass | Pass |
| kotlin-spring-proxy-compatibility | Pass | Pass | Pass |
| debugging-code | Pass | Pass | Pass |
| integration-resilience-engineer | Pass | Pass | Pass |
| stacktrace-log-triage | Pass | Pass | Pass |
| project-context-ingestion | Pass | Pass | Pass |
| ci-cd-containerization-advisor | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Pass |
| jackson-kotlin-serialization-specialist | Pass | Pass | Pass |
| domain-decomposition-api-design-advisor | Pass | Pass | Pass |
| spring-mvc-webflux-api-builder | Pass | Pass | Pass |

The sample covers 20 of 88 indexed listings, and every sampled skill passes all three scanners with no Warn or Fail results. The remaining 68 listings carry no skills.sh verdicts in this snapshot, so treat them as unreviewed until you check their security pages.

## Limitations

- Snapshot data, verified 2026-12-22: 4,194 combined installs across 88 indexed listings; 411 GitHub stars; no LICENSE file; last pushed 2026-10-21. Counts drift over time.
- The repository has no LICENSE file at the root, so treat it as unlicensed rather than assuming a permissive default.
- Only 20 of 88 indexed listings were sampled by the skills.sh scanners; the other 68 have no verdicts here.
- The catalog repackages skills from 15 upstream repositories under one flat layout; each skill keeps its own origin and license via `metadata.source`.
- The README frames the skills as demonstration patterns, and agent behavior may differ from JetBrains IDE capabilities.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Rust Skills - Rust Engineering Skills Setup Guide](/hermes/skills/catalog/full-stack-skills-rust-skills-setup)
- [Oakoss Agent Skills - Curated Web Dev Skills Setup](/hermes/skills/catalog/oakoss-agent-skills-setup)
- [React Native Update Skill - OTA Update Integration Setup](/hermes/skills/catalog/react-native-update-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Follow the `metadata.source` link in any SKILL.md before relying on it; it is the authoritative pointer to the original upstream skill.
- Install only the Kotlin and Spring skills you need rather than the whole flat catalog, since many listings target unrelated stacks.
- Run `./.scripts/run-skill-scanner.sh` locally to reproduce the repo's own security scan on your checkout.
- For Spring work, pair project-context-ingestion with a domain skill so advice stays compatible with the actual project versions.
- Watch the no-LICENSE caveat if you plan to redistribute any skill content.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
