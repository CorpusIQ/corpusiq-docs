---
title: "Quegenx Agent Skills - 148-Skill Developer Suite Setup"
description: "quegenx/agent-skills: 2.4K combined installs across 96 listings; 148 skills in 13 sets spanning backend, web UI, mobile, marketing, videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/quegenx-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "full-stack", "typescript", "flutter", "marketing"]
---

# Quegenx Agent Skills - Setup Guide

**Source:** [quegenx/agent-skills](https://www.skills.sh/quegenx/agent-skills) via skills.sh - 2.4K combined installs across 96 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 17 stars, no LICENSE file, `main` branch, last pushed 2026-11-15, skills under `skills/<set>/<name>/SKILL.md` across 13 category folders (2,050 files).
**Category:** Developer skills suite / full-stack and AI
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 50 Pass, 10 Warn, 0 Fail.

Quegenx Agent Skills is a 148-skill library in thirteen sets: ai-agents, agent-workflows, anti-ai-slop, architecture, engineering, backend, web-ui, mobile, testing, monitoring, marketing, videos and web-automation. It spans TypeScript/JavaScript and Flutter/Dart, with source-tagged guidance and production UI reference code. Each skill is a plain folder with a `SKILL.md`, so it works in Claude Code, Codex and any agent that reads the Agent Skills standard.

The most-installed skills are the anti-ai-slop set, which routes prose, copy, UI and code through shared rules that keep the agent's output from reading as generic AI work. Beyond that, the architecture and backend skills (system-design, software-architecture, postgres, sql-patterns, domain-modeling) carry the engineering depth, and ui-animation plus pixel-reverse-engineer cover the web-UI craft side.

## Installation

The README installs via the skills CLI (through Bun) or by hand. Any agent:

```bash
bunx skills@latest add Quegenx/agent-skills
bunx skills@latest add Quegenx/agent-skills --skill sql-patterns
```

The equivalent skills.sh listing command is `npx skills add quegenx/agent-skills`. For one project, by hand:

```bash
git clone https://github.com/Quegenx/agent-skills /tmp/agent-skills
mkdir -p .claude/skills .agents/skills
cp -R /tmp/agent-skills/skills/*/* .claude/skills/
```

Note the README's instruction that Claude Code finds skills one level under `.claude/skills/`, so you install the skill folders themselves, not the category folders.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| anti-slop | 49 | Shared rules that keep the agent's work from reading as generic AI output. |
| anti-slop-copy | 45 | Writes and reviews website, marketing and product copy, including interface text. |
| anti-slop-code | 43 | Removes AI code slop (narrating comments, bloated names, needless wrappers) without changing behavior. |
| anti-slop-ui | 42 | Keeps websites and app screens from looking template-built while making them work. |
| anti-slop-writing | 40 | Edits prose to read like a sharp human wrote it, or audits text for AI-writing patterns. |
| software-architecture | 36 | Chooses an application's shape: monolith vs services, layers vs slices, module boundaries and data ownership. |
| pixel-reverse-engineer | 35 | Reverse-engineers live site sections pixel-perfectly from actual HTML, CSS, assets and runtime behavior. |
| secure-coding | 34 | Closes holes where untrusted input meets code, plus auth, tenant isolation with RLS and secrets. |
| ui-animation | 33 | Builds deliberate, smooth web animations with durations, curves, staggers and reduced-motion support. |
| performance-and-caching | 33 | Measures and improves server and query performance, caching and production cost. |
| system-design | 31 | Designs a web system's components and how each one fails: load balancers, caches, queues and CDNs. |
| postgres | 31 | Runs Postgres well in production: schema, migrations, pooling, transactions, vacuum, WAL and backups. |
| domain-modeling | 31 | Models business rules: bounded contexts, ubiquitous language, aggregates, invariants and events. |
| sql-patterns | 30 | Writes SQL that returns the correct answer: joins, NULLs, ties, time zones, ranges and JSON. |
| observability | 30 | Instruments services with OpenTelemetry traces, metrics, structured logs and health checks. |
| background-jobs | 30 | Builds work outside the request and controls concurrency: workers, queues, retries and durable workflows. |

The remaining 80 indexed listings range from 16 to 29 installs.

## Why This Matters for Hermes Agents

The 148-skill roster is a reference for how to partition one repo into reusable, category-scoped skills instead of a few sprawling ones. Each skill stays inside its own folder so relative links resolve locally, and cross-skill links name a public source, which keeps the tree self-contained and portable. That layout is worth copying for any team shipping many small skills.

The anti-ai-slop set is the stand-out: it separates "is this generic AI output?" from the fix, then routes to copy, code, UI or writing variants. For builders who produce agent-written content and code, that division of concerns is directly reusable. The provider skills (postgres, supabase, sentry, posthog, resend) keep their shared contracts and web/mobile client SDKs together, a practical pattern for vendor-specific guidance.

## Usage

| You say | What happens |
|---|---|
| "Clean up this agent-written code" | anti-slop-code strips narrating comments, bloated names and needless wrappers without changing behavior. |
| "Rewrite this landing page copy" | anti-slop-copy writes source-grounded copy, then anti-slop-writing edits it to a human voice. |
| "Why is this query slow?" | performance-and-caching and postgres surface query plans, missing indexes and cache invalidation. |
| "Design a checkout backend" | system-design sketches the components and failure modes, domain-modeling settles the boundaries. |
| "Recreate this animation from that site" | pixel-reverse-engineer inspects the live page, ui-animation rebuilds it with reduced-motion support. |
| "Add a background job for invoices" | background-jobs lays out the worker, queue, retries and a durable workflow. |
| "Add tracing to this service" | observability wires OpenTelemetry traces, metrics, structured logs and health checks. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Quegenx/agent-skills/main/skills/anti-ai-slop/anti-slop/SKILL.md | head -12
```

After a manual install, confirm the skills are in place:

```bash
ls .claude/skills | head
npx skills list --global
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| anti-slop | Pass | Pass | Pass |
| anti-slop-copy | Pass | Pass | Warn |
| anti-slop-code | Pass | Pass | Pass |
| anti-slop-ui | Pass | Pass | Warn |
| anti-slop-writing | Pass | Pass | Pass |
| software-architecture | Pass | Pass | Pass |
| pixel-reverse-engineer | Pass | Pass | Warn |
| secure-coding | Pass | Pass | Pass |
| ui-animation | Pass | Pass | Warn |
| performance-and-caching | Pass | Pass | Warn |
| system-design | Pass | Pass | Pass |
| postgres | Pass | Pass | Pass |
| domain-modeling | Pass | Pass | Warn |
| sql-patterns | Pass | Pass | Pass |
| observability | Pass | Pass | Pass |
| background-jobs | Pass | Pass | Pass |
| testing | Pass | Pass | Warn |
| technical-drawing | Pass | Pass | Pass |
| reverse-engineering | Pass | Pass | Warn |
| refactoring | Warn | Warn | Pass |

The sample covers 20 of 96 indexed listings: 50 Pass, 10 Warn, and no Fails. The only Gen Agent Trust Hub Warn is `refactoring`; the remaining Warns sit on Socket.

## Limitations

- Snapshot data, verified 2026-12-21: 2,408 combined installs across 96 indexed listings; 17 GitHub stars; no LICENSE file; last pushed 2026-11-15. Counts drift over time.
- There is no top-level LICENSE file; the README notes that code copied from other projects keeps its own licence file beside the copy.
- Only 20 of 96 indexed listings carry skills.sh verdicts; the other 76 are unverified.
- Skills are nested under category folders, so installs must copy the inner skill folders (not the categories) into the agent skills directory.
- The marketing set is the largest (44 skills) and largely unindexed in the sampled verdicts; treat those listings as community code pending review.

## Related

- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)
- [WebMCP Tools Skills - Agent-Ready Web Setup](/hermes/skills/catalog/googlechromelabs-webmcp-tools-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>` instead of the whole 148-skill roster to keep context lean.
- For a single project, copy only the set you need (for example `skills/videos/*`) rather than everything.
- The skill-orchestrator pattern in the sibling engineering suites applies here too: pick the lead skill and only the supporting skills a task needs.
- Keep project-specific rules in the project's own `AGENTS.md`; these skills carry reusable, stack-aware guidance.
- Use `npx skills update` to refresh skills installed through the skills CLI.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
