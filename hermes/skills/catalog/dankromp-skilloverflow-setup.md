---
title: "SkillOverflow - 41 SAP CAP, Fiori and BTP Agent Skills"
description: "dankromp/skilloverflow: 7.5K combined installs across 41 listings; SAP CAP, Fiori, BTP, UI5, ABAP and HANA agent skills for Claude Code and Copilot."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dankromp-skilloverflow-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "sap", "cap", "fiori", "abap"]
---

# SkillOverflow - Setup Guide

**Source:** [dankromp/skilloverflow](https://www.skills.sh/dankromp/skilloverflow) via skills.sh - 7.5K combined installs across 41 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 11 stars, Apache-2.0 license, `main` branch, last pushed 2026-08-28, one skill per folder under `skills/<slug>/SKILL.md` with a `metadata.category` field, plus `commands/`, `docs/`, `instructions/` and a `setup.sh` installer, 81 files.
**Category:** SAP development (CAP, Fiori, BTP, UI5, ABAP, integration, HANA)
**Quality Tier:** 🟠 Orange. 20 of 41 sampled skills, 3 scanners each: 47 Pass, 8 Warn, 5 Fail.

SkillOverflow is a library of 41 SAP agent skills maintained by Dan Kromp. The skills are markdown instruction files that coding agents (Claude Code, GitHub Copilot, OpenCode) load automatically on matching SAP tasks, encoding CAP, Fiori, BTP, UI5, ABAP, integration and HANA best practices so every developer gets consistent guidance without prompting for it.

The suite is organized into eight categories (cap with 22 skills, fiori 5, btp 3, ui5 4, abap 1, integration 1, hana 1, and meta 4) and ships a `setup.sh` installer that places skills globally into the home folder, keeping customer repos clean. It carries zero runtime dependencies: pure Bash and Markdown.

## Installation

SkillOverflow installs via its own setup script, not the skills CLI; the README carries no `npx skills add` command. Clone once into the home folder and run the interactive installer:

```bash
git clone https://github.com/DanKromp/skillOverflow.git ~/skillOverflow
bash ~/skillOverflow/setup.sh
```

Skip the prompts with flags such as `bash ~/skillOverflow/setup.sh --claude --categories=cap,fiori,ui5,btp`, then restart VS Code. Update later with `cd ~/skillOverflow && git pull && bash setup.sh --update`. The skills.sh listing command is `npx skills add dankromp/skilloverflow`, though the README documents setup.sh instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| abap-rap | 212 | ABAP RAP business objects: BDEF, managed/unmanaged, draft, validations, determinations and actions. |
| btp-deployment | 202 | Deploy CAP to BTP: mta.yaml, cds build, Cloud Foundry, Kyma and HDI containers. |
| fiori-annotations | 198 | Fiori Elements UI annotations: UI.LineItem, UI.Facets, UI.FieldGroup, Criticality and ValueList. |
| testing | 197 | CAP tests with cds.test, Vitest, integration tests, mocking and auth testing. |
| code-review | 192 | CAP code quality checks, anti-pattern detection and structured review. |
| btp-service-bindings | 191 | BTP service bindings: VCAP_SERVICES, cds bind, hybrid testing and Kyma ServiceBinding. |
| btp-destinations | 191 | BTP Destination Service: OAuth2ClientCredentials, OAuth2JWTBearer, principal propagation and Cloud Connector. |
| fiori-flexible-programming | 190 | Fiori Elements flexible programming: building blocks, extension points and controller extensions. |
| performance | 189 | CAP performance: N+1 queries, SELECT projections, streaming and HANA optimization. |
| cap-mcp-server | 189 | SAP MCP Server and UI5/Fiori MCP tooling for AI agent integration. |
| cds-modeling | 188 | CDS entities, aspects, associations, compositions and projections. |
| security-auth | 185 | CAP security: @requires, @restrict, XSUAA, IAS and row-level authorization. |
| fiori-tools | 185 | Fiori tooling: Application Generator, Page Editor and Guided Development. |
| fiori-elements-floorplans | 185 | Floorplan selection, manifest.json, List Report, Object Page and ALP. |
| ui5-testing | 184 | SAPUI5 testing: wdi5, WebdriverIO, OPA5, page objects, QUnit and UIVeri5 migration. |
| ui5-data-binding | 184 | SAPUI5 OData V4 data binding: list binding, context binding, $batch and side effects. |
| observability-telemetry | 184 | CAP observability: cds.log, @cap-js/telemetry, Cloud Logging and OpenTelemetry. |
| cap-plugins | 184 | CAP first-party plugins: change-tracking, audit-logging, attachments and notifications. |

The remaining 23 indexed listings range from 172 to 183 installs.

## Why This Matters for Hermes Agents

SAP development carries a lot of context that is easy to get wrong: CDS modeling rules, Fiori annotations, authorization patterns and BTP service wiring all have specific, version-sensitive conventions. SkillOverflow packages that knowledge as small, task-scoped skills a Hermes agent loads only when a prompt matches, so the agent gets the exact SAP convention instead of improvising it.

The suite is layered on purpose: an instruction file loads every session for the critical rules that must always apply, slash commands force-load a skill on demand, and auto-loaded skills are the convenience layer. That design means a wrong guess never silently drops the baseline rules.

For builders maintaining many customer repos, the global install model matters: skills live once in the home folder and every project picks them up, keeping repositories clean. The zero-runtime-dependency design also keeps the supply-chain surface small, which matters when the skills run inside a customer's SAP toolchain.

## Usage

| You say | What happens |
|---|---|
| "Add a Products entity with currency and associations" | Loads cds-modeling and guides CDS entities, aspects and projections. |
| "Review this CAP service handler" | Loads code-review and returns a structured quality check with anti-pattern findings. |
| "Set up a BTP destination with OAuth" | Loads btp-destinations and applies OAuth2ClientCredentials or principal propagation patterns. |
| "Write E2E tests for our UI5 app" | Loads ui5-testing and scaffolds wdi5 or OPA5 tests with page objects. |
| "Deploy this app to BTP" | Loads btp-deployment and walks through mta.yaml, cds build and HDI containers. |
| "Add authorization to this service" | Loads security-auth and applies @requires and @restrict with XSUAA scopes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dankromp/skilloverflow/main/skills/cds-modeling/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dankromp/skilloverflow/main/skills/cap-mcp-server/SKILL.md | head -8
```

After installing, run `bash ~/skillOverflow/setup.sh --status` to confirm the symlinks are healthy.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| abap-rap | Pass | Pass | Fail |
| btp-deployment | Pass | Pass | Warn |
| fiori-annotations | Pass | Pass | Warn |
| testing | Pass | Pass | Pass |
| code-review | Pass | Pass | Fail |
| btp-service-bindings | Pass | Pass | Fail |
| btp-destinations | Pass | Pass | Warn |
| fiori-flexible-programming | Pass | Pass | Pass |
| performance | Pass | Pass | Pass |
| cap-mcp-server | Pass | Warn | Fail |
| cds-modeling | Pass | Pass | Pass |
| security-auth | Pass | Pass | Pass |
| fiori-tools | Pass | Pass | Warn |
| fiori-elements-floorplans | Pass | Pass | Pass |
| ui5-testing | Pass | Pass | Pass |
| ui5-data-binding | Pass | Pass | Pass |
| observability-telemetry | Pass | Pass | Warn |
| cap-plugins | Pass | Pass | Warn |
| remote-services | Pass | Pass | Fail |
| fiori-navigation | Pass | Pass | Warn |

The sample covers 20 of 41 indexed listings, with 47 Pass, 8 Warn and 5 Fail across the three scanners. The five Fail cells are Snyk findings on abap-rap, code-review, btp-service-bindings, cap-mcp-server and remote-services. The other 21 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 7,533 combined installs across 41 indexed listings; 11 GitHub stars; Apache-2.0; last pushed 2026-08-28. Counts drift over time.
- Only 20 of the 41 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The skills.sh source uses lowercase dankromp/skilloverflow while the README clone URL uses DanKromp/skillOverflow casing.
- The README documents a git clone plus setup.sh workflow rather than the skills CLI, so installation differs from most catalog guides.

## Related

- [SAP Skills - BTP, CAP and ABAP Agent Suite](/hermes/skills/catalog/sap-skills-setup)
- [ABAP Skills - Agent Skills for SAP ABAP Developers](/hermes/skills/catalog/abap-skills-setup)
- [Open UX Tools - SAP Fiori Agent Skills Setup](/hermes/skills/catalog/sap-open-ux-tools-setup)
- [CAP Skills - SAP Cloud Application Programming Setup](/hermes/skills/catalog/capire-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the categories a project needs with `--categories=cap,fiori,ui5,btp`; fewer loaded skills route more reliably.
- Use the slash commands `/cap-model`, `/cap-review` and `/cap-security` to force-load a skill when auto-matching misses.
- Describe the task in SAP terms (mta.yaml, @restrict, bindList) to help auto-matching fire.
- Ask for specialized agents by name, such as `cds-modeler` or `security-reviewer`, for complex SAP tasks.
- Run `bash ~/skillOverflow/tests/smoke-test.sh` after install to verify the installation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*