---
title: "Apideck API Skills - 146 Connector Unified API Setup"
description: "apideck-libraries/api-skills: 1,122 installs across 96 listings; skills for the Apideck Unified API across CRM, accounting, HRIS and file connectors."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/api-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "unified api", "crm", "accounting", "connectors"]
---

# Apideck API Skills - Setup Guide

**Source:** [apideck-libraries/api-skills](https://www.skills.sh/apideck-libraries/api-skills) via skills.sh - 1.1K combined installs across 96 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [apideck-libraries/api-skills](https://github.com/apideck-libraries/api-skills), 5 stars, Apache-2.0 license, branch main, last pushed 2026-12-05, not archived. 543 SKILL.md files in a 1121-file tree. Under skills/<name>/, one meta-skill plus an SDK skill per language and a connector skill per downstream service, backed by a connectors manifest.

**Category:** Unified API Skills - one method set across CRM, accounting, HRIS, ATS, file storage, issue tracking and ecommerce connectors.

**Quality Tier:** 🟡 Yellow - the sampled skills are Pass on the trust and socket scanners with Snyk Warn cells and no Fail verdict.

Agents that touch business systems usually end up with one integration per vendor. Apideck s skill set encodes the opposite: a single Unified API with one method set, where switching from Salesforce to HubSpot to Pipedrive is a change to the `serviceId` string. The repository ships the skills that teach an agent that model - `apideck-unified-api` as the front door, an SDK skill per language (Node, Python, Java, .NET, Go, PHP, REST), plus codegen, migration, connector-coverage and portman skills - alongside per-connector skills such as `quickbooks` and `netsuite`.

The README counts 163 connectors in the manifest and groups them by unified API: accounting, HRIS, ATS, file storage, issue tracking, ecommerce and CRM. Because connectors are added server-side, new vendors become available without a code change, which is the compounding argument for the abstraction. The trial path is a 30-day free window with no credit card, and every skill is installable on its own through the skills CLI.

## Installation

```bash
# The front-door meta-skill teaches the unified model
npx skills add apideck/api-skills --skill apideck-unified-api

# Add the SDK skill for your language
npx skills add apideck/api-skills --skill apideck-node

# Add only the connectors you use
npx skills add apideck/api-skills --skill salesforce --skill quickbooks
```

Install `apideck-unified-api` first: the README positions it as the routing model the other skills assume. Connector skills are additive, so a CRM-only project can stay at three skills rather than the full set.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| apideck-best-practices | 37 | Cross-cutting guidance on pagination, field mapping, rate limits and error handling in the unified model. |
| apideck-node | 33 | The Node SDK surface and idioms for calling unified APIs from TypeScript or JavaScript. |
| apideck-rest | 31 | Raw REST calls against the unified API when you are not using an SDK. |
| apideck-connector-coverage | 30 | Work out which connectors support the fields and operations a use case needs. |
| apideck-python | 24 | The Python SDK surface for unified API calls. |
| apideck-codegen | 23 | Generate typed clients and mappings from the API specification. |
| apideck-portman | 22 | Port existing direct vendor integrations onto the unified model. |
| apideck-java | 21 | The Java SDK surface for unified API calls. |
| apideck-unified-api | 20 | The front door: how the unified model, serviceId switching and shared method sets fit together. |
| apideck-migration | 20 | Migration path from per-vendor integrations to the unified API. |
| apideck-dotnet | 20 | The .NET SDK surface for unified API calls. |

The remaining 85 indexed listings range from 8 to 19 installs.

## Why This Matters for Hermes Agents

For a Hermes agent, a unified API changes what one skill install can promise. Instead of learning Salesforce s object model, then HubSpot s, then Pipedrive s, the agent learns one method set and passes a different connector identifier. The connector-coverage skill is the honest counterweight: it makes the agent check whether the connector you picked actually exposes the field you need before it writes the integration. The accounting and HRIS groups are the deepest, which matches where business operators actually hurt - the same invoice or employee record copied into three systems by hand.

## Usage

| You say | What happens |
|---|---|
| "List contacts from HubSpot" | apideck-node calls crm.contacts.list with serviceId hubspot. |
| "Move this integration from Salesforce to Pipedrive" | apideck-migration changes the serviceId and flags unsupported field mappings. |
| "Does the Xero connector support attachments?" | apideck-connector-coverage checks the manifest and reports the gap. |
| "Generate a typed client for our accounting calls" | apideck-codegen produces the client and field mappings. |
| "Which connectors do we need for payroll data?" | apideck-unified-api maps the use case onto the HRIS group. |
| "Call the API from Python without an SDK" | apideck-rest gives the request shape for the unified endpoint. |

## Verification

```bash
# Confirm the meta-skill landed
ls ~/.claude/skills/apideck-unified-api/SKILL.md
# Read the unified model contract
curl -s https://raw.githubusercontent.com/apideck-libraries/api-skills/main/skills/apideck-unified-api/SKILL.md | head -n 12
# Check the connector manifest
curl -s https://raw.githubusercontent.com/apideck-libraries/api-skills/main/connectors/manifest.json | head -n 20
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| apideck-best-practices | Pass | Pass | Pass |
| apideck-node | Pass | Pass | Pass |
| apideck-rest | Pass | Pass | Pass |
| apideck-connector-coverage | Pass | Pass | Pass |
| apideck-python | Pass | Pass | Pass |
| apideck-codegen | Pass | Pass | Pass |
| apideck-portman | Pass | Pass | Pass |
| apideck-java | Pass | Pass | Pass |
| apideck-unified-api | Pass | Pass | Pass |
| apideck-migration | Pass | Pass | Pass |
| apideck-dotnet | Pass | Pass | Pass |
| apideck-go | Pass | Pass | Warn |
| quickbooks | Pass | Pass | Warn |
| apideck-php | Pass | Pass | Pass |
| netsuite | Pass | Pass | Warn |
| exact-online-nl | Pass | Pass | Warn |
| apideck-mcp | Pass | Pass | Warn |
| sharepoint | Pass | Pass | Warn |
| salesforce | Pass | Pass | Warn |
| sage-intacct | Pass | Pass | Warn |

Of the 60 sampled cells, 52 are Pass, 8 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 1,122 combined installs across 96 indexed listings; 5 GitHub stars; Apache-2.0; last pushed 2026-12-05. Counts drift over time.
- Every skill needs an Apideck account and API key; the README describes a 30-day trial with no credit card, after which usage is a paid service.
- Connector coverage is uneven per unified API: field support differs by vendor, and the skill tells the agent to check rather than assume.
- The skills document the integration surface, not your data model; mapping decisions remain yours.
- Last push was 2026-12-05, so the SDK surface is current but moves quickly; pin the skill version you install.
- Five GitHub stars: the repository is young even though the API behind it is established.

## Related

- [Unified Skills - Multi-System Connector Suite Setup](/hermes/skills/catalog/wecom-unified-skills-setup)
- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install apideck-unified-api before any SDK or connector skill; it is the model the rest assume.
- Ask connector-coverage before you design a workflow around a vendor: unsupported fields are the usual surprise.
- Keep the connector list narrow; each skill adds context and most projects touch three or four systems.
- Use portman when migrating an existing per-vendor integration rather than rewriting it from the SDK skill.
- Re-verify the manifest when a new connector appears: availability is server-side and needs no code change.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
