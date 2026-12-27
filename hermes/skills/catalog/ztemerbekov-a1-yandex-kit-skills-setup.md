---
title: "A1 Yandex KIT Skills - Store Management for AI Setup"
description: "ztemerbekov/a1-yandex-kit-skills: 0.9K combined installs across 12 listings; natural-language Yandex KIT store management skills for AI clients."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ztemerbekov-a1-yandex-kit-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "ecommerce", "yandex", "store operations"]
---

# A1 Yandex KIT Skills - Setup Guide

**Source:** [ztemerbekov/a1-yandex-kit-skills](https://www.skills.sh/ztemerbekov/a1-yandex-kit-skills) via skills.sh - 0.9K combined installs across 12 indexed listings; first seen Dec 26, 2026 (evening sweep)

**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-12-22, eight skills under `skills/` (`skills/a1-yandex-kit*/SKILL.md`) plus `.claude/skills/verify/SKILL.md`, 251 files.

**Category:** Yandex KIT e-commerce store operations (catalog, orders, promotions, store, webhooks)

**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 25 Pass, 8 Warn, 3 Fail.

ztemerbekov/a1-yandex-kit-skills lets an AI client manage a Yandex KIT store from natural-language instructions in Claude, Cursor, Codex and other apps. The agent reads the store's current state, changes it only on an exact command, and reports a verified result. Skills split the surface into catalog, orders, promotions, store resources, webhooks and a launch readiness check, plus a setup skill that connects or reconnects the store by token.

The repo also ships a TypeScript MCP server exposing 118 tools plus generic search and schema access to all 209 Yandex KIT API operations, published as the `mcp-yandex-kit` npm package. Three indexed listings (a1-yandex-kit-catalog-doctor, a1-yandex-kit-promo-launcher, a1-yandex-kit-operator) carry no matching directory in the current tree and are not described in the README.

## Installation

Install the skill package, then run the setup skill to connect your store:

```bash
npx skills@latest add ztemerbekov/a1-yandex-kit-skills -y
```

In Codex, invoke the setup skill directly:

```text
$a1-yandex-kit-setup
```

In Claude Code the slash form is `/a1-yandex-kit-skills:a1-yandex-kit-setup`; in other apps pick the skill with that name from the command list. The installer checks the environment and token, connects the store and makes a first call. Refresh later with `npx skills update`. Marketplace installs are available for Codex, Cursor and Claude Code, and a standalone MCP server runs via `npx` on Node 20.11+.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| a1-yandex-kit | 88 | Core guide to the Yandex KIT API: auth, base URL, rate limits, error contract, pagination and offline spec search. |
| a1-yandex-kit-store | 82 | Store-level resources: profile, warehouses, users, geo regions, file uploads, redirects, news and alerts. |
| a1-yandex-kit-promotions | 82 | Create and edit discounts, promocodes and gifts from natural-language commands. |
| a1-yandex-kit-orders | 82 | View and export orders, build payment links and shipping documents. |
| a1-yandex-kit-catalog | 82 | Check products, update prices and stock, and attach media and documents to cards. |
| a1-yandex-kit-webhooks | 81 | Subscribe HTTPS endpoints to order, payment and delivery events and manage the signing secret. |
| a1-yandex-kit-launch-check | 78 | Readiness check before opening: find blockers and list what still needs confirming. |
| a1-yandex-kit-catalog-doctor | 78 | Indexed listing with no matching directory in the current repo tree; not described in the README. |
| a1-yandex-kit-promo-launcher | 77 | Indexed listing with no matching directory in the current repo tree; not described in the README. |
| a1-yandex-kit-operator | 77 | Indexed listing with no matching directory in the current repo tree; not described in the README. |
| a1-yandex-kit-setup | 73 | Connect or reconnect a Yandex KIT store to the current AI client, including Russian voice transcripts. |
| verify | 19 | Verify changes to the a1-yandex-kit-setup helper CLI at its real surface, including the no-network sandbox. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Store operations are exactly the kind of task where an agent needs guardrails: reads must be free, writes must be gated, and every change must be verified. This kit encodes those rules, so a Hermes agent checks orders and catalog on request but only mutates prices, stock or promos on an exact command, then reads the change back and reports what it could not fully verify. That makes it a safer pattern for agents that touch a live production store.

The MCP server underneath matters for builders too: 118 typed tools plus generic search over all 209 API operations means the agent can reach anything the API exposes without a bespoke skill per endpoint. The tradeoff is scope: every change lands in the working store, there is no test mode, and the agent does not auto-rollback, so operators should keep the no-repeat-on-uncertain-result behavior in mind.

## Usage

| You say | What happens |
|---|---|
| "What needs attention in my store? Check orders and catalog" | Loads the domain skills and reports risks, marking anything it could not fully verify. |
| "Raise all product prices by 20%" | Loads a1-yandex-kit-catalog, applies the change from your command and verifies the result. |
| "Export last week's orders to CSV with date, amount and status" | Loads a1-yandex-kit-orders and returns the export with its coverage noted. |
| "Create promocode SMPT10, 10% off everything for September" | Loads a1-yandex-kit-promotions and creates the promo, checking the final terms and status. |
| "Is the store ready to open?" | Loads a1-yandex-kit-launch-check and reports blockers and unverified steps. |
| "Attach these seven PDFs to the right products" | Loads a1-yandex-kit-catalog and a1-yandex-kit-store, matches documents to cards by SKU and reports ambiguous ones. |

## Verification

Confirm the core skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ztemerbekov/a1-yandex-kit-skills/main/skills/a1-yandex-kit/SKILL.md | head -8
```

After installing, run the setup skill and confirm it reports a successful connection before issuing store commands.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| a1-yandex-kit | Pass | Pass | Warn |
| a1-yandex-kit-store | Pass | Pass | Warn |
| a1-yandex-kit-promotions | Pass | Pass | Pass |
| a1-yandex-kit-orders | Pass | Pass | Fail |
| a1-yandex-kit-catalog | Pass | Pass | Warn |
| a1-yandex-kit-webhooks | Pass | Pass | Fail |
| a1-yandex-kit-launch-check | Pass | Pass | Warn |
| a1-yandex-kit-catalog-doctor | Pass | Pass | Warn |
| a1-yandex-kit-promo-launcher | Pass | Pass | Warn |
| a1-yandex-kit-operator | Pass | Pass | Warn |
| a1-yandex-kit-setup | Pass | Warn | Fail |
| verify | Pass | Pass | Pass |

The sample covers 12 of 12 indexed listings, with 25 Pass, 8 Warn and 3 Fail across the three scanners. The three Fail cells land on a1-yandex-kit-orders, a1-yandex-kit-webhooks and a1-yandex-kit-setup (all Snyk); a1-yandex-kit-setup also carries a Socket Warn.

## Limitations

- Snapshot data, verified 2026-12-26: 899 combined installs across 12 indexed listings; 3 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- Every change lands in the working store; there is no test store or sandbox mode and no automatic rollback.
- Three indexed listings (a1-yandex-kit-catalog-doctor, a1-yandex-kit-promo-launcher, a1-yandex-kit-operator) have no matching directory in the current tree.
- The agent does not watch the store continuously; it acts only when you give it a task.
- The launch readiness check is not fully automatic: payment and delivery settings need a manual review by the owner.
- Documentation and triggers are in Russian, which is the primary audience for the store.

## Related

- [Polyakov Claude Skills - Yandex Marketing and SEO Setup](/hermes/skills/catalog/artwist-polyakov-polyakov-claude-skills-setup)
- [Commerce Engine Skills - Ecommerce Storefront Setup](/hermes/skills/catalog/commercengine-skills-setup)
- [Eden E-Commerce Skills - Cursor Orchestration Setup](/hermes/skills/catalog/eden-ecommerce-skills-setup)
- [Shopify Admin Skills - Store Operations and Routines Setup](/hermes/skills/catalog/40rty-ai-shopify-admin-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always run the setup skill first and confirm the connection before issuing store commands.
- Treat a precise command as the permission to act; reads never change state, writes always re-verify.
- Ask for CSV exports with explicit fields so the agent can report coverage of what it could not fetch.
- Pass the token to the setup skill through a protected page or stdin rather than a shell command.
- Remember the agent will not blindly repeat a command whose result it could not confirm.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
