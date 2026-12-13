---
title: "Neon AI Development Toolkit - Rules Setup"
description: "Setup guide for neondatabase/ai-rules: 2.1K combined installs across 6 indexed listings; Neon's Claude Code plugin and .mdc rules for Neon Postgres."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/neondatabase-ai-rules/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "postgres", "claude code", "database"]
---

# Neon Database AI Rules - Setup Guide

**Source:** [neondatabase/ai-rules](https://www.skills.sh/neondatabase/ai-rules) via skills.sh - 2.1K combined installs across 6 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 86 stars, MIT license, `main` branch, archived, last pushed 2026-06-02. Six skills under `neon-plugin/skills/`, plus 16 portable `.mdc` context rules at the repo root.

**Category:** Neon Postgres development toolkit (Claude Code plugin, guided skills, context rules)

**Quality Tier:** 🟡 Yellow. 6 sampled skills, 3 scanners each: 17 Pass, 1 Warn, 0 Fail.

neondatabase/ai-rules is the Neon AI Development Toolkit: a Claude Code plugin with guided skills, portable `.mdc` context rules, and MCP server integration for building with Neon Postgres. It works with Claude Code, Cursor, and other AI tools that accept custom rules. The plugin ships six skills (neon-drizzle, neon-serverless, neon-auth, neon-toolkit, add-neon-docs, neon-js) and connects to Neon's remote MCP service for project, branch and database management.

The repository is archived: the content has moved to neondatabase/agent-skills, which follows the agent-skills specification. All six skills are still indexed on skills.sh, with neon-drizzle the clear leader at 1,084 installs and neon-js the smallest at 150.

## Installation

For Claude Code, add the marketplace and install the plugin:

```bash
/plugin marketplace add neondatabase-labs/ai-rules
```

```bash
/plugin install neon-plugin@neon
```

Verify by asking Claude Code "which skills do you have access to?" and confirm the Neon skills are listed. Then trigger a skill in natural language:

```bash
> Use the neon-drizzle skill to setup Drizzle ORM with Neon
```

For Cursor, copy the portable `.mdc` rules instead:

```bash
mkdir -p .cursor/rules
cp neon-drizzle.mdc .cursor/rules/
cp neon-serverless.mdc .cursor/rules/
```

For other AI tools, copy the `.mdc` files to the tool's custom rules directory; the format is tool-agnostic.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| neon-drizzle | 1,084 | Create a Drizzle ORM setup with a provisioned Neon database: dependencies, credentials, schema generation and migrations. |
| neon-serverless | 294 | Configure the Neon Serverless Driver for Next.js, Vercel Edge Functions, AWS Lambda and other serverless environments. |
| neon-auth | 269 | Set up Neon Auth: authentication config, auth routes and UI components for Next.js, React SPA or Node.js. |
| neon-toolkit | 172 | Create and manage ephemeral Neon databases for testing, CI/CD and isolated development. |
| add-neon-docs | 159 | Add Neon best-practice reference links to project AI documentation (CLAUDE.md, AGENTS.md, Cursor rules). |
| neon-js | 150 | Set up the full Neon JS SDK with unified auth and PostgREST-style database queries. |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The toolkit is notable for shipping both a Claude Code plugin and tool-agnostic `.mdc` context rules, so the same Neon guidance reaches agents in Cursor and other editors without the plugin machinery. For a Hermes agent building on Neon Postgres, the six skills cover the full lifecycle: provision and connect (neon-serverless, neon-js), model and migrate (neon-drizzle), authenticate (neon-auth), spin up throwaway databases (neon-toolkit), and keep project docs current (add-neon-docs).

The `.mdc` rules are the portable half. They encode best practices for the Neon API, TypeScript and Python SDKs, Drizzle, serverless connections and auth, and any tool that accepts custom context rules can use them. A Hermes agent can surface these as reference material without any install step.

One caveat: the repo is archived and points at neondatabase/agent-skills as its successor, so new work should target the successor. The six skills here remain indexed on skills.sh, but the code they install from is frozen as of June 2026.

## Usage

| You say | What happens |
|---|---|
| "Set up Drizzle ORM with Neon" | neon-drizzle installs dependencies, provisions a database, generates a schema and runs migrations. |
| "Add authentication to my Next.js app" | neon-auth configures auth, creates routes and generates UI components. |
| "Connect this app to Neon in a serverless environment" | neon-serverless installs @neondatabase/serverless and creates typed API route examples. |
| "Give me a temporary database for tests" | neon-toolkit creates an ephemeral database and cleans it up afterward. |
| "Add Neon docs to my project" | add-neon-docs appends Neon best-practice links to CLAUDE.md, AGENTS.md or Cursor rules. |
| "Set up the Neon JS SDK" | neon-js configures the auth client, data client and type generation. |

## Verification

Confirm the plugin is installed, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls -l ~/.claude/plugins/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/neondatabase/ai-rules/main/neon-plugin/skills/neon-drizzle/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| neon-drizzle | Pass | Pass | Pass |
| neon-serverless | Pass | Warn | Pass |
| neon-auth | Pass | Pass | Pass |
| neon-toolkit | Pass | Pass | Pass |
| add-neon-docs | Pass | Pass | Pass |
| neon-js | Pass | Pass | Pass |

All 6 indexed listings were sampled.

## Limitations

- Snapshot data, verified December 12, 2026: 2,128 combined installs across 6 indexed listings; 86 GitHub stars; MIT; last pushed 2026-06-02. Counts drift over time.
- The repository is archived: content has moved to neondatabase/agent-skills, and the last push was 2026-06-02, so the code here is no longer maintained in place.
- The README's install command targets neondatabase-labs/ai-rules, which redirects to neondatabase/ai-rules; the skills.sh listing uses the neondatabase org.
- Skills are Claude Code specific; for Cursor and other tools only the portable `.mdc` rules apply.
- The MCP server integration is available automatically only when the Claude Code plugin is active, and it connects to Neon's remote MCP service.

## Related

- [Neon Postgres Skills - Database Design and Performance](/hermes/skills/catalog/neon-postgres-skills-setup)
- [pg-aiguide - Postgres Skills from Timescale](/hermes/skills/catalog/pg-aiguide-setup)
- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Because the repo is archived, prefer the successor neondatabase/agent-skills (`npx skills add neondatabase/agent-skills`) for new projects.
- Use the `.mdc` files for Cursor or any non-Claude tool; each file is self-contained and needs no dependencies.
- Start with neon-drizzle for new projects and neon-serverless for existing serverless apps, the two highest-install skills.
- Ask "which skills do you have access to?" after installing to confirm the Neon skills registered.
- Treat the MCP server as scoped to your Neon account: it manages projects, branches, endpoints and roles and executes SQL, so only activate it where that access is intended.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
