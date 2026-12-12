---
title: "Langfuse Skills - Repository Maintenance Setup"
description: "Setup guide for langfuse/langfuse: 2.7K combined installs across 42 listings; repo-maintenance skills: backend, ClickHouse, Datadog and code review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/langfuse-langfuse-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "langfuse", "observability", "code review"]
---

# Langfuse Skills - Setup Guide

**Source:** [langfuse/langfuse](https://www.skills.sh/langfuse/langfuse) via skills.sh - 2.7K combined installs across 42 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 38,520 stars, NOASSERTION license, `main` branch, last pushed 2026-12-12. Skill directories live under `.agents/skills/<name>/` with a `SKILL.md` each, alongside `.agents/AGENTS.md` and `.agents/config.json`; several skills also carry `references/` and `scripts/`.

**Category:** Repository maintenance and internal engineering workflows

**Quality Tier:** 🟠 Orange - 2 Fail cells and 11 Warn cells across 20 sampled verdicts.

langfuse/langfuse is the repository for Langfuse, the open source AI engineering platform built on OpenTelemetry (AI Gateway, agent observability, evals, and prompt and skill management). The 42 listings indexed on skills.sh are not a public API SDK suite: they are the repo's own internal agent skills, stored under `.agents/skills/`, that Langfuse's engineers use to maintain the codebase - backend development guidelines, ClickHouse best practices, Turborepo and pnpm upgrades, Datadog debugging, code review, and day-to-day repo chores.

backend-dev-guidelines dominates the install count at 1,445 of the 2,678 combined installs; the next skill, add-model-price, sits at 106, and the remaining 40 listings trail off from 80 down to 2 installs each. GitHub reports a NOASSERTION license field while the repository README states the code is MIT licensed except for the `ee` folders.

## Installation

The skills live in the langfuse/langfuse repository under `.agents/skills/` and are indexed on skills.sh. Install all of them with the skills CLI:

```sh
npx skills add langfuse/langfuse --all
```

Install just the leading backend skill:

```sh
npx skills add langfuse/langfuse --skill backend-dev-guidelines
```

The repository README's "agentic installation" section points at a separate public skill repo, `langfuse/skills` (the Langfuse Agent Skill for instrumenting your own applications), rather than these internal maintenance skills; that command is `npx skills add langfuse/skills --skill "langfuse"`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| backend-dev-guidelines | 1,445 | Build or review Langfuse backend code: tRPC routers, public REST APIs, BullMQ processors, services, middleware, Prisma or ClickHouse access, OpenTelemetry, Zod, and backend tests. |
| add-model-price | 106 | Edit Langfuse model pricing: the default-model-prices.json constants, LLM types, pricing tiers, tokenizer IDs, and matchPattern regexes for OpenAI, Anthropic, Bedrock, Vertex, Azure, and Gemini. |

The remaining 40 indexed listings range from 2 to 80 installs.

## Why This Matters for Hermes Agents

This collection is a rare look at how a production AI-observability company runs its own agent-assisted engineering. backend-dev-guidelines encodes the conventions Langfuse's own engineers expect in every backend change, from tRPC routers and BullMQ processors to Prisma and ClickHouse access, so a coding agent can match the repo's patterns instead of approximating them. add-model-price turns a fiddly, error-prone chore (updating model pricing constants and matchPattern regexes) into a validated workflow with its own test scripts.

The smaller skills are what keep a large monorepo healthy: clickhouse-best-practices is a 28-rule checklist that must be cited before recommending any ClickHouse schema or query change, turborepo and pnpm-upgrade-package handle workspace tooling, and debug-issue-with-datadog pairs production telemetry with the codebase for root-cause work. For teams maintaining any large repository, the shape of this suite - one dominant convention skill plus a long tail of targeted maintenance helpers - is worth copying, even if the Langfuse-specific rules are not.

## Usage

| You say | What happens |
|---|---|
| "Review my backend PR against the guidelines" | backend-dev-guidelines checks tRPC routers, services, middleware, Prisma or ClickHouse access, and Zod usage. |
| "Add pricing for a new model" | add-model-price edits the pricing constants and matchPattern regexes with its validation scripts. |
| "Is this ClickHouse query safe?" | clickhouse-best-practices cites specific rules before recommending any schema or query change. |
| "Upgrade our workspace dependencies" | pnpm-upgrade-package checks release age and trust and applies scoped overrides and package manager pins. |
| "Debug this production error" | debug-issue-with-datadog combines Datadog telemetry with the repo to establish root cause. |
| "What changed in the changelog?" | changelog-writing drafts the changelog entry once a branch is ready to merge. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe the leading skill's SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/langfuse/langfuse/main/.agents/skills/backend-dev-guidelines/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| backend-dev-guidelines | Pass | Pass | Pass |
| add-model-price | Pass | Pass | Pass |
| skill-developer | Pass | Pass | Pass |
| frontend-browser-review | Pass | Pass | Warn |
| code-review | Pass | Pass | Warn |
| agent-setup-maintenance | Pass | Pass | Warn |
| changelog-writing | Pass | Pass | Warn |
| clickhouse-best-practices | Pass | Pass | Warn |
| turborepo | Pass | Pass | Pass |
| pnpm-upgrade-package | Pass | Pass | Fail |
| debug-issue-with-datadog | Pass | Pass | Warn |
| datadog-query-recipes | Pass | Pass | Warn |
| analyze-cloud-costs | Pass | Pass | Pass |
| frontend-large-feature-architecture | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Warn |
| linear-bug-triage | Pass | Pass | Warn |
| langfuse-codebase-navigator | Pass | Pass | Warn |
| weekly-production-review | Pass | Pass | Warn |
| seed-test-data | Pass | Pass | Fail |
| storybook | Pass | Pass | Pass |

The sample covers 20 of the 42 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 2,678 combined installs across 42 indexed listings; 38,520 GitHub stars; NOASSERTION; last pushed 2026-12-12. Counts drift over time.
- These are internal repository-maintenance skills, not a public API SDK suite; they are written for Langfuse's own codebase and carry its conventions.
- backend-dev-guidelines dominates the index at 1,445 of 2,678 combined installs, so aggregate install counts understate how few people use the rest.
- GitHub reports a NOASSERTION license field while the README states MIT licensing except for the `ee` folders; treat the exact terms per the LICENSE file.
- The repository README documents installing the separate `langfuse/skills` public skill repo, not these internal `.agents/skills` listings.
- Security verdicts sample 20 of 42 listings; pnpm-upgrade-package and seed-test-data carry Snyk Fail cells.

## Related

- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup)
- [VictoriaMetrics Skills - Observability and Query Setup](/hermes/skills/catalog/victoriametrics-skills-setup)
- [SigNoz Agent Skills - Dashboards, Queries, Alerts](/hermes/skills/catalog/signoz-agent-skills-setup)
- [Dash0 OpenTelemetry Skills - Setup Guide](/hermes/skills/catalog/dash0-otel-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--all` so the companion maintenance skills are available; `--skill backend-dev-guidelines` alone leaves out the ClickHouse, Turborepo and Datadog helpers.
- Load clickhouse-best-practices before touching any ClickHouse schema or query; it mandates citing specific rules.
- Use debug-issue-with-datadog together with datadog-query-recipes for root-cause work on production errors.
- Treat the Snyk Fail verdicts on pnpm-upgrade-package and seed-test-data as a prompt to re-check those skill pages on skills.sh before relying on them.
- Remember these skills encode Langfuse's own codebase conventions; adapt the patterns rather than applying the rules verbatim to a different stack.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
