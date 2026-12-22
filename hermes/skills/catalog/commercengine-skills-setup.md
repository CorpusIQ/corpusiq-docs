---
title: "Commerce Engine Skills - Ecommerce Storefront Setup"
description: "commercengine/skills: 0.5K combined installs across 12 listings; task-based guides for AI agents to build e-commerce storefronts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/commercengine-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "ecommerce", "storefront", "nextjs", "seo"]
---

# Commerce Engine Skills - Setup Guide

**Source:** [commercengine/skills](https://www.skills.sh/commercengine/skills) via skills.sh - 0.5K combined installs across 12 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-14, 12 skills under `skills/<name>/SKILL.md` with references (65 files).
**Category:** E-commerce development / storefront
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 32 Pass, 4 Warn, 0 Fail.

Commerce Engine Skills are task-based guides for AI agents building e-commerce storefronts on the Commerce Engine platform. Twelve skills cover the `/ce` router, SDK setup, authentication, catalog, cart and checkout, orders, analytics, webhooks, SSR patterns, custom SSR, SEO, and WebMCP agent tools, all following the Agent Skills format.

The `/ce` router skill is the entry point: it routes a storefront request to the right skill, and the README says to always start there. The README's License section states MIT, but no LICENSE file is present in the tree.

## Installation

```bash
npx skills add commercengine/skills
```

Claude Code plugin marketplace install is also available:

```bash
/plugin marketplace add commercengine/skills
/plugin install ce@commercengine/skills
```

Or clone manually:

```bash
git clone https://github.com/commercengine/skills ~/.claude/skills/commercengine
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ce-cart-checkout | 119 | Cart CRUD, checkout flow, and payments, including hosted checkout. |
| ce-orders | 91 | Order history, tracking, and returns. |
| ce-catalog | 68 | Products, variants, and categories with search and reviews. |
| ce | 39 | The router skill: routes a storefront request to the right skill. Always start here. |
| ce-setup | 39 | SDK setup and framework detection for new projects. |
| ce-auth | 37 | Authentication and user management: login, OTP, and anonymous auth. |
| ce-webhooks | 32 | Webhook events and syncing for real-time events and notifications. |
| ce-ssr-patterns | 21 | Next.js, TanStack Start, Astro, and SvelteKit SSR patterns and server functions. |
| ce-ssr | 19 | Custom SSR bindings for Nuxt and other frameworks using ssr-utils. |
| ce-nextjs-patterns | 15 | Next.js storefront patterns; no counterpart directory in the current tree (see ce-ssr-patterns). |
| ce-seo | 9 | SEO, structured data, and agent-readable content: JSON-LD, sitemaps, robots.txt, llms.txt. |
| ce-ai | 8 | WebMCP agent tools that let browser AI agents search, cart, and navigate. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

The router-first design is the lesson here. Every storefront request starts at `/ce`, which routes to the right skill, so an agent never has to guess which of twelve task guides applies. For a Hermes skill family that spans many related tasks, a single router skill with clear when-to-use boundaries is the lowest-friction entry point.

The SEO skill is directly relevant to Hermes builders: it covers JSON-LD, sitemaps, robots.txt, and llms.txt, which is exactly the agent-readable surface a modern storefront needs to be found by both search crawlers and AI agents. The analytics skill (documented in the README, in the tree but not in the index) handles RudderStack and Segment tracking with Meta and GA4 dedup.

The catalog is framework-aware, splitting SSR guidance into ce-ssr-patterns for Next.js, TanStack Start, Astro, and SvelteKit, and ce-ssr for Nuxt and custom bindings. That split means an agent gets framework-specific guidance instead of a one-size-fits-all answer.

## Usage

| You say | What happens |
|---|---|
| "Set up Commerce Engine in my Next.js app" | ce-setup detects the framework and installs the SDK. |
| "Add email OTP login" | ce-auth adds authentication and user management. |
| "Build a product listing page" | ce-catalog wires products, variants, and search. |
| "Add cart and checkout" | ce-cart-checkout builds cart CRUD and the checkout flow. |
| "Add JSON-LD and a sitemap" | ce-seo adds structured data, a sitemap, robots.txt, and llms.txt. |
| "Let AI agents add things to the cart" | ce-ai exposes WebMCP tools for browser AI agents. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/commercengine/skills/main/skills/cart-checkout/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/commercengine/skills/main/skills/seo/SKILL.md | head -12
```

After installing, confirm the skill directory landed under your agent skills directory, then set the env vars for your framework (NEXT_PUBLIC_STORE_ID and NEXT_PUBLIC_API_KEY for Next.js) from the Commerce Engine dashboard.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ce-cart-checkout | Pass | Pass | Pass |
| ce-orders | Pass | Pass | Pass |
| ce-catalog | Pass | Pass | Warn |
| ce | Pass | Pass | Pass |
| ce-setup | Pass | Pass | Pass |
| ce-auth | Pass | Pass | Pass |
| ce-webhooks | Pass | Pass | Warn |
| ce-ssr-patterns | Pass | Pass | Pass |
| ce-ssr | Pass | Pass | Pass |
| ce-nextjs-patterns | Pass | Warn | Pass |
| ce-seo | Pass | Pass | Pass |
| ce-ai | Pass | Pass | Warn |

The sample covers 12 of 12 indexed listings, with 32 Pass, 4 Warn, and 0 Fail across 36 verdict cells. Every skill Passes the Gen Agent Trust Hub; the Warns sit on Socket and Snyk. The skills drive a live storefront with API credentials, so keep the store ID and API key in environment variables and review the checkout and webhook paths before going live.

## Limitations

- Snapshot data, verified 2026-12-22: 497 combined installs across 12 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-14. Counts drift over time.
- The README states MIT in its License section, but no LICENSE file is present in the tree; treat licensing as unconfirmed until the repo adds one.
- ce-analytics is documented in the README and present in the tree but is not among the 12 indexed listings; ce-nextjs-patterns is indexed but has no counterpart directory in the current tree.
- Building a storefront needs a Commerce Engine Store ID and API key from the dashboard.
- The skills target the Commerce Engine platform; the SSR, SEO, and analytics patterns still apply to storefronts on other backends only with adaptation.

## Related

- [Anatomy Skill - Isometric SVG Explainer Setup](/hermes/skills/catalog/anatomy-skill-setup)
- [Better Auth Skills - Setup Guide](/hermes/skills/catalog/better-auth-skills-setup)
- [Astro Framework Agents - Astro Build Skills Setup](/hermes/skills/catalog/delineas-astro-framework-agents-setup)
- [Ecommerce Skill Catalog - Marketplace Scraper Skills](/hermes/skills/catalog/ecommerce-skill-catalog-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every storefront task with /ce; the router picks the right skill.
- Set the env vars for your framework (NEXT_PUBLIC_* / VITE_* / CE_*) before asking the agent to build.
- Keep llms.txt and Markdown mirrors updated via ce-seo for an agent-readable storefront.
- Prefer ce-ssr-patterns for Next.js, TanStack Start, Astro, and SvelteKit; use ce-ssr for Nuxt.
- Use the /ce slash command for agents that support it (Claude Code, OpenCode).

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
