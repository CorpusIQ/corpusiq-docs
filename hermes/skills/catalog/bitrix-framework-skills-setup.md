---
title: "Bitrix Framework Skills - 1C-Bitrix D7 Setup"
description: "Setup guide for bxmaximum/bitrix-framework-skills: 21.4K combined installs across 53 listings; D7 ORM, modules and Bitrix24 skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bitrix-framework-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "1c-bitrix", "bitrix24", "php", "d7 orm"]
---

# Bitrix Framework Skills - 1C-Bitrix D7 Setup

**Source:** [bxmaximum/bitrix-framework-skills](https://www.skills.sh/bxmaximum/bitrix-framework-skills) via skills.sh - 21.4K combined installs across 53 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 88 stars, MIT license, `main` branch, last pushed 2026-12-10. Fifty-three skills sit under `skills/<name>/SKILL.md` with per-skill `rules/` topic files; plugin manifests for Claude Code, Codex, Antigravity and Cursor (Grok Build) live in the repo root.

**Category:** 1C-Bitrix D7 and Bitrix24 development

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 52 Pass, 7 Warn, 1 Fail.

bxmaximum/bitrix-framework-skills is a 53-skill suite for the 1C-Bitrix D7 framework, maintained by the BXMax community. Its purpose is to stop agents writing legacy 1C-Bitrix code (CIBlockElement::GetList, raw SQL string building, globals like $USER and $APPLICATION) and steer them toward the D7 canon: ORM, controllers, DI services, CSRF and permission checks, and tagged cache. The Russian-language README frames the skills as rules for writing code under `/local/`, not as an official Bitrix manual.

The suite covers the full platform surface: ORM and database work, modules, cache, events, infoblocks, catalog and online store, plus Bitrix24 (REST API, CRM, tasks, portal customization) and server environments (BitrixEnv 9 and Docker). Skills install through `npx skills` or as a plugin for Claude Code, Codex, Antigravity and Cursor (Grok Build).

## Installation

Install the full set in your project root:

```bash
npx skills add bxmaximum/bitrix-framework-skills --skill '*'
```

Or a single skill (PHP skills depend on the shared `bitrix-framework` rules, so add it too):

```bash
npx skills add bxmaximum/bitrix-framework-skills --skill bitrix-framework bitrix-orm
```

Claude Code can install it as a plugin from the marketplace:

```text
/plugin install bitrix-framework-skills --marketplace bxmaximum/bitrix-framework-skills
```

The repo is also packaged as a plugin for Codex, Antigravity and Cursor (Grok Build). Skills land in `.agents/skills/` (and `.claude/skills/` for Claude Code); each skill keeps its details in a `rules/` folder that the agent opens only when a task touches that topic.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bitrix-orm | 527 | D7 ORM via DataManager: query(), entities, collections, relations and batch writes. |
| bitrix-security | 525 | Code security and untrusted-data checks: rights, CSRF, XSS, SQL, SSRF, uploads, JWT, encryption. |
| bitrix-project-structure | 519 | Code placement under /local and class loading: php_interface, Loader::includeModule, PSR-4, Composer. |
| bitrix-iblocks | 514 | Infoblocks: CIBlock, CIBlockElement, ORM element classes by API_CODE, sections, properties, rights. |
| bitrix-modules | 512 | Building own modules in /local/modules: CModule, install/uninstall, tables, handlers, agents, settings. |
| bitrix-caching | 512 | Data and HTML cache: Data\Cache, TaggedCache, ManagedCache, keys, TTL and tag invalidation. |
| bitrix-catalog | 496 | Trade catalog: ProductTable, SKU offers, Model\Price, stores and stock levels. |
| bitrix-cms-basics | 491 | Classic CMS: sites, templates, pages, menus, PageNavigation and user field types. |
| bitrix-events | 490 | D7 Event/EventManager and legacy handlers: publishing, handling, cancellation, signatures. |
| bitrix-database | 482 | SQL outside the ORM: Connection, SqlHelper, SqlExpression, transactions, locks and DDL. |
| bitrix-sale | 476 | Online store: Basket, Sale\Order, payments, delivery, shipments, discounts, coupons, reservation. |
| bitrix-result-and-errors | 470 | Service contracts: Main\Result, Error, ErrorCollection and stable error codes. |
| bitrix-performance | 470 | Composite (createFrame, StaticArea), dynamic areas and cluster read replicas. |
| bitrix-logger | 470 | PSR-3 logging: Diag\FileLogger, LoggerFactory, log formats and secret protection. |
| bitrix-highloadblock | 469 | Highload blocks: HighloadBlockTable, compileEntity, dictionaries, UF fields, relations, rights. |
| bitrix-background-jobs | 468 | Deferred work: CAgent, cron, Application::addBackgroundJob and Messenger queues, retries and errors. |
| bitrix-datetime | 467 | Dates: Type\Date, Type\DateTime, input parsing, culture format, timezones and DatetimeField. |
| bitrix-console-commands | 467 | bitrix.php CLI: make:* generators, orm:annotate, custom Symfony Console commands and JSON output. |

The remaining 35 indexed listings range from 12 to 465 installs.

## Why This Matters for Hermes Agents

1C-Bitrix is a large, legacy-heavy PHP platform where an unguided agent reliably falls back to the old API because that is what most training data and tutorials show. These skills give the agent the D7 canon so it produces maintainable, cache-aware, permission-checked code instead of legacy patterns that technically run but do not hold up.

The suite is organized by domain, not by tool, so an agent picks the right skill by task: ORM work opens bitrix-orm, a store task opens bitrix-sale, a cache question opens bitrix-caching. Each skill's `rules/` folder splits the topic into small files the agent opens on demand, keeping context light.

For builders and operators, the coverage matters: one source spans the framework, the Bitrix24 cloud (REST, CRM, tasks, portal), and server environments (BitrixEnv 9, Docker), so a single install covers most 1C-Bitrix delivery work a team repeats. The maintainers verify examples against real kernels with a bundled `tools/verify-skills.php` runner, which is a stronger signal than a pile of unchecked snippets.

## Usage

| You say | What happens |
|---|---|
| "Write a D7 query for news elements" | bitrix-orm and bitrix-iblocks guide a DataManager query() with collections and cache, not CIBlockElement::GetList. |
| "Create a module in /local/modules" | bitrix-modules walks the CModule structure, install/uninstall handlers, tables and autoload. |
| "Add tagged cache to this component" | bitrix-caching applies TaggedCache and ManagedCache with TTL and tag invalidation rules. |
| "Secure this form against CSRF and XSS" | bitrix-security checks rights, CSRF tokens, XSS, SQL and SSRF patterns on untrusted input. |
| "Set up a cron agent in the background" | bitrix-background-jobs selects CAgent, cron or Application::addBackgroundJob with retry and error handling. |
| "Call the Bitrix24 CRM from outside" | bitrix24-rest-api covers webhooks, OAuth, batch, limits and REST 3.0 for the Bitrix24 cloud. |
| "Run a make:* generator from the CLI" | bitrix-console-commands shows bitrix.php generators, orm:annotate and custom Symfony Console commands. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/bxmaximum/bitrix-framework-skills/main/skills/bitrix-orm/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bitrix-orm | Pass | Pass | Pass |
| bitrix-security | Pass | Pass | Warn |
| bitrix-project-structure | Pass | Pass | Pass |
| bitrix-iblocks | Pass | Pass | Warn |
| bitrix-modules | Pass | Pass | Pass |
| bitrix-caching | Pass | Pass | Warn |
| bitrix-catalog | Pass | Pass | Warn |
| bitrix-cms-basics | Pass | Pass | Warn |
| bitrix-events | Pass | Pass | Pass |
| bitrix-database | Pass | Pass | Pass |
| bitrix-sale | Pass | Pass | Warn |
| bitrix-result-and-errors | Pass | Pass | Pass |
| bitrix-performance | Pass | Pass | Pass |
| bitrix-logger | Pass | Pass | Pass |
| bitrix-highloadblock | Pass | Pass | Pass |
| bitrix-background-jobs | Pass | Pass | Pass |
| bitrix-datetime | Pass | Pass | Pass |
| bitrix-console-commands | Pass | Pass | Fail |
| bitrix-request-response | Pass | Pass | Pass |
| bitrix-routing | Warn | Pass | Pass |

The sample covers 20 of 53 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 21,407 combined installs across 53 indexed listings; 88 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- Security verdicts cover only 20 of 53 indexed listings; the other 33 are unverified by this snapshot. bitrix-console-commands carries one Snyk Fail, bitrix-routing carries a Gen Agent Trust Hub Warn, and six skills (bitrix-security, bitrix-iblocks, bitrix-caching, bitrix-catalog, bitrix-cms-basics, bitrix-sale) each carry a Snyk Warn.
- The README and skill bodies are in Russian; agents that do not handle Russian well still benefit from code and API examples, but prose guidance may be lost.
- Install counts are concentrated in the top twenty skills; long-tail listings such as bitrix-env (13) and bitrix-env-docker (12) carry little community signal on their own.
- Base patterns target Bitrix main 23.0+; newer APIs are marked `Since` with an older-kernel fallback, so agent output should be checked against the target kernel version.

## Related

- [Laravel Agent Skills - Official Laravel Collection](/hermes/skills/catalog/laravel-agent-skills-setup)
- [Webconsulting Skills - 140 Skill TYPO3 and PHP Setup](/hermes/skills/catalog/webconsulting-skills-setup)
- [Spatie Guidelines - Laravel and PHP Standards](/hermes/skills/catalog/spatie-guidelines-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always add `bitrix-framework` alongside any selective PHP skill install; it carries the shared `/local/`, D7, DI and version rules.
- Install `bitrix24-rest-api` separately if you only need client-side cloud REST, and skip the full framework surface.
- Let the agent open one profile skill plus the `bitrix-framework` canon rather than loading all 53 skills into context.
- The official Bitrix24 REST docs MCP (`claude mcp add --transport http b24-dev-mcp https://mcp-dev.bitrix24.com/mcp`) pairs well with these skills for live API reference.
- Run `php tools/verify-skills.php --files-only` from the repo to sanity-check structure and PHP syntax before trusting examples on your kernel.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
