---
title: "KIVA Agent Skills - KIVACORE Platform Skill Library"
description: "kivacore/agent-skills: 3.1K combined installs. AI agent skills and developer guides for building and managing the KIVACORE (Docyrus) platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kivacore-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "platform skills", "low-code", "api development"]
---

# KIVA Agent Skills - Setup Guide

**Source:** [kivacore/agent-skills](https://www.skills.sh/kivacore/agent-skills) via skills.sh - 3.1K combined installs across 55 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [kivacore/agent-skills](https://github.com/kivacore/agent-skills) - 13 stars, no license file, branch main, last pushed 2026-11-28; skills live under `skills/<name>/SKILL.md` with a `references/` folder each, plus seven packaged `.skill` bundles under `packages/`.

**Category:** Platform skill suite - KIVACORE (Docyrus) API, CLI, data-source, automation and design skills for AI agents and developers

**Quality Tier:** 🟡 Yellow - Warns but no Fails across the 20 sampled listings (seven Snyk Warn cells), and the repository publishes no license file.

KIVA Agent Skills is a library of instructions and reference materials for AI agents and developers working with the KIVACORE platform, which the repository and the skills.sh index now describe as the Docyrus ecosystem. The suite centralizes the knowledge needed to manage the platform, integrate with its API, and build React applications on top of it, and it installs with a single npx command. The top listings are docyrus-* skills covering API development, the kiva CLI, data sources, automations, ACL, DSQL queries, webforms and template design.

The skills.sh index lists 55 listings at 3,080 combined installs, split across two brand names: 30 docyrus-* listings carrying the installs, and 25 legacy kiva-* listings at 2 installs each. The repository tree and README still use kiva-* directory names and the KIVA/KIVACORE branding, while the index, the repo description and the system base agent name ("Docy") point at the Docyrus name, so the same suite is indexed under both. Three indexed listings (docyrus-app-dev, docyrus-architect and docyrus-app-ui-design) have no matching directory in the current tree.

## Installation

The README installs the whole suite with one command:

```bash
npx skills add kivacore/agent-skills
```

Each skill is a SKILL.md plus a references/ folder, so you can also clone the repo and read the skills directly:

```bash
git clone --depth 1 https://github.com/kivacore/agent-skills.git
ls skills/
```

The tree also ships a second set of meta skills (brainstorming, requesting and receiving code review, using and writing skills) under .agents/skills/ and .claude/skills/, which are not part of the skills.sh index.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| docyrus-api-dev | 929 | Integrate with the KIVACORE API using the @kivacore/api-client and @kivacore/signin packages. |
| docyrus-cli-app | 881 | Drive the platform from the terminal with the kiva CLI: auth, data records, schema management and API requests. |
| docyrus-platform | 325 | Platform architecture and building-block reference, plus a router into the dedicated design, CLI and API skills. |
| docyrus-api-doctor | 95 | Post-implementation checklist that flags bugs, performance issues and code quality problems in KIVACORE API code. |
| docyrus-app-dev | 87 | Indexed only; no matching directory in the current repo tree (no kiva-app-dev counterpart). |
| docyrus-architect | 75 | Indexed only; no matching directory in the current repo tree. |
| docyrus-app-dev-react | 69 | Build KIVACORE React TypeScript apps end-to-end: auth, collections, queries, TanStack patterns and production UI. |
| docyrus-app-ui-design | 65 | Indexed only; no matching directory in the current repo tree. |
| docyrus-app-ai-tools | 34 | Create app-scoped AI tools for the system base agent (Docy): data_source_query, custom_query, secure_exec and client_side. |
| docyrus-print-pdf-template-design | 30 | Design, validate and test HTML/PDF export and report templates, rendered per record, with kiva studio. |
| docyrus-webform-design | 27 | Design public webforms that collect submissions into records, bound to a data source, with kiva studio. |
| docyrus-integrations-and-connectors | 27 | Discover and use integration connectors that call external APIs through managed provider auth, with kiva connect. |
| docyrus-dsql-query-design | 26 | Write, discover and run DSQL queries against logical data sources, including kiva dsql ask. |
| docyrus-email-template-design | 25 | Design, validate and test data-bound email templates with Handlebars field placeholders, via kiva studio. |
| docyrus-data-view-config-design | 25 | Configure data view layouts; the tree adds view-config-fields and workflow-examples references. |
| docyrus-data-source-design | 25 | Design, validate and test a data source (schema, fields, relations, enums, access rules) with kiva studio. |
| docyrus-automation-design | 25 | Build, validate and test automations: triggers plus action-node graphs, with kiva automation. |
| docyrus-acl-design | 25 | Design, configure and validate tenant ACL: roles, permissions, role queries and hierarchy units, with kiva acl. |

The remaining 37 indexed listings range from 2 to 24 installs, with the 25 legacy kiva-* names at 2 installs each.

## Why This Matters for Hermes Agents

This suite is a useful reference for how a vendor packages its entire platform knowledge for agents: one SKILL.md per capability, a references/ folder for deep dives, and a router skill (kiva-platform) that points an agent at the dedicated design, CLI and API skills instead of making it read everything. The install story is the simplest possible multi-runtime path, a single npx skills add with no per-skill ceremony. The kiva CLI and API client skills show how a platform can hand an agent a real, testable integration surface rather than prose alone, while the design skills (data sources, automations, ACL, DSQL, templates) model how to encode a low-code platform's configuration grammar as instructions. The naming drift is also instructive: the index uses docyrus-* while the tree still uses kiva-*, so an agent resolving an indexed skill to its file has to keep a one-to-one mapping in mind. The low install counts and the missing license file are worth weighing before adopting it as a dependency.

## Usage

| You say | What happens |
|---|---|
| "Integrate with the KIVACORE API" | Uses docyrus-api-dev for the @kivacore/api-client and @kivacore/signin packages. |
| "Drive the platform from the terminal" | Uses docyrus-cli-app for auth, data records, schema management and API requests. |
| "Build a React app on KIVACORE" | Uses docyrus-app-dev-react for auth, collections, queries, TanStack patterns and production UI. |
| "Design a data source" | Uses docyrus-data-source-design to define schema, fields, relations, enums and access rules. |
| "Set up an automation" | Uses docyrus-automation-design to build triggers and action-node graphs. |
| "Configure tenant ACL" | Uses docyrus-acl-design for roles, permissions, role queries and hierarchy units. |
| "Build a public webform" | Uses docyrus-webform-design to collect submissions into records bound to a data source. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/kivacore/agent-skills/main/skills/kiva-api-dev/SKILL.md
```

After a clone, confirm the skill directories and read one skill's references:

```bash
git clone --depth 1 https://github.com/kivacore/agent-skills.git /tmp/kiva-agent-skills
ls /tmp/kiva-agent-skills/skills/
cat /tmp/kiva-agent-skills/skills/kiva-api-dev/references/api-client.md
```

The indexed listings use docyrus-* names while the tree uses kiva-* directories; the two line up one-to-one (docyrus-api-dev is kiva-api-dev, docyrus-platform is kiva-platform) except for docyrus-app-dev, docyrus-architect and docyrus-app-ui-design, which have no tree counterpart.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| docyrus-api-dev | Pass | Pass | Pass |
| docyrus-cli-app | Pass | Pass | Pass |
| docyrus-platform | Pass | Pass | Pass |
| docyrus-api-doctor | Pass | Pass | Pass |
| docyrus-app-dev | Pass | Pass | Warn |
| docyrus-architect | Pass | Pass | Pass |
| docyrus-app-dev-react | Pass | Pass | Pass |
| docyrus-app-ui-design | Pass | Pass | Warn |
| docyrus-app-ai-tools | Pass | Pass | Pass |
| docyrus-print-pdf-template-design | Pass | Pass | Warn |
| docyrus-webform-design | Pass | Pass | Warn |
| docyrus-integrations-and-connectors | Pass | Pass | Warn |
| docyrus-dsql-query-design | Pass | Pass | Warn |
| docyrus-email-template-design | Pass | Pass | Pass |
| docyrus-data-view-config-design | Pass | Pass | Pass |
| docyrus-data-source-design | Pass | Pass | Pass |
| docyrus-automation-design | Pass | Pass | Pass |
| docyrus-acl-design | Pass | Pass | Pass |
| docyrus-tenant-brand-management | Pass | Pass | Warn |
| docyrus-project-planning | Pass | Pass | Pass |

This guide is Yellow because seven of the 20 sampled listings carry a Snyk Warn cell and none carries a Fail. The repository publishes no license file, so treat it as source-available unless the owner grants terms. 35 of the 55 indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-11-28: 3,080 combined installs across 55 indexed listings; 13 GitHub stars; no license file; last pushed 2026-11-28. Counts drift over time.
- Naming drift: the index and the repo description use "Docyrus" while the README and tree directories use "KIVA"/"KIVACORE". The table above uses the indexed docyrus-* names; in the tree they live under kiva-* directories.
- Three indexed listings (docyrus-app-dev, docyrus-architect, docyrus-app-ui-design) have no matching directory in the current tree.
- Only 20 of the 55 indexed listings carry security verdicts; the other 35 were not sampled.
- Install counts are low (the top listing has 929 installs) and 25 of the 55 listings are legacy kiva-* names at 2 installs each, so treat this as an early-stage, single-platform suite.
- No license file is published, so redistribution and commercial use terms are unclear.

## Related

- [Superpowers - Agentic Skills Framework Setup](/hermes/skills/catalog/superpowers-setup)
- [Medusa Agent Skills - Official Ecommerce Platform Setup](/hermes/skills/catalog/medusa-agent-skills-setup)
- [Bagisto Agent Skills - Official Ecommerce Platform Setup](/hermes/skills/catalog/bagisto-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole suite with npx skills add kivacore/agent-skills, then read individual SKILL.md files instead of pulling the entire library at once.
- Keep the name mapping in mind: docyrus-* index names line up one-to-one with kiva-* directories when you look a skill up in the tree.
- Use kiva-platform as the router: it points an agent at the dedicated design, CLI and API skills rather than forcing it to read the whole catalog.
- Treat the .agents/skills and .claude/skills meta skills (brainstorming, code review, skill writing) as a bonus layer that is not tracked in the install index.
- Re-check the skills.sh security pages before production use; seven of the 20 sampled listings carry a Snyk Warn.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
