---
title: "PatchGuard MCP - Supabase RLS Security PR Guard"
description: "Offline stdio MCP server that scans a Supabase, Next.js or MCP repository against 25 deterministic rules and returns a deterministic RLS fix migration."
category: "Security / Code Review"
stars: "0 (GitHub 2026-12-22; MIT, version 0.2.1, zero runtime dependencies)"
added: 2026-12-22
source: "chatmcp/mcpso issue #10472 (PatchGuard, December 22, 2026 midday sweep); https://github.com/zaca-afk/patchguard cloned and node bin/patchguard.js mcp driven over stdio on 2026-12-22 (initialize, tools/list, five tool calls on the repository's own test/fixtures/vulnerable-app, plus one CLI scan of a 5,984-file repository); https://zaca-afk.github.io/patchguard/ read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, security, supabase, rls, nextjs, code-review, stdio, offline]
last_updated: "2026-12-22"
---

# PatchGuard MCP

**An assistant writing a Supabase migration can ship a table with no row level security, a policy that re-evaluates `auth.uid()` per row, or an Edge Function where `verify_jwt = false` sits next to a `service_role` key. PatchGuard is an offline stdio MCP server with 25 deterministic rules that scans the repository for those cases and returns the score, the verdict, the findings and a dry-run SQL remediation migration.**

```
Server type:   Local stdio (JSON-RPC 2.0), Node.js 20+, zero runtime dependencies
Install:       npx -y github:zaca-afk/patchguard#v0.2.1 mcp
Tools:         5
Protocol:      2024-11-05 at initialize
Server:        patchguard 0.2.1
License:       MIT (github.com/zaca-afk/patchguard)
Scoring:       score = max(0, min(100, 100 - 25*critical - 10*high - 3*medium)); BLOCK on any critical
Category:      Security / Code Review
Filing:        chatmcp/mcpso issue #10472
```

## The handshake, measured

The repository was cloned at version **0.2.1** and `node bin/patchguard.js mcp` driven over stdio. `initialize` answered on protocol **2024-11-05** as **patchguard** version **0.2.1** with the `tools` capability only. `tools/list` answered **5** tools: `scan_repository`, `check_supabase_rls`, `check_edge_functions`, `check_secrets_and_mcp` and `generate_rls_fix_sql`. Each takes a `path` (the repository directory); `scan_repository` also takes an optional `categories` subset from `supabase-sql`, `edge-functions`, `secrets`, `nextjs` and `mcp-config`.

The package is not published to npm under the name `patchguard` (the npm registry answers 404); the README's install line is `npx -y github:zaca-afk/patchguard#v0.2.1 mcp`. The repository also ships `action.yml` for a GitHub Marketplace action, `glama.json`, `smithery.yaml`, `server.json` and a skill under `skills/`.

## Five tools

| Tool | What it does |
|---|---|
| `scan_repository` | Runs all 25 rules across the repository and returns score, verdict, duration and findings. |
| `check_supabase_rls` | Supabase / PostgreSQL SQL checks: RLS enabled, policy conditions, `initPlan` `(select auth.uid())`, dynamic SQL, `SECURITY DEFINER`, grants, storage, views. |
| `check_edge_functions` | Scans `supabase/functions/**` and `supabase/config.toml` for `service_role` / `sb_secret` usage without JWT verification. |
| `check_secrets_and_mcp` | Hardcoded service_role JWTs, leaked `NEXT_PUBLIC_` / `VITE_` secrets, provider tokens, `.env` hygiene and MCP / agent JSON configs. |
| `generate_rls_fix_sql` | Returns a deterministic SQL remediation migration for the RLS findings found in the repository (dry-run; writes nothing). |

The 25 rule ids are split **9** `PG-SQL-*`, **1** `PG-EDGE-*`, **6** `PG-NEXT-*`, **5** `PG-SEC-*` and **4** `PG-MCP-*`.

## Driven on the repository's own fixture

`test/fixtures/vulnerable-app` (12 files: one SQL migration, one Edge Function, a Next.js app, `.mcp.json`, `.claude/settings.json`) was scanned with all five tools:

- `scan_repository`: **13 critical**, **15 high**, **3 medium**, total **31**, score **0**, verdict **BLOCK**, 18 ms.
- `check_supabase_rls`: **9** findings (4 critical, 3 high, 2 medium). `PG-SQL-001` names `public.orders` created without a matching `ALTER TABLE ... ENABLE ROW LEVEL SECURITY` across the scanned migrations.
- `check_edge_functions`: **1** critical, `PG-EDGE-001`, the `admin-wipe` function reads `SUPABASE_SERVICE_ROLE_KEY` while `supabase/config.toml` sets `verify_jwt = false`.
- `check_secrets_and_mcp`: **13** findings (5 critical, 7 high, 1 medium), including `PG-SEC-003` (a GitHub classic PAT in `.mcp.json`) and `PG-MCP-001` (a hardcoded secret in an MCP server env block).
- `generate_rls_fix_sql` returned a migration that runs `ALTER TABLE public.orders ENABLE ROW LEVEL SECURITY;`, `ALTER VIEW public.order_summary SET (security_invoker = true);` and leaves the owner policies commented with `(select auth.uid()) = user_id` for review.

A second, unrelated scan of a **5,984-file** documentation repository finished in **1,760 ms** with **1** finding: `PG-SEC-004` (HIGH, CWE-312), its `.gitignore` does not exclude `.env`, score **90**, verdict **FIX_FIRST**.

## What else the CLI carries

The README documents the same engine outside MCP: `--write-baseline` / `--baseline` suppress legacy debt by SHA-256 fingerprint while failing on new findings, `--since <git-ref>` and `--changed-only` keep the full SQL context while scoping the report to a PR diff, and five output formats (`terminal`, `json`, `sarif` 2.1.0, `pr-comment`, `agent-prompt`). A deterministic fixer is dry-run by default and `--write` emits a timestamped Supabase migration and edits `.gitignore`. A paid tier is listed on the README (Pro $29/mo, Founding Pass $99/yr) beside the free CLI and action.

## Where this earns its place

This is the first guide in the tree for a rule-based Supabase RLS and Edge Function guard. The closest entry named in the catalog index is the mcpscan MCP supply-chain security scanner (listed in the index prose, no guide directory), and a search of the index for `row level security` returned nothing. The rules are deterministic and the findings cite the rule id, CWE, file and line, so an operator can act on a finding without trusting a model's summary.

## Limits

- The repository is a same-day, single-author, MIT project at 0 stars; version 0.2.1 with 25 rules. The findings on `vulnerable-app` are reproduced on the author's own fixture, and the one finding on a real repository was a `.gitignore` rule.
- There is no hosted endpoint and no npm package; the install path is GitHub (`npx github:zaca-afk/patchguard#v0.2.1 mcp`) or a local clone, and Node.js 20+ is required.
- `scan_repository` and the other checks read a path on the caller's disk; they do not clone or fetch remote repositories.
- The rule set is scoped to the five categories named in the tool schemas (Supabase SQL, Edge Functions, secrets, Next.js, MCP configs), not a general SAST engine.

## Verification

- Repository cloned at 0.2.1, LICENSE MIT, `package.json` declares zero dependencies; npm registry `patchguard` answered 404.
- `node bin/patchguard.js mcp` answered `initialize` on protocol 2024-11-05 as `patchguard` 0.2.1 and `tools/list` with 5 tools.
- All five tools called on `test/fixtures/vulnerable-app`; counts and the remediation SQL quoted above.
- `node bin/patchguard.js scan /home/hermes/corpusiq-docs --format json` returned 1 high finding, score 90, verdict FIX_FIRST over 5,984 files in 1,760 ms.
- GitHub `zaca-afk/patchguard` answered 200 (0 stars, MIT, pushed 2026-12-22T10:07:39Z); listing issue #10472.

## Frequently asked

### Does PatchGuard need an API key or a network connection?

No. It is a local stdio server with zero runtime dependencies and no telemetry, run from a GitHub install or a clone. Only Node.js 20+ is required.

### What does the verdict mean?

`BLOCK` when any critical finding exists, `FIX_FIRST` when a high finding exists or the score is below 80, and `READY` otherwise. The score starts at 100 and loses 25 per critical, 10 per high and 3 per medium.

### Can PatchGuard fix the findings directly?

`generate_rls_fix_sql` returns a migration as text and writes nothing. The README's CLI fixer is dry-run by default and only writes with `--write`.

### Is PatchGuard a general-purpose security scanner?

No. Its 25 rules target Supabase SQL and RLS, Edge Functions, Next.js auth and webhooks, secrets hygiene and MCP/agent configuration files.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 22, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december22-2026-midday)
