---
title: "Hono Skills - Official Agent Skills Setup"
description: "honojs/skills: 7,238 combined installs across 3 indexed listings, the official Hono agent skills for Hono CLI and hono/jsx."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hono-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "hono", "hono jsx", "cloudflare workers"]
---

# Hono Skills - Setup Guide

**Source:** [honojs/skills](https://www.skills.sh/honojs/skills) via skills.sh - 7,238 combined installs across 3 indexed listings.

**GitHub:** [honojs/skills](https://github.com/honojs/skills), 22 stars, MIT license, branch main, last pushed 2026-10-15, not archived. 3 SKILL.md files under `skills/<name>/` in a 7-file tree.

**Category:** Framework Skills - official agent skills for the Hono web framework.

**Quality Tier:** 🟡 Yellow. All 3 skills sampled across 3 scanners: 8 Pass, 1 Warn, 0 Fail. Snyk returned a Warn on hono.

honojs/skills is the official agent skill set for Hono, the lightweight JavaScript and TypeScript web framework that runs on Cloudflare Workers, Deno, Bun, and Node. It ships three skills today - hono, hono-jsx, and hono-void - each a plain Markdown SKILL.md that carries inline API knowledge so an agent can build Hono apps without stopping to look up routing, middleware, JSX, or validation signatures.

The three skills split the surface cleanly: hono covers the core framework and lets the agent exercise requests through the Hono CLI (`hono request`), hono-jsx handles server-rendered UI with `jsxRenderer`, Vite, and client components through `hono/jsx/dom` while explicitly rejecting React, and hono-void checks Void apps, which are built on Hono. The README notes that more Hono-ecosystem skills are planned, so this is a small, focused official set rather than a broad collection.

## Installation

```bash
# Add the official Hono skill set (skills.sh form)
npx skills add honojs/skills

# Claude Code: add the marketplace, then install a skill
/plugin marketplace add honojs/skills
/plugin install hono@hono

# Install the Hono CLI the skills lean on
npm install -D @hono/cli
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hono | 5,259 | Inline Hono API reference and request testing via `hono request`, covering routing, middleware, JSX, validation, RPC, and streaming. |
| hono-jsx | 1,123 | Server-rendered UI with `hono/jsx` via jsxRenderer and Vite, with client components through `hono/jsx/dom`. No React. |
| hono-void | 856 | Check and test a Void app with Hono CLI: page data, page actions, validation errors, and local DB reset. |

The repository ships exactly these three skills; the README notes that more Hono-ecosystem skills are planned.

## Why This Matters for Hermes Agents

For a Hermes agent this is a focused, official capability layer for the Hono stack. `npx skills add honojs/skills` pulls the three skills in, and each is a plain SKILL.md with YAML frontmatter, so the agent can read the contract directly before acting. The hono skill keeps the agent grounded with inline API reference for routing, context, middleware, JSX, validation, RPC, streaming, and helpers, and it turns request testing into a one-liner via `hono request` rather than a manual curl round-trip. hono-jsx matters most when a project's tsconfig sets `jsxImportSource` to `hono/jsx`: the skill steers the agent to `jsxRenderer`, Vite, and `hono/jsx/dom` and away from React, which prevents the agent from silently introducing React into a Hono codebase. hono-void gives the agent a way to inspect a Void app's pages, page actions, validation errors, and local DB through the CLI. The only dependency the set assumes is the Hono CLI itself, installed as a devDependency, so activation is cheap to verify.

## Usage

| You say | What happens |
|---|---|
| "Build a Hono app with routing and middleware" | hono provides inline API reference and lets the agent test routes with `hono request`. |
| "Add a server-rendered page to this Hono project" | hono-jsx builds it with jsxRenderer and Vite, without reaching for React. |
| "Check this Void app's page actions" | hono-void inspects page data, actions, and validation errors via the Hono CLI. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/hono/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/honojs/skills/main/skills/hono/SKILL.md | head -n 5

# Confirm the tree the README describes
curl -s https://raw.githubusercontent.com/honojs/skills/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hono | Pass | Pass | Warn |
| hono-jsx | Pass | Pass | Pass |
| hono-void | Pass | Pass | Pass |

Of the 9 sampled cells, 8 are Pass, 1 is Warn, and 0 are Fail, so review hono before enabling it.

## Limitations

- Snapshot data, verified 2026-12-04: 7,238 combined installs across 3 indexed listings; 22 GitHub stars; MIT license; last pushed 2026-10-15. Counts drift over time.
- The set is small by design: exactly three skills (hono, hono-jsx, hono-void), with more Hono-ecosystem skills planned in the README.
- The skills assume the Hono CLI is installed as a devDependency (`@hono/cli`); request testing and inspection lean on it.
- hono carries a Snyk Warn verdict, so vet it before production use.

## Related

- [Hono Skill Setup](/hermes/skills/catalog/hono-skill-setup) - the standalone Hono skill guide for the same framework.
- [Cloudflare Skills Setup](/hermes/skills/catalog/cloudflare-skills-setup) - Hono commonly runs on Cloudflare Workers.
- [Elysia Skills Setup](/hermes/skills/catalog/elysiajs-skills-setup) - another JavaScript web framework skill set for comparison.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole set with `npx skills add honojs/skills`, then install the Hono CLI once with `npm install -D @hono/cli`.
- Add hono-jsx only when the project's tsconfig sets `jsxImportSource` to `hono/jsx`; it tells the agent to skip React.
- Use `hono request` to exercise routes without leaving the workspace.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
