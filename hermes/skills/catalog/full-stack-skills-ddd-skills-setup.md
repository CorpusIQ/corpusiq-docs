---
title: "Full Stack DDD Skills - Domain-Driven Design Suite Setup"
description: "full-stack-skills/ddd-skills: 3.3K combined installs across 25 listings; Domain-Driven Design architecture skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/full-stack-skills-ddd-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "domain-driven design", "architecture", "microservices"]
---

# Full Stack DDD Skills - Setup Guide

**Source:** [full-stack-skills/ddd-skills](https://www.skills.sh/full-stack-skills/ddd-skills) via skills.sh - 3.3K combined installs across 25 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 23 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-15, sixteen skills under `skills/` each with SKILL.md, `examples/` and `references/`, four openspec skills under `.agents/skills/` (mirrored in `.kimi-code/skills/` and `.zcode/skills/`) and a `.claude-plugin/plugin.json` (418 files).
**Category:** Software architecture / Domain-Driven Design
**Quality Tier:** 🟠 Orange. 20 of 25 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

ddd-skills is a curated collection of Agent Skills for Domain-Driven Design, maintained as part of the Full Stack Skills ecosystem by PartMe.AI. It covers the architecture family around DDD: COLA, microservices, hexagonal, clean, layered, onion and CQRS, plus the surrounding workflow skills for domain modeling, event storming, code review, testing and DevOps integration. Each skill is a self-contained SKILL.md file that agents load on demand.

The suite is designed as a decision and reference stack, not a single opinion. ddd-architecture-selector picks among five architectures with a decision matrix, ddd-domain-designer and ddd-event-storming drive strategic and tactical modeling, and the per-architecture skills carry full Java/Spring Boot implementation steps with examples. The README documents 16 skills, while the skills.sh index carries 25 listings once the openspec workflow skills and the five ddd4j convention skills are counted.

## Installation

```bash
npx skills add full-stack-skills/ddd-skills
```

Or install specific skills:

```bash
npx skills add full-stack-skills/ddd-skills --skill <skill-name>
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ddd-domain-designer | 196 | Domain-driven design workflow: 6-step domain modeling, aggregate design rules, bounded contexts and entity/value-object patterns. |
| ddd-code-reviewer | 183 | DDD code review and anti-pattern detection: anemia models, layer compliance, aggregate design and ArchUnit validation. |
| ddd-event-storming | 181 | Event Storming workshop facilitation: 6-step collaborative domain exploration with sticky-note conventions and templates. |
| ddd-api-designer | 174 | API design from the domain model: CQRS separation, REST endpoints, the data object conversion chain, OpenAPI and BFF patterns. |
| ddd-architecture-doc | 173 | Architecture documentation: C4 diagrams, ADRs, domain model docs and API docs for teams. |
| ddd-testing-strategist | 172 | DDD testing strategy: aggregate root tests, repository mocks, adapter E2E and test-driven domain design. |
| ddd-architecture-evaluator | 172 | Architecture evaluation: DDD maturity scoring, fitness assessment, technical debt and evolution roadmaps. |
| ddd-architecture-clean | 171 | Clean Architecture guidance: entities, use cases, interface adapters and frameworks layers with dependency rules. |
| ddd-architecture-layered | 169 | DDD layered architecture: interface, application, domain and infrastructure layers with ArchUnit validation. |
| ddd-architecture-hexagonal | 169 | Hexagonal architecture: ports and adapters, domain core and dependency injection. |
| ddd-architecture-selector | 168 | Architecture selection: decision matrix and team-size mapping across layered, onion, hexagonal, clean and COLA. |
| ddd-cqrs-architecture | 167 | CQRS: L1/L2/L3 levels, event sourcing, idempotency and the domain event lifecycle. |
| ddd-architecture-cola | 166 | COLA architecture: adapter, application, domain and infrastructure layers with ArchUnit validation and scaffolding. |
| ddd-architecture-awesome | 166 | DDD concepts reference: strategic and tactical design, the complexity ladder and pattern boundaries. |
| ddd-devops-integration | 161 | DevOps for DDD: ArchUnit CI pipelines, multi-module builds and Docker/K8s deployment. |
| ddd-architecture-onion | 159 | Onion architecture: domain-centric layered isolation with dependency inversion. |

The remaining 9 indexed listings range from 52 to 83 installs.

## Why This Matters for Hermes Agents

Architecture choices are hard to reverse, and DDD carries a lot of vocabulary that an agent can get subtly wrong: bounded contexts, aggregates, ports and adapters, CQRS read/write separation. These skills give an agent that vocabulary as on-demand reference material, each skill carrying its own examples and reference files, so a codebase can be modeled and reviewed against the actual patterns instead of the model's memory.

The suite's real value is that the skills cross-reference each other. The selector chooses the architecture, the domain designer models it, the testing strategist says how to test it, the code reviewer checks compliance, and the DevOps skill wires ArchUnit into CI. That is a coherent pipeline an agent can walk a project through end to end.

The per-architecture skills are implementation-complete: full Java/Spring Boot steps, ArchUnit rules, and multi-module Maven/Gradle scaffolding, so an agent can go from a decision to generated project structure without inventing the layout.

## Usage

| You say | What happens |
|---|---|
| "Which DDD architecture should this service use?" | ddd-architecture-selector maps team size and domain type to a choice and suggests a CQRS level. |
| "Model the billing domain" | ddd-domain-designer runs the 6-step process and produces aggregates, bounded contexts and a domain event catalog. |
| "Run an event storming workshop for our ordering flow" | ddd-event-storming supplies the 6-step process, sticky-note color conventions and output templates. |
| "Review this code for DDD anti-patterns" | ddd-code-reviewer scores the model across 5 dimensions and validates layers with ArchUnit. |
| "Design the REST API from the domain model" | ddd-api-designer applies CQRS separation and produces OpenAPI with the data object conversion chain. |
| "Document the architecture for the team" | ddd-architecture-doc generates C4 diagrams and ADRs. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/full-stack-skills/ddd-skills/main/skills/ddd-domain-designer/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/full-stack-skills/ddd-skills/main/.agents/skills/openspec-propose/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ddd-domain-designer | Pass | Pass | Pass |
| ddd-code-reviewer | Pass | Pass | Pass |
| ddd-event-storming | Pass | Pass | Pass |
| ddd-api-designer | Pass | Pass | Pass |
| ddd-architecture-doc | Pass | Pass | Pass |
| ddd-testing-strategist | Pass | Pass | Pass |
| ddd-architecture-evaluator | Pass | Pass | Pass |
| ddd-architecture-clean | Pass | Pass | Pass |
| ddd-architecture-layered | Pass | Pass | Pass |
| ddd-architecture-hexagonal | Pass | Pass | Pass |
| ddd-architecture-selector | Pass | Pass | Pass |
| ddd-cqrs-architecture | Pass | Pass | Pass |
| ddd-architecture-cola | Pass | Warn | Pass |
| ddd-architecture-awesome | Pass | Pass | Pass |
| ddd-devops-integration | Pass | Warn | Pass |
| ddd-architecture-onion | Pass | Pass | Pass |
| openspec-explore | Pass | Pass | Pass |
| openspec-archive-change | Pass | Pass | Pass |
| openspec-apply-change | Pass | Pass | Pass |
| openspec-propose | Fail | Pass | Pass |

The sample covers 20 of 25 indexed listings. Two listings carry a Socket Warn (ddd-architecture-cola and ddd-devops-integration) and openspec-propose carries a Gen Agent Trust Hub Fail; the other 17 sampled listings are clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-18: 3,336 combined installs across 25 indexed listings; 23 GitHub stars; Apache-2.0 license; last pushed 2026-12-15. Counts drift over time.
- The five ddd4j listings (ddd4j-mybatis, ddd4j-validation, ddd4j-satoken, ddd4j-jackson, ddd4j-core) carry install counts but have no counterpart in the current skills tree.
- The README documents 16 skills; the index carries 25 listings once the four openspec skills and the five ddd4j convention skills are counted.
- The four openspec skills are mirrored across `.agents/skills/`, `.kimi-code/skills/` and `.zcode/skills/`, plus a `.zcode/commands/` command set.
- The security sample covers 20 of 25 listings; openspec-propose carries a Gen Agent Trust Hub Fail, so review that skill before use.

## Related

- [Patterns.dev Skills - UI and Rendering Patterns Setup](/hermes/skills/catalog/patterns-dev-skills-setup)
- [Robust Skills - Architecture and Platform Suite](/hermes/skills/catalog/robust-skills-setup)
- [Docker Agent Skills - Container Workflow Suite](/hermes/skills/catalog/docker-agent-skills-setup)
- [Flutter BLoC Clean Architecture - App Architecture Setup](/hermes/skills/catalog/abdelhakrazi-flutter-bloc-clean-architecture-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with ddd-architecture-selector before any implementation; it maps team size and domain classification to the right architecture and CQRS level.
- Pair ddd-domain-designer with ddd-event-storming: storm first, then model, then map the code with the domain designer's code mapping steps.
- Use the ddd4j convention skills through the COLA or layered scaffold scripts rather than hand-laying a DDD project structure.
- Wire ddd-devops-integration's ArchUnit rules into CI so architecture drift fails the build instead of the review.
- Read the per-skill references/ files, not just SKILL.md; the decision matrices and deep dives live there.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
