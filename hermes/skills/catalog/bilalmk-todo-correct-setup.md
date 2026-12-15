---
title: "Todo Correct - Full-Stack App and Agent Tooling Setup"
description: "Setup guide for bilalmk/todo_correct: 2.4K combined installs across 26 listings; Playwright, FastAPI, Next.js, auth and MCP server skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bilalmk-todo-correct-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "fastapi", "nextjs", "playwright", "mcp"]
---

# Todo Correct - Setup Guide

**Source:** [bilalmk/todo_correct](https://www.skills.sh/bilalmk/todo_correct) via skills.sh - 2.4K combined installs across 26 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 1 star, no LICENSE file, `main` branch, last pushed 2026-01-27. Skills live under `.claude/skills/` in `custom/`, `mjs/`, and `panaversity/` subdirectories, each with a `SKILL.md`; the repository also carries SpecKit `.claude/commands/sp.*` workflow files.

**Category:** Full-stack app project with bundled agent skills

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 46 Pass, 6 Warn, 8 Fail.

bilalmk/todo_correct is a Todo Evolution hackathon project: a full-stack todo application built with Next.js 16, FastAPI, Neon Serverless PostgreSQL, SQLModel with Alembic, and Better Auth, developed spec-first with SpecKit Plus. What skills.sh indexes is not the app itself but the large `.claude/skills/` directory bundled into the repository, spread across 26 indexed listings.

The collection mixes four hand-written custom skills that mirror the app's own stack (fastapi-expert, sqlmodel-expert, betterauth-fastapi-jwt-bridge, frontend-design-system) with two large third-party bundles under `mjs/` and `panaversity/` covering browser automation, MCP server building, Next.js, office documents, chat interfaces, and agent patterns. The browsing-with-playwright skill dominates at 1,711 of the 2,435 combined installs.

## Installation

The repository is indexed on skills.sh, so the standard skills.sh install applies:

```bash
npx skills add bilalmk/todo_correct
```

The README documents the todo app rather than the skills. The skills live in the repository under `.claude/skills/` (`custom/`, `mjs/`, and `panaversity/` subdirectories), so to use them in Claude Code you can clone the repository and open it, or copy the individual `SKILL.md` directories into a project's `.claude/skills/`. The todo app itself follows the README's backend (venv plus Alembic) and frontend (npm) setup.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| browsing-with-playwright | 1,711 | Drive a real browser to navigate, fill forms, and extract data. |
| sqlmodel-expert | 163 | Model SQLModel tables, migrations, and query optimization. |
| frontend-design-system | 55 | Choose a component library and build responsive, accessible UI. |
| betterauth-fastapi-jwt-bridge | 44 | Bridge Better Auth to FastAPI with JWKS JWT verification. |
| nextjs-devtools | 26 | Inspect routes, components, and build info in Next.js apps. |
| building-nextjs-apps | 25 | Build Next.js 16 apps with correct patterns and design. |
| fastapi-expert | 24 | Build production FastAPI APIs with SQLModel, auth, and deployment. |
| configuring-better-auth | 24 | Set up OAuth 2.1 and OIDC auth with Better Auth. |
| building-mcp-servers | 24 | Build MCP servers that expose external APIs as tools. |
| context7-efficient | 23 | Fetch library docs through Context7 with token savings. |
| browser-use | 23 | Automate a browser for browsing, scraping, and UI testing. |
| building-chat-widgets | 22 | Build interactive chat widgets with buttons and actions. |
| building-chat-interfaces | 22 | Build chat interfaces with backends, auth, and context injection. |
| multi-agent-patterns | 21 | Design multi-agent architectures for complex tasks. |
| theme-factory | 20 | Apply preset themes to slides, docs, and pages. |
| doc-coauthoring | 20 | Co-author documentation through a structured workflow. |
| context-optimization | 20 | Extend effective context capacity in long-running agents. |
| xlsx | 19 | Create and edit spreadsheets with formulas and formatting. |
| tool-design | 19 | Design tools that agents can use effectively. |
| skill-creator | 19 | Create or update a new skill with a quality guide. |
| pptx | 19 | Build PowerPoint decks from HTML or OOXML. |
| pdf | 19 | Create, read, and fill PDF forms and convert PDFs to images. |
| internal-comms | 19 | Draft internal updates, newsletters, and FAQ answers. |

The remaining 3 indexed listings range from 18 to 18 installs.

## Why This Matters for Hermes Agents

This repository is a real example of a project doubling as a skill distribution: the todo app's own stack is reflected in four focused custom skills, while the surrounding collection spans general agent work such as browser automation, MCP server building, and document generation. For a Hermes builder, the custom skills are the instructive part, because they encode a specific stack's gotchas (JWKS verification, Alembic migrations, N+1 queries, Better Auth wiring) as reusable instructions rather than as app code.

The security picture is the main reason to be selective. Several bundled skills carry Gen Agent Trust Hub or Snyk Fails, and the repository has no license file, so reuse terms are unclear. The browsing-with-playwright lead also carries Warns on two of the three scanners.

The practical takeaway: mine this repository for its custom FastAPI and SQLModel skills, and treat the third-party bundles as a convenience copy of upstream work rather than something the repo author maintains.

## Usage

| You say | What happens |
|---|---|
| "Browse this site and fill in the form" | browsing-with-playwright drives a browser to navigate, fill, and extract. |
| "Build a FastAPI endpoint with SQLModel" | fastapi-expert and sqlmodel-expert supply the API and ORM patterns. |
| "Wire Better Auth into my FastAPI backend" | betterauth-fastapi-jwt-bridge sets up JWKS JWT verification. |
| "Create an MCP server for this API" | building-mcp-servers guides tool design and deployment. |
| "Make a spreadsheet from this data" | xlsx creates and formats the workbook. |
| "Design a responsive todo UI" | frontend-design-system picks a component library and layout. |
| "Co-author this spec with me" | doc-coauthoring runs a structured documentation workflow. |

## Verification

Probe one shipped skill on the `main` branch (returns 200):

```bash
curl -fsSL https://raw.githubusercontent.com/bilalmk/todo_correct/main/.claude/skills/mjs/browsing-with-playwright/SKILL.md | head -12
```

Skills are grouped under `.claude/skills/custom/`, `.claude/skills/mjs/`, and `.claude/skills/panaversity/`, each with its own `SKILL.md`.

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| browsing-with-playwright | Warn | Pass | Warn |
| sqlmodel-expert | Pass | Pass | Pass |
| frontend-design-system | Pass | Pass | Pass |
| betterauth-fastapi-jwt-bridge | Pass | Pass | Pass |
| nextjs-devtools | Fail | Pass | Pass |
| building-nextjs-apps | Pass | Pass | Fail |
| fastapi-expert | Pass | Pass | Fail |
| configuring-better-auth | Pass | Pass | Fail |
| building-mcp-servers | Pass | Pass | Fail |
| context7-efficient | Fail | Pass | Warn |
| browser-use | Pass | Pass | Warn |
| building-chat-widgets | Pass | Pass | Pass |
| building-chat-interfaces | Pass | Pass | Warn |
| multi-agent-patterns | Pass | Pass | Pass |
| theme-factory | Pass | Pass | Pass |
| doc-coauthoring | Pass | Pass | Pass |
| context-optimization | Pass | Pass | Pass |
| xlsx | Pass | Warn | Fail |
| tool-design | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Fail |

The sample covers 20 of 26 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 2,435 combined installs across 26 indexed listings; 1 GitHub star; no license; last pushed 2026-01-27. Counts drift over time.
- No LICENSE file: redistribution and reuse terms are unclear, so treat the custom skills as all-rights-reserved unless the author clarifies.
- Security is mixed: Gen Agent Trust Hub Fails on nextjs-devtools and context7-efficient; Snyk Fails on building-nextjs-apps, fastapi-expert, configuring-better-auth, building-mcp-servers, xlsx, and skill-creator.
- The browsing-with-playwright lead (1,711 installs) carries a Gen Warn and Snyk Warn, and it dominates the combined count.
- This is a hackathon project, and most of the skills are third-party bundles (mjs, panaversity) rather than the author's own work.
- The README documents the todo app, not the skills; skill installation is not described in the repository.

## Related

- [FastAPI - Official FastAPI Agent Skill Setup](/hermes/skills/catalog/fastapi-setup)
- [Next.js Agent Skills - Official Vercel Skill Suite Setup](/hermes/skills/catalog/nextjs-agent-skills-setup)
- [Better Auth Skills - Setup Guide](/hermes/skills/catalog/better-auth-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- For browser automation, browsing-with-playwright and browser-use overlap; pick one and stay consistent.
- The four custom skills mirror the app's own stack, so they are the most coherent subset to reuse.
- There is no license file; confirm reuse terms with the author before copying the custom skills.
- Probe each `SKILL.md` before trusting it; the collection mixes several upstream bundles.
- The SpecKit `.claude/commands/sp.*` files are a separate workflow from the skills and only matter if you adopt SpecKit Plus.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
