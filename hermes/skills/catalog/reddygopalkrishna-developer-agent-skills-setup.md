---
title: "Developer Agent Skills - 61-Skill Engineering Setup"
description: "reddygopalkrishna/developer-agent-skills: 1.9K combined installs across 61 listings; developer skills from frontend to AI engineering."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/reddygopalkrishna-developer-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "security", "databases"]
---

# Developer Agent Skills - Setup Guide

**Source:** [reddygopalkrishna/developer-agent-skills](https://www.skills.sh/reddygopalkrishna/developer-agent-skills) via skills.sh - 1.9K combined installs across 61 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 12 stars, MIT license, `main` branch, last pushed 2026-11-04, 61 skills under `skills/<name>/SKILL.md` with a `references/` folder per skill (136 files).
**Category:** Software engineering / developer workflow
**Quality Tier:** 🟢 Green. 20 of 61 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

Developer Agent Skills is a 61-skill suite that spans frontend, backend, databases, DevOps, security, architecture and AI engineering. Every skill is plain Markdown with concrete commands, decision tables and thresholds drawn from standards such as WCAG 2.2, RFC 9457, Core Web Vitals and OpenTelemetry.

The suite is explicitly portable: it targets Claude Code, Cursor, Codex, Copilot, Gemini CLI and Antigravity using only the open Agent Skills format, with no agent-specific tool names, no scripts, no install hooks and no network calls. CI runs a validation script on every push.

## Installation

```bash
npx skills add reddygopalkrishna/developer-agent-skills
```

Useful options:

```bash
npx skills add reddygopalkrishna/developer-agent-skills --list
npx skills add reddygopalkrishna/developer-agent-skills --skill database-migrations --skill code-review-changes
npx skills add reddygopalkrishna/developer-agent-skills -g
```

The repo is also a Claude Code plugin marketplace, split into nine plugin bundles (engineering-core, architecture, frontend, backend, security, data, devops-cloud, ai-engineering, meta):

```text
/plugin marketplace add reddygopalkrishna/developer-agent-skills
/plugin install engineering-core@developer-agent-skills
```

For a manual copy, clone the repo and copy skill folders into `.agents/skills/` (or `.claude/skills/` for Claude Code).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| security-audit | 43 | Audit code for OWASP Top 10 issues and write secure code with language-specific checks. |
| verify-before-done | 41 | Run build, typecheck, lint and tests (plus a browser check) before calling work done. |
| database-schema-design | 41 | Design relational and document schemas: keys, constraints, multi-tenancy, NoSQL modeling. |
| database-migrations | 40 | Plan and write zero-downtime schema migrations (expand/contract, safe indexes, rollback). |
| system-design | 39 | Design systems from requirements to a reviewed architecture with an explicit tradeoff table. |
| api-design | 39 | Design and review HTTP/REST APIs: naming, status codes, pagination, idempotency keys. |
| threat-modeling | 38 | Build threat models: data flow diagrams, STRIDE analysis, ranked mitigations. |
| background-jobs | 37 | Design and review jobs, queues and workers: idempotency, retries, dead-letter queues. |
| web-performance | 36 | Measure and improve Core Web Vitals (LCP, INP, CLS) with field and lab data. |
| sql-optimization | 36 | Diagnose and fix slow SQL with query plans, index design and N+1 fixes. |
| observability | 36 | Instrument services: structured logs, metrics, OpenTelemetry tracing, SLO alerts. |
| unit-testing | 35 | Write and update unit tests in the project's framework, run with coverage. |
| typescript-patterns | 35 | Write type-safe TypeScript: narrowing, unions, branded types, runtime validation. |
| test-strategy | 35 | Decide what to test and at which level; fix flaky tests. |
| resilience-patterns | 35 | Make services survive failing dependencies: timeouts, retries, circuit breakers, outbox. |
| frontend-security | 35 | Harden browser code against XSS, CSRF, token theft and supply-chain attacks. |

The remaining 45 indexed listings range from 26 to 34 installs.

## Why This Matters for Hermes Agents

This suite is a reference for how to write skills that are concrete rather than generic: each one grounds itself in a standard (WCAG 2.2, RFC 9457, Core Web Vitals, OpenTelemetry) and gives real commands, decision tables and a clear "done when" criterion. That standard-first approach is exactly what separates a durable engineering skill from a vague prompt.

The security cluster is the strongest part: security-audit, threat-modeling and auth-implementation form a complete review loop, and the suite's "safe by default" rule makes the agent stop and ask before touching data, git history, infrastructure or production. The AI engineering cluster (building-agents, rag-systems, llm-evals, mcp-servers) is a useful checklist for anyone building the kind of agent skills this catalog itself ships.

Because the skills use only portable fields with no agent-specific tool names, the whole suite loads cleanly into any SKILL.md-capable host, including Hermes.

## Usage

| You say | What happens |
|---|---|
| "Design the REST endpoints for orders" | Loads api-design for resource naming, status codes and pagination. |
| "Run a security audit on this code" | Loads security-audit and checks the OWASP Top 10 categories. |
| "Add a non-null region column to the orders table" | Loads database-migrations for a zero-downtime change. |
| "This test fails randomly in CI" | Loads test-strategy to classify and fix the flake. |
| "Make this page accessible for keyboard users" | Loads web-accessibility for WCAG 2.2 AA guidance. |
| "Use verify-before-done before you tell me it's finished" | Runs build, typecheck, lint and tests before reporting done. |
| "Threat model this new payment flow" | Loads threat-modeling for a STRIDE pass and ranked mitigations. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/reddygopalkrishna/developer-agent-skills/main/skills/api-design/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/reddygopalkrishna/developer-agent-skills/main/skills/security-audit/SKILL.md | head -12
```

After installing, list the suite with `npx skills add reddygopalkrishna/developer-agent-skills --list` and confirm the skills land in your agent's skills directory (`.agents/skills/` for most hosts, `.claude/skills/` for Claude Code).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| security-audit | Pass | Pass | Pass |
| verify-before-done | Pass | Pass | Pass |
| database-schema-design | Pass | Pass | Pass |
| database-migrations | Pass | Pass | Pass |
| system-design | Pass | Pass | Pass |
| api-design | Pass | Pass | Pass |
| threat-modeling | Pass | Pass | Pass |
| background-jobs | Pass | Pass | Pass |
| web-performance | Pass | Pass | Pass |
| sql-optimization | Pass | Pass | Pass |
| observability | Pass | Pass | Pass |
| unit-testing | Pass | Pass | Pass |
| typescript-patterns | Pass | Pass | Pass |
| test-strategy | Pass | Pass | Pass |
| resilience-patterns | Pass | Pass | Pass |
| frontend-security | Pass | Pass | Pass |
| root-cause-debugging | Pass | Pass | Pass |
| design-systems | Pass | Pass | Pass |
| auth-implementation | Pass | Pass | Pass |
| web-accessibility | Pass | Pass | Pass |

The sample covers 20 of 61 indexed listings, all of which pass all three scanners (60 Pass, 0 Warn, 0 Fail). The skills are plain Markdown with no scripts or install hooks, which is consistent with the clean verdicts.

## Limitations

- Snapshot data, verified 2026-12-21: 1,940 combined installs across 61 indexed listings; 12 GitHub stars; MIT license; last pushed 2026-11-04. Counts drift over time.
- The 61 listings outrun the README's category tables in places; the skills in the tail are still documented under skills/<name>/SKILL.md.
- Skills are instructions only, so they rely on your agent and toolchain to actually run commands; there are no bundled scripts.
- The nine Claude plugin bundles are a convenience layer; the underlying skills remain portable across all hosts.
- The repository is a single maintainer's project with 12 stars, so treat it as a solid reference rather than a widely audited standard.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [dotnet-agent-kit - .NET 10 and C# 14 Agent Skills](/hermes/skills/catalog/dotnet-agent-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install per-category bundles via the Claude plugin rather than all 61 skills at once; skills load only when a task matches, but 61 skills still add standing context.
- Use verify-before-done as a final gate on any coding task; it names the build, typecheck, lint and test commands and reads their output.
- Pair security-audit with threat-modeling for design reviews and with frontend-security for browser code.
- The `-g` flag installs globally for all projects; use it for the engineering-core skills you want everywhere.
- Read a skill's references/ folder when a task gets deep; the detailed checklists (review-checklist, tsconfig, estimation) live there.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
