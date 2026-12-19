---
title: "Supabase Skills - API Operations Setup for Claude Code"
description: "nice-wolf-studio/claude-code-supabase-skills: 1.5K combined installs across 5 listings; Claude Code skills for full Supabase API operations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nice-wolf-studio-claude-code-supabase-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "supabase", "database", "backend", "api"]
---

# Supabase Skills - Setup Guide

**Source:** [nice-wolf-studio/claude-code-supabase-skills](https://www.skills.sh/nice-wolf-studio/claude-code-supabase-skills) via skills.sh - 1.5K combined installs across 5 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 18 stars, no LICENSE file, `main` branch, last pushed 2025-10-20, five skills at `skills/<name>/SKILL.md` plus a shared `scripts/supabase-api.sh` helper (8 files).
**Category:** Backend / Supabase database, auth, storage, realtime and edge functions
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 11 Pass, 3 Warn, 1 Fail.

Supabase Skills for Claude Code wraps the Supabase API into five self-contained skills covering database CRUD, authentication, storage, realtime WebSocket subscriptions and edge functions. Each skill is a SKILL.md file that sources a shared `scripts/supabase-api.sh` helper, which provides `supabase_get`, `supabase_post`, `supabase_patch`, `supabase_delete` and `validate_env` functions.

The suite runs on curl and Bash 4.0+ with jq recommended, plus optional Supabase CLI, websocat or wscat, and Deno for the edge-function and realtime paths. It is meant to be used inside a project where `SUPABASE_URL` and `SUPABASE_KEY` are already exported.

## Installation

The README's install path is clone plus symlink, not the skills CLI:

```bash
git clone https://github.com/Nice-Wolf-Studio/claude-code-supabase-skills.git
cd claude-code-supabase-skills
```

Set your credentials, permanently in `~/.zshrc` or `~/.bashrc`:

```bash
export SUPABASE_URL="https://your-project.supabase.co"
export SUPABASE_KEY="your-anon-or-service-role-key"
```

Then link the skills into the global skills directory:

```bash
mkdir -p ~/.claude/skills
ln -s "$(pwd)/skills/supabase-database" ~/.claude/skills/
```

The README carries no `npx skills` line; the skills.sh listing command is `npx skills add nice-wolf-studio/claude-code-supabase-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| supabase-edge-functions | 364 | Deploy and manage Supabase Edge Functions: invoke serverless functions, deploy new functions, and manage deployments. |
| supabase-realtime | 329 | Subscribe to realtime changes over WebSockets: database changes, presence tracking and broadcast messaging. |
| supabase-auth | 324 | Manage authentication and users: sign up, sign in, sign out, password resets and user management. |
| supabase-database | 301 | Database CRUD over the REST API: query, insert, update, delete, filters, ordering, pagination and RPC calls. |
| supabase-storage | 199 | Manage Supabase Storage: upload, download, list and delete files in buckets, plus public and signed URLs. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Supabase exposes five distinct surfaces, database, auth, storage, realtime and edge functions, each with its own API shape. These skills turn that surface area into a set of focused recipes an agent can load on demand instead of holding the whole Supabase docs in context. A Hermes agent gets the same value: one skill per surface, each grounding the exact endpoint and method.

The shared helper script is the pattern to copy. Five skills avoid duplication by sourcing one `supabase-api.sh` that centralizes request handling and environment validation, so the per-skill files stay short and the security-relevant key handling lives in one place. For an agent that must call a REST API repeatedly, a single-file helper plus per-domain SKILL.md files is a clean, auditable structure.

## Usage

| You say | What happens |
|---|---|
| "Query my users table" | supabase-database issues a GET to `/rest/v1/users` with select and filter parameters. |
| "Create a new user account" | supabase-auth signs the user up via `/auth/v1/signup`. |
| "Upload a file to my avatars bucket" | supabase-storage uploads to the bucket with the apikey and bearer headers. |
| "Listen for changes on my posts table" | supabase-realtime opens a WebSocket subscription for INSERT, UPDATE and DELETE events. |
| "Invoke my process-payment function" | supabase-edge-functions POSTs to the deployed function endpoint. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Nice-Wolf-Studio/claude-code-supabase-skills/main/skills/supabase-database/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Nice-Wolf-Studio/claude-code-supabase-skills/main/skills/supabase-auth/SKILL.md | head -8
```

After installing, source `scripts/supabase-api.sh` and run `validate_env` to confirm the environment variables are set before any request.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| supabase-edge-functions | Warn | Pass | Pass |
| supabase-realtime | Fail | Pass | Warn |
| supabase-auth | Pass | Pass | Pass |
| supabase-database | Pass | Pass | Warn |
| supabase-storage | Pass | Pass | Pass |

The sample covers all 5 indexed listings. Three of five carry Pass across all three scanners; supabase-realtime carries a Gen Agent Trust Hub Fail plus a Snyk Warn, and supabase-database carries a Snyk Warn. The skills read and write your Supabase data with the keys you export, so use the anon key for client-side work and the service-role key only for admin operations.

## Limitations

- Snapshot data, verified 2026-12-18: 1,517 combined installs across 5 indexed listings; 18 GitHub stars; no LICENSE file; last pushed 2025-10-20. Counts drift over time.
- The README states "MIT License" but the tree has no LICENSE file, so licensing is unconfirmed.
- The README carries no `npx skills` line; install is by git clone plus symlinks, or via the skills.sh listing command.
- Requires Bash 4.0+ and curl, with jq recommended; realtime needs websocat or wscat, and edge functions need the Supabase CLI and Deno.
- supabase-realtime carries a Gen Agent Trust Hub Fail; review the WebSocket handling before production use.

## Related

- [DarkMatter Claude Mods - Operations Skills Collection Setup](/hermes/skills/catalog/darkmatter-claude-mods-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Export `SUPABASE_URL` and `SUPABASE_KEY` in your shell profile so every skill finds them without prompting.
- Use the anon key for client operations and the service-role key only for admin tasks; the service role bypasses row-level security.
- Source `scripts/supabase-api.sh` before calling the helper functions; `validate_env` checks the variables are set.
- Enable row-level security in the Supabase dashboard and set bucket size limits before shipping.
- Install jq for readable JSON responses and the Supabase CLI for edge-function deploys.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
