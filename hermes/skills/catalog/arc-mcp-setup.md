---
title: "ARC-1 - SAP ABAP MCP Server Setup"
description: "arc-mcp/arc-1: 7.2K combined installs across 23 indexed listings, SAP ABAP MCP server skills for explaining, migrating, and reviewing ABAP code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/arc-mcp-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "sap", "abap", "mcp"]
---

# ARC-1 - Setup Guide

**Source:** [arc-mcp/arc-1](https://skills.sh/arc-mcp/arc-1) via skills.sh - 7.2K combined installs across 23 indexed listings

**GitHub:** [arc-mcp/arc-1](https://github.com/arc-mcp/arc-1), 279 stars, MIT license, branch main, last pushed 2026-12-02, not archived. The 23 indexed skills ship as SKILL.md files under skills/ and .claude/skills/.

**Category:** SAP - ABAP development, RAP, S/4HANA clean core, and code review skills

**Quality Tier:** 🟢 Green. 10 of 23 skills sampled: 30 Pass, 0 Warn, 0 Fail verdicts across the three scanners.

ARC-1 is an enterprise-ready MCP server for SAP ABAP systems, secure by default and deployable to BTP or on premise. Its bundled skill set turns ABAP development, migration, and review work into procedures an agent can follow: explain an ABAP object with full dependency context, generate ABAP Unit tests with test doubles, scaffold complete RAP OData services, run ATC-driven S/4HANA clean-core migration, and review what actually changed in a transport.

The suite is harness-agnostic: it loads in Claude Code via a plugin install, in GitHub Copilot, VS Code, Cursor and Codex via the agent plugin, and standalone via npx skills. Skills load by description match rather than explicit naming, and each opens with the phrasings a user would actually type.

## Installation

Install the skill set from skills.sh:

```bash
npx skills add arc-mcp/arc-1
```

The Claude Code plugin installs the MCP server and all bundled SAP skills together:

```
/plugin marketplace add arc-mcp/arc-1
/plugin install arc-1@arc-1
```

For any MCP client, the server runs directly:

```bash
npx arc-1@latest --url https://your-sap-host:44300 --user YOUR_USER
```

The npx skills form comes from the skills.sh listing; the README documents the plugin and direct server installs but no separate skills-only command.

## What It Provides

| Skill | Installs |
|---|---|
| explain-abap-code | 329 |
| sap-clean-core-atc | 327 |
| sap-object-documenter | 324 |
| generate-abap-unit-test | 322 |
| sap-transport-review | 319 |
| bootstrap-system-context | 317 |
| sap-unused-code | 315 |
| migrate-custom-code | 315 |
| generate-rap-service | 314 |
| generate-rap-service-researched | 314 |
| analyze-chat-session | 313 |
| sap-transport-overview | 312 |
| generate-rap-logic | 312 |
| generate-cds-unit-test | 310 |
| debug-slow-sql | 310 |
| setup-abap-mirror | 309 |
| sap-migration-dossier | 306 |
| generate-analytics-star-schema | 306 |
| generate-cds-analytical-query | 305 |
| convert-ui5-to-fiori-elements | 298 |
| create-arc1-extension | 298 |
| modernize-ui5-app | 297 |
| migrate-segw-to-rap | 297 |

The suite covers the ABAP development lifecycle: explain objects with dependency context (explain-abap-code), generate ABAP Unit and CDS unit tests, scaffold RAP OData services, run ATC-driven clean-core migration (migrate-custom-code, sap-clean-core-atc), review transports and find unused code (sap-transport-review, sap-unused-code), and modernize legacy UI5 and SEGW artifacts (modernize-ui5-app, migrate-segw-to-rap, convert-ui5-to-fiori-elements).

All 23 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This is a production-hardened SAP development toolkit packaged as agent skills, and it is a strong reference for how to gate write access by default. The skills wrap an MCP server that is read-only unless each capability is explicitly enabled with an SAP_ALLOW_* flag, so an agent cannot run free SQL, preview tables, or write transports without an operator opting in. Each skill mirrors a specific SAP capability, including Joule's Explain Code, and hands the agent a procedure with a completion condition rather than vague advice. Because only a skill's name and description sit in context until it matches, the 23-skill surface stays cheap to browse, and adjacent tasks are separate skills an agent can chain: an explain pass feeds a clean-core audit, which feeds a migration plan.

## Usage

| You say | What happens |
|---|---|
| "Explain this ABAP class" | explain-abap-code builds the dependency graph via SAPContext and adds optional ATC quality analysis |
| "Generate unit tests for this class" | generate-abap-unit-test adds interface-based test doubles and inserts method-level tests surgically |
| "Create a RAP service for X" | generate-rap-service scaffolds the table, CDS views, behavior definition, and service binding |
| "Plan a RAP service properly first" | generate-rap-service-researched researches the system and drafts a plan for approval before writing code |
| "Migrate this Z program for S/4HANA" | migrate-custom-code runs ATC readiness checks and generates clean-core replacement code |
| "Review this transport before I ship it" | sap-transport-review diffs each object and produces a reviewable report with risk flags |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/arc-mcp/arc-1/main/skills/explain-abap-code/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| explain-abap-code | Pass | Pass | Pass |
| sap-clean-core-atc | Pass | Pass | Pass |
| sap-object-documenter | Pass | Pass | Pass |
| generate-abap-unit-test | Pass | Pass | Pass |
| sap-transport-review | Pass | Pass | Pass |
| bootstrap-system-context | Pass | Pass | Pass |
| sap-unused-code | Pass | Pass | Pass |
| migrate-custom-code | Pass | Pass | Pass |
| generate-rap-service | Pass | Pass | Pass |
| generate-rap-service-researched | Pass | Pass | Pass |

All 10 sampled skills returned Pass from all three scanners. The remaining 13 skills have no published verdicts.

## Limitations

- Snapshot data, verified 2026-12-02: 7,169 combined installs across 23 indexed listings; 279 GitHub stars; MIT license; last pushed 2026-12-02. Counts drift over time.
- Only 10 of 23 skills have published security verdicts; the remaining 13 are un-sampled.
- The skills are SAP ABAP development procedures for the ARC-1 MCP server, not standalone tooling; most require a configured, reachable SAP system.
- The README is English-only and documents the server and plugin installs, not a skills-only install; the npx skills form comes from the skills.sh listing.
- The suite is single-domain (SAP ABAP and ADT only), so it is of limited use outside an ABAP environment.

## Related

- [ServiceNow Skills - Enterprise Platform Skill Library Setup](/hermes/skills/catalog/servicenow-skills-setup)
- [DevOps Skills - Field Guide Library Setup](/hermes/skills/catalog/devops-skills-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Skills load by description match, so phrase the problem and the right skill loads rather than naming one.
- To invoke a skill deliberately, name it: "use the explain-abap-code skill."
- Data previews and freestyle SQL are off by default in ARC-1; leave the SAP_ALLOW_* flags off unless a use is explicitly approved.
- Read a skill's frontmatter description before relying on it; it states the exact phrasings that trigger it.
- Install the whole set and let composition work rather than hunting for one skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
