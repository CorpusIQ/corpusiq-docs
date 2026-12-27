---
title: "Agent Rules Books - Programming Book Skills Setup"
description: "ciembor/agent-rules-books: 12.5K combined installs across 14 listings; AGENTS.md rules and skills from classic programming books for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ciembor-agent-rules-books-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "clean code", "refactoring", "domain-driven design", "software architecture"]
---

# Agent Rules Books - Setup Guide

**Source:** [ciembor/agent-rules-books](https://www.skills.sh/ciembor/agent-rules-books) via skills.sh - 12.5K combined installs across 14 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 3,579 stars, MIT license, `main` branch, last pushed 2026-09-10, one skill per top-level folder (`<skill>/SKILL.md` plus `full`, `mini` and `nano` rule set files), 215 files.
**Category:** Coding agent rules and skills distilled from software engineering books
**Quality Tier:** 🟢 Green. 14 of 14 sampled skills, 3 scanners each: 42 Pass, 0 Warn, 0 Fail.

ciembor/agent-rules-books is a MIT-licensed set of ready-to-use rule sets and skills for Codex, Cursor and Claude Code, distilled from classic software engineering books on refactoring, architecture, DDD and code quality. Each rule set ships in three tool-agnostic Markdown versions: `mini` (the recommended default for most tasks), `nano` (a compact fallback for tight context budgets) and `full` (the canonical source).

The repository also documents editor-specific setup for Codex, Claude Code and Cursor in USAGE.md, and publishes a validation experiment showing that listing the concrete `mini` rules beat merely naming a book: a ChatGPT review rated the mini-rules refactor roughly 74/100 against 46/100 for the branch that only mentioned the book. The result is an early qualitative signal, not a benchmark.

## Installation

Install all book skills with the open Agent Skills CLI, list them without installing, or install one by name:

```bash
npx skills add ciembor/agent-rules-books --all
npx skills add ciembor/agent-rules-books --list
npx skills add ciembor/agent-rules-books --skill refactoring
```

Every book directory contains a standard `SKILL.md` entrypoint. The skill loads the corresponding `mini` rule set by default and keeps the `full` file available as deeper reference. USAGE.md covers manual, scoped, always-on and editor-specific installation patterns.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| clean-code | 988 | Clean code rules for readability, naming, function design, responsibilities and testable everyday code. |
| refactoring | 977 | Safe step-by-step structure changes: small steps, tests and code smell detection kept separate from feature work. |
| a-philosophy-of-software-design | 936 | Ousterhout-inspired rules for reducing complexity, designing module boundaries and reviewing APIs and abstractions. |
| clean-architecture | 931 | Architecture rules that separate business policy from frameworks, databases, UI and infrastructure details. |
| release-it | 887 | Production-hardening rules: failures, overload, timeouts, retries, circuit breakers, bulkheads, backpressure and observability. |
| working-effectively-with-legacy-code | 878 | Feathers-inspired rules for changing hard-to-test code safely with characterization tests, seams, sprout and wrap methods. |
| code-complete | 876 | McConnell-inspired construction rules for routines, variables, classes, control flow, defensive code and tests. |
| the-pragmatic-programmer | 874 | Hunt and Thomas-inspired rules for engineering judgment, DRY knowledge, orthogonality, automation and adaptability. |
| refactoring-guru | 871 | Rules for diagnosing code smells, choosing refactoring techniques and stopping cleanup before uncontrolled redesign. |
| designing-data-intensive-applications | 870 | Kleppmann-inspired rules for reliability, scalability, consistency, replication, transactions, streams and schema evolution. |
| domain-driven-design-distilled | 863 | Lightweight DDD rules for bounded contexts, subdomains, context maps and tactical modeling without excess ceremony. |
| domain-driven-design | 851 | Evans-inspired DDD rules for modeling complex domains, bounded contexts, ubiquitous language and aggregates. |
| implementing-domain-driven-design | 846 | Implementation-focused DDD rules: aggregates, domain events, contexts, integrations and application architecture. |
| patterns-of-enterprise-application-architecture | 842 | Fowler-inspired rules for layers, service layers, transaction scripts, domain models, repositories, mappers and DTOs. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Book knowledge is only useful to an agent if it is expressed as concrete, task-scoped rules. This collection does exactly that: fourteen rule sets turn principles from Clean Code, Refactoring, DDD and related books into instructions an agent can apply while naming functions, designing module boundaries, or changing legacy code. A Hermes agent loads one book at a time when a workflow matches, instead of carrying the whole library in context.

The three-version split matters for builders who pay per token: `mini` is the recommended default, `nano` the compact fallback for tight budgets, and `full` the reference. The release matrix in the README gives exact line, rule and byte counts per version, so you can pick the size that fits a given context window. The validation experiment is also a useful signal: concrete rules beat naming the book, which argues for loading the rule set rather than just telling an agent to "follow Clean Code".

## Usage

| You say | What happens |
|---|---|
| "Refactor this function without changing behavior" | Loads refactoring and applies small, tested steps while keeping cleanup separate from feature work. |
| "Design the module boundaries for this service" | Loads a-philosophy-of-software-design and applies deep-module and information-hiding rules. |
| "Separate business policy from the database and UI" | Loads clean-architecture and applies the dependency rule. |
| "Model this complex domain" | Loads domain-driven-design and works from bounded contexts and ubiquitous language. |
| "Change this hard-to-test legacy code safely" | Loads working-effectively-with-legacy-code and uses characterization tests, seams and sprout methods. |
| "Make this service survive production outages" | Loads release-it and applies timeouts, retries, circuit breakers and backpressure. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ciembor/agent-rules-books/main/clean-code/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ciembor/agent-rules-books/main/refactoring/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| clean-code | Pass | Pass | Pass |
| refactoring | Pass | Pass | Pass |
| a-philosophy-of-software-design | Pass | Pass | Pass |
| clean-architecture | Pass | Pass | Pass |
| release-it | Pass | Pass | Pass |
| working-effectively-with-legacy-code | Pass | Pass | Pass |
| code-complete | Pass | Pass | Pass |
| the-pragmatic-programmer | Pass | Pass | Pass |
| refactoring-guru | Pass | Pass | Pass |
| designing-data-intensive-applications | Pass | Pass | Pass |
| domain-driven-design-distilled | Pass | Pass | Pass |
| domain-driven-design | Pass | Pass | Pass |
| implementing-domain-driven-design | Pass | Pass | Pass |
| patterns-of-enterprise-application-architecture | Pass | Pass | Pass |

All 14 indexed listings are sampled, and every scanner cell reads Pass: 42 Pass, 0 Warn and 0 Fail across the three scanners. No skill in this set carries a Warn or Fail verdict.

## Limitations

- Snapshot data, verified 2026-12-26: 12,490 combined installs across 14 indexed listings; 3,579 GitHub stars; MIT; last pushed 2026-09-10. Counts drift over time.
- Three listings (refactoring, release-it, implementing-domain-driven-design) ship no frontmatter description; their Use For cells are drawn from the README book summaries.
- The rules are inspired by the listed books, not official material from the authors or publishers, and are not a substitute for reading the books.
- Each rule set ships as `full`, `mini` and `nano` Markdown; `mini` is the recommended default for most task use.
- The validation experiment is an early qualitative signal (a ChatGPT rating of 74/100 vs 46/100), not a benchmark.

## Related

- [Software Design Skills - DDD, GoF and TDD Setup](/hermes/skills/catalog/yonatankarp-software-design-skills-setup)
- [Full Stack DDD Skills - Domain-Driven Design Suite Setup](/hermes/skills/catalog/full-stack-skills-ddd-skills-setup)
- [Asyraf Hussin Skills - Clean Code Suite](/hermes/skills/catalog/asyrafhussin-agent-skills-setup)
- [Paperthin - Agentic Design Patterns Toolkit Setup](/hermes/skills/catalog/paperthin-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; loading all 14 lengthens the skill list and some agents shorten long lists.
- Default to the `mini` rule set for everyday work and keep `full` as deeper reference material.
- Combine books deliberately; docs/COMPATIBILITY.md maps which book pairings work together.
- Use these as working agreements, not study notes or summaries of the books.
- Restart the coding harness after changing skills so it reloads their definitions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
