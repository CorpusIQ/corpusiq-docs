---
title: "Evlog Skills - Structured Logging Review for Agents"
description: "evloghq/evlog: 1.9K combined installs across 4 indexed listings; skills for reviewing logging patterns, analyzing logs, and building audit trails."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/evloghq-evlog-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "logging", "observability", "structured logging"]
---

# Evlog Skills - Setup Guide

**Source:** [evloghq/evlog](https://www.skills.sh/evloghq/evlog) via skills.sh - 1.9K combined installs across 4 indexed listings; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [evloghq/evlog](https://github.com/evloghq/evlog), 1,964 stars, MIT license, branch main, last pushed 2026-12-08, not archived. Three end-user skills live under skills/<name>/SKILL.md (review-logging-patterns, analyze-logs, build-audit-logs); create-evlog-map-rule is a contributor skill under .agents/skills/create-map-rule/SKILL.md. The root README redirects to packages/evlog/README.md.

**Category:** Structured logging and observability skills for the evlog TypeScript logging library.

**Quality Tier:** 🟠 Orange. 10 Pass, 1 Warn, 1 Fail across 4 sampled skills; analyze-logs carries a Snyk Fail and review-logging-patterns carries a Snyk Warn.

evloghq/evlog is the repository behind evlog, a TypeScript logging library built around one wide structured event per operation, structured errors with why and fix fields, and typed fields. Its skills teach agents to review logging patterns, analyze structured NDJSON logs, and build tamper-aware audit trails.

Three of the four indexed listings are end-user skills under skills/; the fourth, create-evlog-map-rule, is a contributor skill for extending the evlog map scanner and is marked internal in its frontmatter. The library itself installs via npm, and the skills install through the evlog docs site or the evlog CLI.

## Installation

Install the evlog library and generate its config:

```bash
npm install evlog
npx evlog init
```

Install the agent skills with the skills CLI (the evlog docs use the site as the source):

```bash
npx skills add https://www.evlog.dev
```

`npx evlog agents` runs the same install and additionally writes evlog conventions into your AGENTS.md:

```bash
npx evlog agents
```

Pass `--local` to install into the project instead of the global `~/.agents/skills` directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| review-logging-patterns | 1,051 | Review code for logging anti-patterns and guide evlog adoption; optionally drive the evlog CLI (init, agents, map, --baseline). |
| analyze-logs | 549 | Analyze application logs from the .evlog/logs/ directory to debug errors, slow requests, and request patterns. |
| build-audit-logs | 321 | Build or review tamper-aware audit trails with evlog pipelines, typed actions, denials, and retention. |

The remaining 1 indexed listing is create-evlog-map-rule (12 installs), a contributor skill for adding a rule or framework adapter to the evlog map scanner.

## Why This Matters for Hermes Agents

When an agent debugs production, it is often grepping scattered console.log lines for one signal. evlog's skills encode the opposite model: one wide event per operation, errors that carry why and fix, and structured NDJSON that is trivial to parse and reason about. review-logging-patterns turns an agent into an adoption guide that can name the anti-patterns in existing code and recommend the migration path, and analyze-logs lets it read the resulting .evlog/logs/ output directly.

The suite pairs especially well with the evlog CLI: `evlog map` scores entry-point logging coverage and `--baseline` gates regressions in CI, so an agent can move from advise to measure. For builders, the skills are a worked example of a vendor shipping procedural knowledge alongside a library, with the create-evlog-map-rule skill showing how the scanner itself is extended.

## Usage

| You say | What happens |
|---|---|
| Review this codebase for logging problems | review-logging-patterns flags scattered logging, missing context, and unhelpful errors, then suggests evlog adoption. |
| Debug the errors in my logs | analyze-logs reads structured NDJSON wide events from .evlog/logs/ and explains errors and failure patterns. |
| Build an audit trail for this API | build-audit-logs designs and wires tamper-aware audit trails with typed actions and denials. |
| Score my logging coverage | review-logging-patterns guides evlog map, which scores every entry point and lists fixes first. |
| Set up evlog in my Nuxt app | The skill walks the zero-config Nuxt module and useLogger usage in API routes. |
| Extend evlog map with a new rule | create-evlog-map-rule (contributor) walks adding a rule or framework adapter to the scanner. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/evloghq/evlog/main/skills/review-logging-patterns/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/evloghq/evlog/main/skills/analyze-logs/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/evloghq/evlog
```

The review-logging-patterns SKILL.md, the analyze-logs SKILL.md, and the skills.sh source page all resolve (all three paths return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| review-logging-patterns | Pass | Pass | Warn |
| analyze-logs | Pass | Pass | Fail |
| build-audit-logs | Pass | Pass | Pass |
| create-evlog-map-rule | Pass | Pass | Pass |

analyze-logs carries a Snyk Fail and review-logging-patterns carries a Snyk Warn; the other two sampled listings are clean.

## Limitations

- Snapshot data, verified December 8, 2026: 1,933 combined installs across 4 indexed listings; 1,964 GitHub stars; MIT license; last pushed 2026-12-08. Counts drift over time.
- The skills assume the evlog library is in use or being adopted; review-logging-patterns and analyze-logs are evlog-specific rather than general logging guidance.
- create-evlog-map-rule is marked internal in its frontmatter and targets contributors extending the evlog map scanner, not end users.
- The root README is a redirect stub to packages/evlog/README.md; install and library documentation live there and under apps/docs.
- Security verdicts are sampled on 4 of 4 listings; analyze-logs carries a Snyk Fail that is worth re-checking before production use.

## Related

- [OpenTelemetry Agent Skills - Instrumentation and SDK Setup](/hermes/skills/catalog/ollygarden-opentelemetry-agent-skills-setup)
- [SigNoz Agent Skills - Dashboards, Queries, Alerts](/hermes/skills/catalog/signoz-agent-skills-setup)
- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx evlog agents` instead of the bare skills install when you want the conventions written into AGENTS.md.
- Ask the agent to try `npx evlog map --no-write` first on Nuxt, Nitro, Next.js, Hono, Express, and Fastify projects; it scores entry points before a review.
- Prefer wide events and structured errors with why and fix fields when adopting evlog, rather than porting console.log calls one-for-one.
- Use `--local` to keep the skills in the project tree with `skills-lock.json` beside them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
