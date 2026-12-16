---
title: "Shopify App Skills - Remix and Polaris Setup"
description: "tamiror6/shopify-app-skills: 0.5K combined installs across 4 listings; Shopify Remix app patterns, Admin GraphQL and Polaris Web Components."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tamiror6-shopify-app-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "shopify", "remix", "polaris", "graphql"]
---

# Shopify App Skills - Setup Guide

**Source:** [tamiror6/shopify-app-skills](https://www.skills.sh/tamiror6/shopify-app-skills) via skills.sh - 0.5K combined installs across 4 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 38 stars, MIT license, `master` branch (not `main`), last pushed 2026-02-06, skills at `skills/<name>/SKILL.md`.
**Category:** Shopify app development (Remix, Prisma, Polaris)
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

`tamiror6/shopify-app-skills` ships four agent skills for building Shopify apps on the modern stack: Remix (React Router) with `@shopify/shopify-app-remix`, Prisma, Polaris, and the Shopify Admin GraphQL API. The skills cover Admin GraphQL calls, frontend-backend communication, Built for Shopify (BFS) quality standards and Polaris Web Components for App Home.

The skills work with any agent that supports the Agent Skills format, including Cursor, Claude Code, Cline, Windsurf and GitHub Copilot.

## Installation

The README documents a single install command:

```bash
npx skills add tamiror6/shopify-app-skills
```

Each skill lives at `skills/<name>/SKILL.md` on the `master` branch; no per-skill install flags are documented.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shopify-polaris-web-components | 214 | Build App Home UI with Polaris Web Components (s-* custom elements such as s-page, s-section, s-stack, s-box and s-button). Not for embedded apps, and not @shopify/polaris React. |
| shopify-built-for-shopify | 111 | Enforce Built for Shopify (BFS) quality standards while building, reviewing or auditing Shopify apps. |
| shopify-admin-graphql | 107 | Execute Shopify Admin API calls via GraphQL in Remix apps, including queries, mutations, throttling and retries. |
| shopify-app-api-patterns | 75 | Frontend-backend communication patterns in Remix apps: loaders and actions, authenticated requests, and session and authentication in routes. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

These skills encode the gotchas of the current Shopify app stack so an agent does not rediscover them. The most valuable is the App Home distinction: App Home surfaces require Polaris Web Components (s-* custom elements), while embedded apps use @shopify/polaris React, and the two are not interchangeable.

Admin GraphQL in Remix apps has real failure modes (client setup, throttling and retries, loaders and actions, authenticated requests, session auth) that the two API skills spell out as patterns rather than leaving the agent to improvise.

Built for Shopify is an app-store quality bar with its own checklist; a skill that enforces BFS during development means the app passes review sooner.

## Usage

| You say | What happens |
|---|---|
| "Build an App Home page" | shopify-polaris-web-components guides the s-* custom elements for the App Home surface. |
| "Query orders and customers from my Remix app" | shopify-admin-graphql provides Admin GraphQL query and mutation patterns with throttling and retries. |
| "Wire my frontend to backend data" | shopify-app-api-patterns provides loader/action and authenticated-request patterns. |
| "Is my app Built for Shopify compliant?" | shopify-built-for-shopify audits the app against BFS quality standards. |
| "Handle session auth in my routes" | shopify-app-api-patterns covers session and authentication handling in Remix routes. |

## Verification

Probe the skills before installing; both SKILL.md files return 200 on the `master` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/tamiror6/shopify-app-skills/master/skills/shopify-admin-graphql/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/tamiror6/shopify-app-skills/master/skills/shopify-polaris-web-components/SKILL.md | head -12
```

All four skills live under `skills/<name>/SKILL.md` on `master`. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shopify-polaris-web-components | Pass | Pass | Pass |
| shopify-built-for-shopify | Pass | Pass | Pass |
| shopify-admin-graphql | Pass | Pass | Pass |
| shopify-app-api-patterns | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings.

All four sampled skills pass all three scanners (Gen Agent Trust Hub, Socket and Snyk); no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-16: 507 combined installs across 4 indexed listings; 38 GitHub stars; MIT; last pushed 2026-02-06. Counts drift over time.
- The default branch is `master`, not `main`; keep `master` in any raw fetch URL.
- The repo was last pushed 2026-02-06, so the patterns may lag newer Shopify API and Polaris changes.
- The skills target the modern stack (Remix, Prisma, Polaris); apps on older stacks or Liquid themes are out of scope.
- Four skills only; there is no whole-suite installer beyond the single `npx skills add` command.

## Related

- [Shopify Admin Skills - Store Operations and Routines Setup](/hermes/skills/catalog/40rty-ai-shopify-admin-skills-setup)
- [Shopify Development - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/shopify-development-setup)
- [Liquid Skills - Shopify Theme Standards and A11y Setup](/hermes/skills/catalog/liquid-skills-setup)
- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Remember the App Home rule: use Polaris Web Components for App Home, and @shopify/polaris React only for embedded apps.
- Run shopify-built-for-shopify during development, not just before submission, so BFS issues surface early.
- Use shopify-admin-graphql for throttling and retry patterns instead of hand-rolling GraphQL client logic.
- Keep `master` as the branch in any clone or raw fetch; the README's own links point at `master`.
- Re-check the skills for drift against newer Shopify API changes before relying on them in a long-running app.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
