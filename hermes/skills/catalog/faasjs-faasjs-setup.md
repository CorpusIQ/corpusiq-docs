---
title: "FaasJS Skills - Full-Stack TypeScript Conventions Setup"
description: "faasjs/faasjs: 1.8K combined installs across 10 listings; agent-friendly full-stack TypeScript framework conventions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/faasjs-faasjs-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "typescript", "postgresql", "react", "full-stack"]
---

# FaasJS Skills - Setup Guide

**Source:** [faasjs/faasjs](https://www.skills.sh/faasjs/faasjs) via skills.sh - 1.8K combined installs across 10 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 119 stars, MIT license, `main` branch, last pushed 2026-09-03, archived; skills at `skills/<name>/SKILL.md` with per-skill references/guidelines (978 files).
**Category:** Full-stack TypeScript framework / agent conventions
**Quality Tier:** 🟢 Green. 10 of 10 sampled skills, 3 scanners each: 30 Pass, 0 Warn, 0 Fail.

FaasJS is a Rails-inspired, curated full-stack TypeScript framework for database-driven React business applications, and its skills package the framework's conventions for agent use. The repo's `skills/README.md` documents eight skills covering project workflow, React and Ant Design, API and job definitions, PostgreSQL, the plugin runtime, data helpers and the normative specs.

The strongest asset is faasjs-best-practices: a global fallback that routes to the narrower skill for focused work, so an agent loads only the references the task needs. Each in-tree skill keeps detailed guidance in a references/guidelines directory (or references/specs for faasjs-specs).

## Installation

The repo's `skills/README.md` documents a single install command:

```bash
npx skills add faasjs/faasjs
```

The broad faasjs-best-practices skill is the fallback; for focused work rely on the narrower skills (project-workflow, react-ant-design, api-jobs, pg, plugins-runtime, utils-data, specs) so the agent loads only the references it needs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| faasjs-best-practices | 464 | Global fallback rules, validation gates and routing to the narrower FaasJS skill. |
| faasjs-react-ant-design | 189 | React, @faasjs/ant-design, request flows, CRUD screens and React tests. |
| faasjs-plugins-runtime | 188 | Plugin lifecycle, injected fields, logger usage, runtime config and Node utilities. |
| faasjs-utils-data | 187 | @faasjs/utils: JSON, YAML, streams, validation helpers and path guards. |
| faasjs-specs | 187 | Normative faas.yaml, routing, HTTP protocol and plugin specifications. |
| faasjs-project-workflow | 187 | Project setup, file layout, config, CLI, naming, comments and shared testing. |
| faasjs-pg | 187 | @faasjs/pg, table types, QueryBuilder, migrations and PostgreSQL tests. |
| faasjs-api-jobs | 187 | .api.ts, defineApi, HTTP helpers, middleware, jobs, schedulers and workers. |
| faasjs-workflow | 3 | Indexed listing with no matching skills/<name>/SKILL.md in the current tree. |
| faasjs-documentation-sync | 3 | Indexed listing with no matching skills/<name>/SKILL.md in the current tree. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

FaasJS is an archived, stable full-stack framework, and its skills capture the conventions an agent needs to work in the codebase: API and job definitions, PostgreSQL workflows, React and Ant Design screens, the plugin runtime, data helpers and the normative specs. Because each skill carries its own references/guidelines directory, an agent loads guidance scoped to the task instead of the whole framework.

The routing design is the part worth copying: faasjs-best-practices is an explicit fallback that points at the narrower skill, which is exactly the "load the smallest relevant context" discipline agent skill design aims for. The install is a single npx skills command.

Two caveats apply. The repo is archived (last pushed 2026-09-03), so the skills reflect the framework's frozen conventions. And two indexed listings, faasjs-workflow and faasjs-documentation-sync, have no SKILL.md in the current tree.

## Usage

| You say | What happens |
|---|---|
| "Create a new FaasJS admin app" | Applies faasjs-project-workflow for create-faas-app setup, file layout and naming conventions. |
| "Add a typed API endpoint with validation" | Uses faasjs-api-jobs for .api.ts, defineApi and zod schemas. |
| "Build a CRUD screen with Ant Design" | Uses faasjs-react-ant-design for useFaas, Table faasData and forms. |
| "Write a PostgreSQL migration and query" | Uses faasjs-pg for QueryBuilder, SchemaBuilder and migrations. |
| "Schedule a background job with retries" | Uses faasjs-api-jobs for defineJob, cron schedulers and workers. |
| "Review this FaasJS codebase" | Starts from faasjs-best-practices, which routes to the narrower skill. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/faasjs/faasjs/main/skills/faasjs-best-practices/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/faasjs/faasjs/main/skills/faasjs-pg/SKILL.md | head -12
```

After installing, the skills land under the agent's skills directory; the CLI discovers SKILL.md files under `skills/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| faasjs-best-practices | Pass | Pass | Pass |
| faasjs-react-ant-design | Pass | Pass | Pass |
| faasjs-plugins-runtime | Pass | Pass | Pass |
| faasjs-utils-data | Pass | Pass | Pass |
| faasjs-specs | Pass | Pass | Pass |
| faasjs-project-workflow | Pass | Pass | Pass |
| faasjs-pg | Pass | Pass | Pass |
| faasjs-api-jobs | Pass | Pass | Pass |
| faasjs-workflow | Pass | Pass | Pass |
| faasjs-documentation-sync | Pass | Pass | Pass |

The sample covers 10 of 10 indexed listings, with all 30 verdict cells reporting Pass across the Gen Agent Trust Hub, Socket and Snyk. The skills are markdown conventions with no bundled executables or dependencies.

## Limitations

- Snapshot data, verified 2026-12-18: 1,782 combined installs across 10 indexed listings; 119 GitHub stars; MIT license; last pushed 2026-09-03. Counts drift over time.
- The repo is archived (last pushed 2026-09-03), so the skills reflect the framework's frozen conventions rather than active development.
- The skills.sh index lists 10 listings, but the tree and `skills/README.md` carry only 8; faasjs-workflow and faasjs-documentation-sync have no matching SKILL.md in the current tree.
- The repo is a monorepo (978 files across many packages); the skills are a thin convention layer on top of it.

## Related

- [TypeScript Style Guide Skills - Setup Guide](/hermes/skills/catalog/mkosir-typescript-style-guide-setup)
- [oRPC Skills - Typesafe API Setup](/hermes/skills/catalog/middleapi-orpc-setup)
- [React Native Community Skills - Upgrade and Strict API Setup](/hermes/skills/catalog/react-native-community-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start broad: let faasjs-best-practices route to the narrower skill rather than guessing which one applies.
- Treat the repo as a stable reference; it is archived, so the conventions will not churn under you.
- Verify faasjs-workflow and faasjs-documentation-sync before relying on them; they are indexed but absent from the tree.
- Keep source links inside a single skill and reference other skills' guides by plain name, per skills/README.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
