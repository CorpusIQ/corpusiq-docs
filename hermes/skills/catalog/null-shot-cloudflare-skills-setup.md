---
title: "Cloudflare Skills - Workers Platform Agent Skills Setup"
description: "null-shot/cloudflare-skills: 0.6K combined installs across 19 listings; Agent Skills for Workers, D1, R2, Queues and the Agents SDK."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/null-shot-cloudflare-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "cloudflare", "workers", "edge"]
---

# Cloudflare Skills - Setup Guide

**Source:** [null-shot/cloudflare-skills](https://www.skills.sh/null-shot/cloudflare-skills) via skills.sh - 0.6K combined installs across 19 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 0 stars, Apache-2.0 license, `main` branch, last pushed 2026-01-18, 19 skills each in a top-level directory with a `SKILL.md` and `references/` files plus a `.claude-plugin/plugin.json` (101 files).
**Category:** Cloudflare Workers and edge development
**Quality Tier:** 🟡 Yellow. 19 of 19 sampled skills, 3 scanners each: 52 Pass, 5 Warn, 0 Fail.

Cloudflare Skills is a collection of Agent Skills for building on Cloudflare: Workers, the Agents SDK, and the wider Cloudflare Developer Platform. Each skill covers one product area and ships its own `references/` files so an agent loads only the detail the current task needs.

The set spans the core platform (workers, wrangler, static-assets, web-perf), storage and databases (D1, Durable Objects, KV, R2, Vectorize, Hyperdrive), AI and agents (agents-sdk, workers-ai, and two building guides), and background processing (queues, workflows, analytics-engine). The README targets agents that support the Agent Skills standard: Claude Code, OpenCode, Codex and Pi.

## Installation

The README has no `npx skills` line; it installs by copying skill directories into the agent's skills folder (Claude Code `~/.claude/skills/`, OpenCode `~/.config/opencode/skill/`, Codex `~/.codex/skills/`, Pi `~/.pi/agent/skills/`). The skills.sh listing command is:

```bash
npx skills add null-shot/cloudflare-skills
```

The README also documents a validation step with `npx skills-ref validate ./<skill>` (or `./*` for all) to confirm each `SKILL.md` frontmatter follows the Agent Skills standard.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cloudflare-opennext | 472 | Deploy Next.js to Workers with full App Router, Pages Router, ISR and SSG support. |
| browser-rendering | 21 | Headless Chrome automation for scraping, screenshots, PDFs and testing at the edge. |
| r2-storage | 19 | S3-compatible object storage for files, images and large data with presigned URLs. |
| queues | 12 | Asynchronous message queues for reliable background processing with retries and dead letter queues. |
| workers | 11 | Core Workers fundamentals: handlers, configuration and Service Bindings. |
| hyperdrive | 11 | Connection pooling and caching for PostgreSQL and MySQL databases. |
| wrangler | 8 | The Workers CLI for deploying and managing Workers, KV, R2, D1 and more. |
| d1-database | 7 | Serverless SQLite database for structured data at the edge. |
| workers-ai | 6 | Run AI inference at the edge with the OpenAI SDK and Workers AI. |
| web-perf | 6 | Audit Core Web Vitals and render-blocking resources with Chrome DevTools MCP. |
| vectorize | 6 | Vector database for embeddings and semantic search at the edge. |
| static-assets | 6 | Serve static files and single-page applications from Workers. |
| kv | 6 | Eventually-consistent key-value storage distributed globally. |
| agents-sdk | 6 | Build stateful AI agents with persistent state, scheduling, RPC, MCP and streaming chat. |
| workflows | 5 | Durable, long-running workflows with automatic retries and state persistence. |
| durable-objects | 5 | SQLite-backed Durable Objects for stateful coordination, RPC and alarms. |
| building-mcp-server-on-cloudflare | 5 | Build remote MCP servers on Workers with tools, OAuth and deployment. |
| building-ai-agent-on-cloudflare | 5 | Build AI agents with state, WebSockets and tool integration, deployed to Workers. |
| analytics-engine | 5 | Write and query high-cardinality event data at scale with SQL. |

No indexed listings fall below the threshold; all 19 appear above.

## Why This Matters for Hermes Agents

Cloudflare's platform is a natural target for agents, and this suite turns the product docs into a per-task reference system. Each skill maps to one product, so an agent building a queue consumer pulls the queues skill and its `references/` files instead of a general Cloudflare overview.

The depth is what makes it usable. The workers skill covers handlers, configuration and secrets; the D1 and Durable Objects skills carry SQL statements, migrations and testing; the agents-sdk skill covers state, scheduling, RPC and MCP servers. An agent can scaffold, query and deploy without leaving the skill layer for the docs.

The two building guides are the highlights: building-ai-agent-on-cloudflare and building-mcp-server-on-cloudflare generate production-ready Workers code, which turns a broad platform question into a working deployment.

## Usage

| You say | What happens |
|---|---|
| "Deploy this Next.js app to Workers" | Loads `cloudflare-opennext` for App Router, ISR and caching configuration. |
| "Add a D1 database to this Worker" | Loads `d1-database` for schemas, migrations and SQL queries. |
| "Set up a queue consumer with retries" | Loads `queues` for background processing and dead letter queues. |
| "Build a stateful agent on the Agents SDK" | Loads `agents-sdk` for state, scheduling, RPC and MCP servers. |
| "Audit this page's Core Web Vitals" | Loads `web-perf` with Chrome DevTools MCP. |
| "Create a remote MCP server with OAuth" | Loads `building-mcp-server-on-cloudflare` and deploys to Workers. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/null-shot/cloudflare-skills/main/workers/SKILL.md | head -5
curl -fsSL https://raw.githubusercontent.com/null-shot/cloudflare-skills/main/cloudflare-opennext/SKILL.md | head -5
```

After installing, validate the frontmatter with `npx skills-ref validate ./<skill>`, then confirm `wrangler` is authenticated and can reach your account.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cloudflare-opennext | Pass | Pass | Pass |
| browser-rendering | Pass | Warn | Warn |
| r2-storage | Pass | Pass | Pass |
| queues | Pass | Pass | Pass |
| workers | Pass | Pass | Pass |
| hyperdrive | Pass | Pass | Pass |
| wrangler | Pass | Pass | Pass |
| d1-database | Pass | Pass | Pass |
| workers-ai | Pass | Pass | Pass |
| web-perf | Pass | Pass | Warn |
| vectorize | Pass | Pass | Warn |
| static-assets | Pass | Pass | Pass |
| kv | Pass | Pass | Pass |
| agents-sdk | Pass | Pass | Warn |
| workflows | Pass | Pass | Pass |
| durable-objects | Pass | Pass | Pass |
| building-mcp-server-on-cloudflare | Pass | Pass | Pass |
| building-ai-agent-on-cloudflare | Pass | Pass | Pass |
| analytics-engine | Pass | Pass | Pass |

All 19 listings are sampled: 52 Pass, 5 Warn and 0 Fail verdicts. The Warns sit on Snyk for web-perf, vectorize and agents-sdk, and on both Socket and Snyk for browser-rendering. Every listing clears the Gen Agent Trust Hub, which is a clean signal for a platform skill collection.

## Limitations

- Snapshot data, verified 2026-12-18: 622 combined installs across 19 indexed listings; 0 GitHub stars; Apache-2.0 license; last pushed 2026-01-18. Counts drift over time.
- Install is a manual directory copy per agent, not a package manager; the README lists four agent skill directories and leaves the copy to you.
- The skills reference the Cloudflare developer platform and assume a Cloudflare account plus an authenticated `wrangler`.
- The repo was last pushed 2026-01-18, so some product references may lag newer Cloudflare releases.
- The tree carries a stray `temp.txt` at the repo root, an artifact that is not part of the skill set.

## Related

- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [Playwriter - Agent Control of Your Own Chrome](/hermes/skills/catalog/playwriter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only the skill directories you need into the agent's skills folder; the suite is 19 independent skills.
- Validate after install with `npx skills-ref validate ./<skill>` to catch frontmatter drift before the agent loads it.
- Use `wrangler types` to generate types for bindings, and keep the generated file out of version control.
- Load one skill's `references/` files per task rather than the whole suite, so the agent reads only the relevant detail.
- For stateful coordination (chat rooms, games, booking), reach for durable-objects before kv; the SQLite-backed API is the stronger fit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
