---
title: "Convex Skills - Backend and Agent Skills Setup"
description: "sstobo/convex-skills: 5,489 combined installs across 21 indexed listings. Convex database, agent and TanStack Start skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/convex-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "convex", "backend", "tanstack"]
---

# Convex Skills - Backend and Agent Skills Setup

**Source:** [sstobo/convex-skills](https://www.skills.sh/sstobo/convex-skills) via skills.sh - 5,489 combined installs across 21 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [sstobo/convex-skills](https://github.com/sstobo/convex-skills), 24 stars, no license, branch main, last pushed 2026-01-21, not archived. The 21 SKILL.md files sit one per top-level skill folder; the convex-tanstack, convex-queries, convex-mutations, betterauth and Vercel AI Elements skills add deeper `references/` subfolders.

**Category:** Backend - Convex database, agents and TanStack Start guidance for real-time apps

**Quality Tier:** 🟠 Orange. 10 of 21 skills sampled: 18 Pass, 2 Warn, 1 Fail verdicts across the three scanners, with 9 cells on three Convex Agents skills not parsed. The one Fail is vercel-ai-elements on the Gen Agent Trust Hub; Socket and Snyk each returned one Warn.

This page covers the sstobo/convex-skills collection, not the get-convex/agent-skills source that has its own catalog entry. sstobo/convex-skills is a collection of 21 specialised skills that give an agent deep guidance on building Convex backends, drawn from official Convex documentation and Convex Chef best practices. It spans core Convex functions (queries, mutations, actions), the Convex Agents framework (threads, messages, streaming, RAG, workflows, rate limiting, usage tracking, human-in-the-loop, debugging, playground) and full-stack integration with TanStack Start, Better Auth and Vercel AI Elements.

The credibility mechanism is the README's eight cross-cutting principles: always use validators, avoid `filter()` in queries in favour of `withIndex()`, remember scheduled jobs run with null auth, use `Id<"table">` and `Doc<"table">` types, keep object keys ASCII, add explicit return annotations, respect transaction boundaries, and honour the 1-second query/mutation limit with 8,192 writes and 16,384 reads. Each skill ships a SKILL.md that repeats these constraints, so an agent is steered toward production-safe Convex patterns instead of guessing at platform limits.

## Installation

```bash
# Install the whole collection from the skills.sh index
npx skills add sstobo/convex-skills

# Or a single skill
npx skills add sstobo/convex-skills@convex-queries
```

The README's native route is to copy the skill folders you need into your project's `.claude/skills/` directory and restart the Claude Code CLI, which auto-loads them when you work with Convex code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| betterauth-tanstack-convex | 310 | Better Auth authentication with Convex + TanStack Start (env vars, SSR auth, expectAuth) |
| convex-tanstack | 284 | Full-stack Convex + TanStack Start apps: schema, queries, auth, SSR, storage |
| convex-queries | 262 | Query functions, pagination, full-text search and indexing patterns |
| convex-actions-general | 262 | Actions, HTTP endpoints, validators, schemas, scheduling, file storage |
| convex-mutations | 259 | Mutation functions, transactions and scheduled job patterns |
| Convex Agents Tools | 259 | Tool calling and function execution for agents |
| Convex Agents RAG | 259 | Retrieval-augmented generation, embeddings, semantic search |
| ai-elements-workflow | 259 | Workflow visualizations with Vercel AI Elements and React Flow |
| Convex Agents Streaming | 258 | Real-time response streaming and UI updates |
| vercel-ai-elements | 258 | All 23 Vercel AI Elements chat UI components |
| Convex Agents Workflows | 257 | Multi-step agent workflows and state machines |
| Convex Agents Usage Tracking | 257 | Token counting, cost tracking and analytics |
| Convex Agents Human Agents | 257 | Human-in-the-loop patterns and escalation |
| Convex Agents Fundamentals | 257 | Agent setup, thread creation, basic text generation |

The table lists the top 14 of 21 indexed skills by installs; the remaining 7 (Convex Agents Threads, Rate Limiting, Playground, Messages, Files, Context and Debugging) all sit at 255 to 256 installs.

## Why This Matters for Hermes Agents

A Hermes agent that owns a Convex backend gains a single versioned reference for the exact constraints that break real-time apps: the 1-second query and mutation budget, the 8,192-write and 16,384-read transaction limits, and the rule that scheduled jobs run with null auth. It fits the backend router lane, so when a task asks for a new mutation, an index or a streaming agent, Hermes loads the matching skill instead of guessing at the API surface. It removes the repeated read of Convex docs and the guess over whether `filter()` is index-safe, which is the most common cause of slow queries. The verifiable property that keeps answers grounded is the collection's basis in official Convex documentation and Convex Chef best practices, with limits repeated verbatim in each SKILL.md. For Convex Agents work, the RAG, workflows and human-in-the-loop skills give Hermes a ready playbook rather than ad hoc prompts.

## Usage

| You say | What happens |
|---|---|
| "Add a query with pagination and full-text search" | Hermes loads convex-queries and applies `withIndex()` and indexing patterns instead of `filter()` |
| "Set up Better Auth on Convex and TanStack Start" | Hermes loads betterauth-tanstack-convex for environment variables, SSR auth and the expectAuth pattern |
| "Build a streaming agent with RAG" | Hermes loads Convex Agents RAG and Streaming for embeddings and semantic search |
| "Write a mutation that schedules a background job" | Hermes loads convex-mutations for transactions and scheduled job patterns |
| "Add rate limiting and usage tracking to my agent" | Hermes loads Convex Agents Rate Limiting and Usage Tracking |
| "Check whether my action respects Convex limits" | Hermes loads convex-actions-general for validators, schemas and the 8,192/16,384 limits |

## Verification

```bash
npx skills add sstobo/convex-skills
ls ~/.claude/skills | grep convex          # skill folders present after install
curl -s https://raw.githubusercontent.com/sstobo/convex-skills/main/convex-queries/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| betterauth-tanstack-convex | Pass | Pass | Pass |
| convex-tanstack | Pass | Warn | Pass |
| convex-queries | Pass | Pass | Pass |
| convex-actions-general | Pass | Pass | Warn |
| convex-mutations | Pass | Pass | Pass |
| Convex Agents Tools | not parsed | not parsed | not parsed |
| Convex Agents RAG | not parsed | not parsed | not parsed |
| ai-elements-workflow | Pass | Pass | Pass |
| Convex Agents Streaming | not parsed | not parsed | not parsed |
| vercel-ai-elements | Fail | Pass | Pass |

Across the ten sampled skills, 18 cells are Pass, 2 Warn and 1 Fail, with 9 cells on three Convex Agents skills not parsed; the single Fail is vercel-ai-elements on the Gen Agent Trust Hub, so review that one skill before production use.

## Limitations

- Snapshot data, verified 2026-12-04: 5,489 combined installs (5.5K) across 21 indexed listings; 24 GitHub stars; no license; last pushed 2026-01-21. Counts drift over time.
- The README installs by copying folders into `.claude/skills/` and restarting the Claude Code CLI; there is no package manifest or CI workflow in the tree.
- No license file is present; the README points to separate Anthropic and Convex component licences rather than a repository-wide licence.
- The Convex Agents skills (Tools, RAG, Streaming) returned "not parsed" security verdicts, so their supply-chain posture is unverified.
- This collection is Convex-specific and does not help with non-Convex backends.

## Related

- [Convex Agent Skills - Backend Platform Setup](/hermes/skills/catalog/convex-agent-skills-setup) - the convex/agent-skills source (formerly get-convex/agent-skills) this page is distinct from
- [TanStack Skills - React Server State & Router Suite Setup](/hermes/skills/catalog/tanstack-skills-setup) - the TanStack side of the same stack
- [Vercel AI SDK Skills - TypeScript AI Development Setup](/hermes/skills/catalog/vercel-ai-skills-setup) - the AI SDK that pairs with vercel-ai-elements
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole collection first, then keep only the skill folders your project touches so the `.claude/skills/` directory stays small.
- Start with convex-queries and convex-mutations, the highest-install core skills, since they cover the most common mistakes.
- Follow the collection's headline rule: add validators and prefer `withIndex()` over `filter()` to stay index-safe.
- Treat vercel-ai-elements with care, since it carries the single Fail verdict in the sampled set.
- Load the convex-tanstack skill's 13 reference files (01-setup through 13-quick-reference) lazily rather than reading the whole guide up front.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
