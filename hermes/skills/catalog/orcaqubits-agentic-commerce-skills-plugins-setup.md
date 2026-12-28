---
title: "OrcaQubits Agentic Commerce Skills and Plugins Setup"
description: "orcaqubits/agentic-commerce-skills-plugins: 1.7K combined installs across 94 listings; agentic commerce plugins for UCP, ACP, AP2, A2A and WebMCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/orcaqubits-agentic-commerce-skills-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "agentic commerce", "ucp", "a2a", "ecommerce"]
---

# OrcaQubits Agentic Commerce Skills - Setup Guide

**Source:** [orcaqubits/agentic-commerce-skills-plugins](https://www.skills.sh/orcaqubits/agentic-commerce-skills-plugins) via skills.sh - 1.7K combined installs across 94 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 44 stars, MIT license, `main` branch, last pushed 2026-12-10, one plugin per folder with `skills/<name>/SKILL.md` plus `dist/` conversions for Antigravity, Codex, Cursor, Gemini and OpenClaw, 3,606 files.
**Category:** Agentic commerce protocols and platforms (UCP, ACP, AP2, A2A, WebMCP, MPP, x402, TAP, plus Magento 2, BigCommerce, Shopify, WooCommerce, Salesforce Commerce, Medusa, Saleor and Spree)
**Quality Tier:** 🟡 Yellow. 20 of 94 sampled skills, 3 scanners each: 50 Pass, 10 Warn, 0 Fail.

orcaqubits/agentic-commerce-skills-plugins is a collection of agentic commerce plugins and skills for AI coding assistants, built and maintained by OrcaQubits AI (Rohit Bajaj and Julekha Khatun). It covers the open protocols that let agents negotiate, purchase and fulfill on a user's behalf: UCP, ACP, AP2, A2A, WebMCP, MPP, x402 and TAP.

Alongside the protocols sit commerce-engine plugins for Magento 2, BigCommerce, Shopify, WooCommerce, Salesforce Commerce, Medusa, Saleor and Spree. Each plugin ships an expert subagent, auto-invoked skills and lifecycle hooks, with implementation details fetched from the latest specification at code time.

## Installation

One-line skills install via skills.sh:

```bash
npx skills add orcaqubits/agentic-commerce-skills-plugins
```

The README recommends installing complete plugins from a marketplace instead, because skills-only installers leave out the scripts, references and templates many skills use:

```bash
/plugin marketplace add OrcaQubits/agentic-commerce-skills-plugins
/plugin install ucp-agentic-commerce@agentic-commerce
/plugin install commerce-agent-workflows@agentic-commerce
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| node-backend | 32 | Build Node.js backends for commerce apps: Express or Fastify servers, OAuth, JWT verification, API proxy and webhook handling. |
| js-modern | 29 | Write modern JavaScript and TypeScript (ES6+, async/await, modules, types) for themes, apps and headless storefronts. |
| graphql-dev | 28 | Write GraphQL queries, mutations and subscriptions with fragments, code generation, TypedDocumentNode and error handling. |
| bc-api-rest | 25 | Use BigCommerce REST APIs (V2 and V3): auth, rate limiting, pagination, filtering, batch operations and error handling. |
| bc-api-graphql | 23 | Use the BigCommerce GraphQL Storefront API: queries, mutations, auth tokens, customer impersonation and cart operations. |
| ts-modern | 22 | Write modern TypeScript for Medusa v2: DML type inference, service generics, container typing and module interfaces. |
| magento-performance | 22 | Optimize Magento 2 performance: Varnish full page cache, Redis, indexer tuning, JS and CSS optimization and profiling. |
| bc-stencil | 22 | Build BigCommerce Stencil themes: Handlebars templates, front matter, theme objects, SCSS and the Stencil CLI. |
| bc-catalog | 22 | Work with the BigCommerce catalog: products, variants, options, categories, brands, metafields and bulk operations. |
| shopify-themes | 21 | Develop Shopify themes: Online Store 2.0, sections and blocks, settings schema, Dawn and Theme Check. |
| shopify-performance | 21 | Optimize Shopify performance: Liquid rendering, assets, CDN, Core Web Vitals, Hydrogen caching and image optimization. |
| bc-widgets | 21 | Build BigCommerce widgets and Script Manager: widget templates, placements, Page Builder and script injection. |
| bc-setup | 21 | Set up a BigCommerce development environment: Stencil CLI, API credentials, sandbox stores, Catalyst and dev tools. |
| bc-headless | 21 | Build headless BigCommerce with Catalyst (Next.js), GraphQL Storefront API, server APIs and embedded checkout. |
| bc-checkout | 21 | Customize BigCommerce checkout: Checkout SDK, embedded checkout, server-side API, custom UI and extensions. |

The remaining 79 indexed listings range from 14 to 20 installs.

## Why This Matters for Hermes Agents

Agentic commerce is a young, fast-moving space where protocol details change between spec versions, and writing code against a stale schema fails at checkout time. This suite encodes the stable conceptual knowledge (roles, state machines, mandates, flows) into skills and forces implementation details to be fetched live, so a Hermes agent cites the spec version it built against instead of guessing.

The commerce-engine plugins matter for the same reason: Magento, BigCommerce, Shopify, WooCommerce, Salesforce Commerce, Medusa, Saleor and Spree each have their own idioms, and a generic agent writes generic, subtly broken storefront code. These skills route the agent to the right platform pattern.

Safety is built in as hooks rather than prose: async secret detection catches hardcoded keys, payment tokens and PCI data, and the Magento, Shopify and other CLI protection hooks block destructive commands before they run.

## Usage

| You say | What happens |
|---|---|
| "Add a BigCommerce GraphQL storefront" | Loads bc-api-graphql and bc-headless for storefront queries, auth tokens and Catalyst. |
| "Fix slow Magento page loads" | Loads magento-performance for Varnish, Redis and indexer tuning. |
| "Write a Node backend for my commerce app" | Loads node-backend for Express servers, OAuth and webhook processing. |
| "Customize BigCommerce checkout" | Loads bc-checkout for the Checkout SDK and embedded checkout. |
| "Optimize my Shopify storefront" | Loads shopify-performance for Core Web Vitals and asset delivery. |
| "Stand up a new BigCommerce project" | Loads bc-setup for the Stencil CLI, credentials and sandbox stores. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/orcaqubits/agentic-commerce-skills-plugins/main/bigcommerce-commerce/skills/node-backend/SKILL.md | head -8
```

After installing a plugin, run `/plugin` in Claude Code and check the Installed tab, and run `/agents` to see the expert subagents such as `ucp-agentic-commerce:ucp-expert`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| node-backend | Pass | Pass | Pass |
| js-modern | Pass | Pass | Pass |
| graphql-dev | Pass | Pass | Warn |
| bc-api-rest | Pass | Pass | Pass |
| bc-api-graphql | Pass | Pass | Warn |
| ts-modern | Pass | Pass | Pass |
| magento-performance | Pass | Pass | Warn |
| bc-stencil | Pass | Pass | Warn |
| bc-catalog | Pass | Pass | Warn |
| shopify-themes | Pass | Pass | Pass |
| shopify-performance | Pass | Pass | Warn |
| bc-widgets | Pass | Pass | Pass |
| bc-setup | Pass | Pass | Warn |
| bc-headless | Pass | Pass | Warn |
| bc-checkout | Pass | Pass | Warn |
| magento-testing | Pass | Pass | Pass |
| bc-webhooks | Pass | Pass | Pass |
| bc-testing | Pass | Pass | Pass |
| bc-customers | Pass | Pass | Pass |
| bc-channels | Pass | Pass | Warn |

The sample covers 20 of 94 indexed listings, with 50 Pass, 10 Warn and 0 Fail across the three scanners. All 10 Warn cells land on Snyk. The other 74 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 1,652 combined installs across 94 indexed listings; 44 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- Only 20 of the 94 indexed listings carry a sampled security verdict; the other 74 are unreviewed here.
- `npx skills add` installs skills only; the plugins' scripts, references and templates need the marketplace or plugin-dir install paths.
- Some plugin hooks require Python in PATH, and the CLI protection hooks block destructive commands on Magento, Shopify and other platforms.
- A few listing names (js-modern, node-backend, ts-modern, graphql-dev) are shared across several commerce plugins, so a single listing name does not name one unique plugin.

## Related

- [WooCommerce Skills - Store Operations via REST API Setup](/hermes/skills/catalog/woocommerce-skill-setup)
- [Commerce Engine Skills - Ecommerce Storefront Setup](/hermes/skills/catalog/commercengine-skills-setup)
- [Eden E-Commerce Skills - Cursor Orchestration Setup](/hermes/skills/catalog/eden-ecommerce-skills-setup)
- [AFA DTC Skills - Ecommerce Operator Setup](/hermes/skills/catalog/afa-dtc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install complete plugins rather than skills-only; `npx skills add` drops scripts, references and templates.
- Install only the plugins a job needs; too many skills makes some hosts shorten skill descriptions.
- Use the marketplace installer and `/plugin` to browse, install, enable and disable plugins.
- Check the Errors tab in `/plugin` when skills or hooks do not load.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
