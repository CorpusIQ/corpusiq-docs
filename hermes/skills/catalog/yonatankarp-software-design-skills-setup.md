---
title: "Software Design Skills - DDD, GoF and TDD Setup"
description: "yonatankarp/software-design-skills: 4.2K combined installs across 70 listings; DDD, GoF patterns, architecture, TDD and Kotlin idioms for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yonatankarp-software-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "domain-driven design", "design patterns", "software architecture", "tdd", "kotlin"]
---

# Software Design Skills - Setup Guide

**Source:** [yonatankarp/software-design-skills](https://www.skills.sh/yonatankarp/software-design-skills) via skills.sh - 4.2K combined installs across 70 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-05-19, skills at `plugins/<plugin>/skills/<name>/SKILL.md` across nine plugins (96 files).
**Category:** Software design patterns and architecture (DDD, GoF, TDD, Kotlin)
**Quality Tier:** 🟢 Green. 20 of 70 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

software-design-skills is an open-source Claude Code skill marketplace that packages software design knowledge as language-agnostic skill units, grouped into plugins by topic. The plugins span Domain-Driven Design (ddd-core plus a Kotlin adapter), Gang-of-Four design patterns (design-patterns-core plus a Kotlin adapter), Kotlin-specific patterns, architecture patterns, and TDD patterns.

Each plugin groups mode skills (entry points such as ddd-design, ddd-review, ddd-refactor, ddd-implement, gof-identify and tdd-identify) with pattern primitives that hold one concept each. Language adapter plugins translate pattern decisions into idiomatic Kotlin without duplicating the core concepts, so ddd-core alone gives language-agnostic guidance and ddd-kotlin adds Kotlin scaffolding.

## Installation

Two documented paths. Via the Claude Code plugin marketplace (canonical):

```bash
/plugin marketplace add yonatankarp/software-design-skills
/plugin install ddd-core@software-design-skills
/plugin install ddd-kotlin@software-design-skills
```

Via the community `skills` CLI, which recursively discovers SKILL.md files under `plugins/<plugin>/skills/`:

```bash
npx skills add yonatankarp/software-design-skills -l
npx skills add yonatankarp/software-design-skills --skill ddd-design -g
npx skills add yonatankarp/software-design-skills --skill ddd-aggregate gof-strategy ddd-bounded-context -g
npx skills add yonatankarp/software-design-skills/plugins/ddd-core --all -g
npx skills add yonatankarp/software-design-skills --all -g
```

A plugin path (for example `plugins/ddd-core`) installs only that plugin's skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ddd-event-storming | 88 | Running or designing an EventStorming workshop to map a domain as past-tense events. |
| ddd-refactor | 86 | Transforming existing code toward DDD: split god aggregates, extract value objects, add bounded contexts. |
| ddd-bounded-context | 86 | Drawing or auditing model boundaries and deciding where one context ends and another begins. |
| ddd-ubiquitous-language | 85 | Establishing or auditing a domain's shared vocabulary and naming. |
| ddd-entity | 85 | Modeling things whose identity matters beyond their attributes. |
| ddd-domain-event | 85 | Modeling significant business occurrences and coordinating work across aggregates. |
| ddd-design | 85 | Designing a new domain model from scratch (ubiquitous language, bounded contexts, aggregates). |
| ddd-context-mapping | 85 | Mapping relationships between bounded contexts (Shared Kernel, Anticorruption Layer and the other five patterns). |
| ddd-value-object | 84 | Modeling descriptive concepts with no identity (Money, Address, DateRange). |
| ddd-subdomain-classification | 84 | Classifying core vs supporting vs generic subdomains to decide where to invest effort. |
| ddd-review | 84 | PR-style audit of code against the DDD anti-pattern catalog. |
| ddd-repository | 84 | Designing how aggregates are persisted and retrieved (one repository per aggregate root). |
| ddd-factory | 84 | Introducing factories when aggregate construction has non-trivial business meaning. |
| ddd-domain-service | 84 | Placing logic that spans multiple aggregates in a stateless domain service. |
| ddd-deeper-insight | 84 | Deepening a working model with Evans Part III techniques (supple design, deeper insight). |
| ddd-anti-patterns | 84 | Identifying DDD smells (anemic model, god aggregate, leaky repository) and routing to fixes. |
| ddd-aggregate | 84 | Defining transactional consistency boundaries and entity reference rules. |

The remaining 53 indexed listings range from 3 to 83 installs.

## Why This Matters for Hermes Agents

Software design guidance is usually delivered as long-form books, which is hard for an agent to apply at the right moment. This marketplace cuts the concepts into skill-sized units: a mode skill recognizes intent ("review this for DDD smells") and routes to a pattern primitive, which states what the pattern is, when to apply it and when not to.

The composition model is the standout: primitives never commit to a language, and adapters translate decisions into idiomatic code. That separation lets one agent carry language-agnostic DDD and GoF knowledge while a Kotlin adapter handles the code, and it scales to future language adapters without re-authoring the concepts.

For Hermes agents the pattern generalizes beyond this repo: mode-entry-point plus pattern-primitive plus language-adapter is a clean way to structure any design knowledge base as skills.

## Usage

| You say | What happens |
|---|---|
| "Help me model a payments domain" | ddd-design walks through ubiquitous language, bounded contexts and aggregates, then routes to the pattern skills. |
| "Review this module for DDD smells" | ddd-review scans the code against the anti-pattern catalog and cites the relevant pattern skill. |
| "Refactor this god aggregate" | ddd-refactor sequences small steps and points at the target pattern. |
| "Which design pattern fits this problem?" | gof-identify walks the problem statement to a candidate GoF pattern or rules patterns out. |
| "Scaffold a Kotlin entity for this aggregate" | ddd-implement delegates code generation to ddd-kotlin-idioms. |
| "Which TDD technique gets me unstuck here?" | tdd-identify matches the stuck moment to a TDD process pattern. |
| "Run an EventStorming session for this feature" | ddd-event-storming lays out the workshop format for mapping the domain as events. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yonatankarp/software-design-skills/main/plugins/ddd-core/skills/ddd-design/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/yonatankarp/software-design-skills/main/plugins/design-patterns-core/skills/gof-strategy/SKILL.md | head -12
```

After installing, browse with `npx skills add yonatankarp/software-design-skills -l` to list every skill the CLI discovered.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ddd-event-storming | Pass | Pass | Pass |
| ddd-refactor | Pass | Pass | Pass |
| ddd-bounded-context | Pass | Pass | Pass |
| ddd-ubiquitous-language | Pass | Pass | Pass |
| ddd-entity | Pass | Pass | Pass |
| ddd-domain-event | Pass | Pass | Pass |
| ddd-design | Pass | Pass | Pass |
| ddd-context-mapping | Pass | Pass | Pass |
| ddd-value-object | Pass | Pass | Pass |
| ddd-subdomain-classification | Pass | Pass | Pass |
| ddd-review | Pass | Pass | Pass |
| ddd-repository | Pass | Pass | Pass |
| ddd-factory | Pass | Pass | Pass |
| ddd-domain-service | Pass | Pass | Pass |
| ddd-deeper-insight | Pass | Pass | Pass |
| ddd-anti-patterns | Pass | Pass | Pass |
| ddd-aggregate | Pass | Pass | Pass |
| ddd-implement | Pass | Pass | Pass |
| gof-identify | Pass | Pass | Pass |
| gof-strategy | Pass | Pass | Pass |

The sample covers 20 of 70 indexed listings, with all 60 verdict cells reporting Pass across the Gen Agent Trust Hub, Socket and Snyk. The remaining 50 listings have no sampled verdicts in this snapshot. The skills are markdown knowledge units with no bundled executables or dependencies.

## Limitations

- Snapshot data, verified 2026-12-18: 4,216 combined installs across 70 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-05-19. Counts drift over time.
- The skills.sh security sample covers only 20 of 70 listings; the other 50 have no verdicts in this snapshot.
- The repo tree and README skill index cover more skills than the 70 indexed listings; for example arch-hexagonal and gof-singleton have SKILL.md files but no skills.sh listing.
- The README frames the repo as Claude Code skills; Hermes and other SKILL.md-capable agents can read the skill layer, but the plugin marketplace flow is a Claude Code convention.

## Related

- [Patterns.dev Skills - UI and Rendering Patterns Setup](/hermes/skills/catalog/patterns-dev-skills-setup)
- [Robust Skills - Architecture and Platform Suite](/hermes/skills/catalog/robust-skills-setup)
- [Paperthin - Agentic Design Patterns Toolkit Setup](/hermes/skills/catalog/paperthin-skills-setup)
- [Sergiodxa Agent Skills - Frontend Practice Setup](/hermes/skills/catalog/sergiodxa-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install ddd-core alone for language-agnostic guidance, and add ddd-kotlin only when you want Kotlin code.
- Use a plugin path as the source to install exactly one plugin's skills: `npx skills add yonatankarp/software-design-skills/plugins/ddd-core --all -g`.
- Let the mode skills (ddd-design, ddd-review, ddd-refactor, ddd-implement) route; do not fire pattern primitives in isolation.
- Run `scripts/validate.sh` locally before contributing a new skill, per the repo's CI.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
