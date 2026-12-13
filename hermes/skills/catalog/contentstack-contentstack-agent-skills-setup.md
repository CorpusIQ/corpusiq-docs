---
title: "Contentstack Agent Skills - Headless CMS Setup"
description: "Setup guide for contentstack/contentstack-agent-skills: 2.1K combined installs across 36 listings; CMS, Delivery SDK, CLI, Launch, and Studio."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/contentstack-contentstack-agent-skills/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "contentstack", "headless cms", "delivery sdk"]
---

# Contentstack Agent Skills - Setup Guide

**Source:** [contentstack/contentstack-agent-skills](https://www.skills.sh/contentstack/contentstack-agent-skills) via skills.sh - 2.1K combined installs across 36 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 7 stars, MIT license, main branch, last pushed 2026-12-07. Thirty-four skills under skills/, each a SKILL.md plus references/ and scripts/ where needed, plus plugin manifests for Claude Code, Cursor, Codex, Copilot, and Gemini.

**Category:** Headless CMS development and operations (Contentstack CMS, Delivery SDK, CLI, Launch, Studio, migration)

**Quality Tier:** 🟠 Orange. 20 of 36 sampled skills, 3 scanners each: 49 Pass, 6 Warn, 5 Fail.

contentstack/contentstack-agent-skills is Contentstack's official bundle of agent skills for AI coding tools. It spans the whole product surface: CMS modeling and entry delivery, the TypeScript Delivery SDK, the csdx CLI, Launch hosting and automation, migrations, Developer Hub and Marketplace apps, Brand Kit, Personalize, Lytics, Automate, and Studio. Each skill is a self-contained instruction set in its own skills directory following the Agent Skills format.

Every plugin manifest also connects the hosted Contentstack MCP Profile Hub, so installing the plugin gives the agent the skills and OAuth-authenticated Contentstack tools together. If you only want the skills, disable the contentstack MCP server in your tool's MCP settings.

## Installation

Install with whichever tool you use; each method loads all the skills and the agent routes to the right one per request.

Claude Code:

```sh
/plugin marketplace add contentstack/contentstack-agent-skills
/plugin install contentstack-skills@contentstack-skills
```

Codex:

```sh
codex plugin marketplace add contentstack/contentstack-agent-skills
codex plugin add contentstack-skills@contentstack-skills
```

GitHub Copilot CLI:

```sh
copilot plugin marketplace add contentstack/contentstack-agent-skills
copilot plugin install contentstack-skills@contentstack-skills
```

Gemini CLI:

```sh
gemini extensions install https://github.com/contentstack/contentstack-agent-skills
```

skills CLI (any agent), installing specific skills:

```sh
npx skills add contentstack/contentstack-agent-skills --skill cms-entries
npx skills add contentstack/contentstack-agent-skills --skill cms-entries --skill cms-assets
```

Use --list to see every skill, or omit --skill to install them all.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cms-entries | 110 | Query, localize, version, and publish Contentstack entries, with CDA usage, reference expansion, pagination, and Sync API patterns. |
| cms-assets | 109 | Organize, deliver, and transform Contentstack assets: folder structure, image transformations, publishing lifecycle, and CDN behavior. |
| cms-data-modeling-best-practices | 109 | Model Contentstack content with the simplest reusable structure, from content types and references to global fields, groups, modular blocks, and JSON RTE. |
| cms-environments-publishing | 109 | Configure environments, publish content, and manage delivery and preview tokens, the Sync API, and CDN and publish queue behavior. |
| cms-taxonomy | 103 | Build hierarchical classification with Contentstack Taxonomy and filter delivery with CDA query operators. |
| cms-localization | 103 | Set up languages, fallback chains, localized and unlocalized entries, non-localizable fields, and multi-locale publishing. |
| dx-delivery-sdk | 101 | Write production-ready TypeScript against the Contentstack Delivery SDK for entries, assets, references, filtering, and Live Preview. |
| cms-workflows | 101 | Design and configure workflows and publish rules for content governance, approvals, and automation hooks. |
| cms-webhooks | 101 | Configure and consume webhooks for real-time events, including signature verification, retries, and reliable receivers. |
| cms-tokens-authentication | 100 | Choose the right authentication method and token type for frontend, backend, automation, and third-party use cases. |
| cms-roles-permissions | 99 | Design roles, permissions, teams, and token access with least-privilege guidance. |
| cms-releases | 98 | Use Releases for coordinated, atomic content deployment with staged deployment, scheduling, and webhook storm prevention. |
| cms-branches-aliases | 96 | Use branches for isolated content development and aliases for zero-downtime deployments with CI/CD integration. |
| brand-kit-assistant | 94 | Advise on Brand Kit concepts, setup, governance, and on-brand AI generation, routing API tasks to the right reference. |
| cms-variants-personalization | 94 | Use Variants and Personalize for audience-targeted content, variant groups, A/B testing, and Personalize integration. |
| developer-hub-app-architect | 92 | Turn Developer Hub and Marketplace app ideas into concrete React/TypeScript implementations. |
| launch-sync-environment-variables-from-env-example | 91 | Fetch Launch environment variables, compare them with a local .env.example, and add missing keys without printing secrets. |
| launch-trigger-and-monitor-launch-deployments | 91 | Trigger a Launch deployment, poll its status, and diagnose failures from the deployment log. |
| dx-migrate-js-to-ts-sdk | 90 | Migrate Contentstack Delivery SDK code from JavaScript to TypeScript while preserving behavior. |

The remaining 17 indexed listings range from 2 to 88 installs.

## Why This Matters for Hermes Agents

A Contentstack project surfaces many disconnected concerns: content modeling, delivery queries, roles, webhooks, releases, and hosting. These skills give a Hermes agent a router that loads only the skill matching the request, so a delivery query gets the SDK reference without dragging in the whole CMS surface. The TypeScript Delivery SDK skill is the highest-value pairing for a coding agent, since it verifies method names and chain order against the Delivery SDK Spec. For live operations, the bundled MCP Profile Hub signs in with OAuth and runs every call under the user's own roles, so there is no API key to store. The migration-companion and Studio skills cover the heaviest workflows: guided Contentful-to-Contentstack migration and end-to-end Studio builds.

## Usage

| You say | What happens |
|---|---|
| "Model my content types" | cms-data-modeling-best-practices loads the simplest reusable structure guidance before schema changes. |
| "Query my entries in TypeScript" | dx-delivery-sdk writes Delivery SDK code and verifies it against the Delivery SDK Spec. |
| "Set up webhooks for a site rebuild" | cms-webhooks loads event channels, signature verification, and reliable receiver design. |
| "Design roles and permissions" | cms-roles-permissions loads role design, teams, token capabilities, and least-privilege guidance. |
| "Migrate from Contentful" | migration-companion loads the guided Contentful-to-Contentstack migration workflow with validation scripts. |
| "Trigger a Launch deployment" | launch-trigger-and-monitor-launch-deployments triggers the deploy, polls status, and reads failure logs. |
| "Get on-brand copy for a campaign" | brand-kit-assistant loads Brand Kit concepts, governance, and on-brand AI generation. |

## Verification

Confirm the skills landed in the agent skills directory, then probe one shipped SKILL.md on the main branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/contentstack/contentstack-agent-skills/main/skills/cms-entries/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cms-entries | Pass | Pass | Pass |
| cms-assets | Pass | Pass | Pass |
| cms-data-modeling-best-practices | Pass | Pass | Warn |
| cms-environments-publishing | Pass | Pass | Warn |
| cms-taxonomy | Pass | Pass | Warn |
| cms-localization | Pass | Pass | Pass |
| dx-delivery-sdk | Pass | Pass | Fail |
| cms-workflows | Pass | Pass | Pass |
| cms-webhooks | Pass | Pass | Pass |
| cms-tokens-authentication | Pass | Pass | Pass |
| cms-roles-permissions | Pass | Pass | Pass |
| cms-releases | Pass | Pass | Pass |
| cms-branches-aliases | Pass | Pass | Warn |
| brand-kit-assistant | Pass | Pass | Fail |
| cms-variants-personalization | Pass | Pass | Warn |
| developer-hub-app-architect | Pass | Pass | Fail |
| launch-sync-environment-variables-from-env-example | Pass | Pass | Fail |
| launch-trigger-and-monitor-launch-deployments | Pass | Pass | Warn |
| dx-migrate-js-to-ts-sdk | Pass | Pass | Fail |
| cms-live-preview-visual-builder-support-assistant | Pass | Pass | Pass |

The sample covers 20 of the 36 indexed listings.

## Limitations

- Snapshot data, verified December 12, 2026: 2,134 combined installs across 36 indexed listings; 7 GitHub stars; MIT; last pushed 2026-12-07. Counts drift over time.
- Only 20 of the 36 indexed listings were sampled for security verdicts; the other 16 have no published verdicts here.
- The security sample is top-heavy: five Snyk Fail cells sit on developer-facing skills (dx-delivery-sdk, brand-kit-assistant, developer-hub-app-architect, launch-sync-environment-variables-from-env-example, dx-migrate-js-to-ts-sdk).
- Two indexed names have no exact directory match in the current tree: cms-live-preview-visual-builder-support-assistant (tree has cms-live-preview-visual-editor-support-assistant) and contentstack-migration-companion (tree has migration-companion).
- Installing any plugin manifest also connects the hosted MCP Profile Hub; disable the contentstack MCP server if you only want the skills.

## Related

- [Contentful Skills - Headless CMS Agent Setup](/hermes/skills/catalog/contentful-skills-setup)
- [Payload Skills - Headless CMS and Next.js Setup](/hermes/skills/catalog/payloadcms-payload-setup)
- [Sanity Context Skills - Structured Content Setup](/hermes/skills/catalog/sanity-context-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install specific skills with the skills CLI (--skill cms-entries) for a lean setup, or omit --skill to install everything.
- Ask "query my entries" rather than "how do I use Contentstack" so the router picks the precise delivery or SDK skill.
- Disable the contentstack MCP server in tool settings if you only need skills and want to avoid the OAuth sign-in.
- For a Contentful migration, let migration-companion drive the order and run its bundled validation scripts at each step.
- Keep the repo validator in CI (node scripts/validate.mjs) and bump every manifest version together on release.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
