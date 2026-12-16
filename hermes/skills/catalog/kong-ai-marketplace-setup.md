---
title: "Kong AI Marketplace - Konnect Gateway Skills Setup"
description: "kong/ai-marketplace: 901 combined installs across 21 listings; Kong Konnect gateway, Terraform, and control-plane skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kong-ai-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "kong", "konnect", "api gateway"]
---

# Kong AI Marketplace - Setup Guide

**Source:** [kong/ai-marketplace](https://www.skills.sh/kong/ai-marketplace) via skills.sh - 0.9K combined installs across 21 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-10-27, plugin-first layout with skills under `plugins/kong-konnect/skills/`.
**Category:** Kong Konnect / API gateway and control-plane operations
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

`kong/ai-marketplace` is the contributor-facing source for Kong's portable agent skills and `kong-konnect` MCP configuration. The repo is in tech preview and uses a plugin-first layout: root marketplace manifests advertise installable plugin packages, and the first shipped package is `plugins/kong-konnect/`.

End users normally consume these skills through marketplace catalogs, plugin bundles or shared-skill installers rather than reading the repo directly. The skills span Kong Konnect control planes, the AI Gateway, decK and kongctl declarative tooling, Terraform providers, Dev Portal design, and Konnect observability and billing.

## Installation

The README points to the install guide at `docs/install/README.md` (with per-tool pages for Claude Code, Cursor, Codex and other tools) and the skills list at `docs/skills.md`. The Skill Install Notes give the command for the whole repo and for a single skill:

```bash
npx skills add kong/ai-marketplace
npx skills add kong/ai-marketplace --skill gateway-plugin-datakit
```

Update an installed skill with `npx skills update -g -y gateway-plugin-datakit` or `gh skill update gateway-plugin-datakit`. For `gh skill`, preview before install with `gh skill preview kong/ai-marketplace gateway-plugin-datakit`.

The `kong-konnect` MCP server uses OAuth by default at `https://global.mcp.konghq.com/`; skill-only installs do not require MCP authentication. CI and headless clients use a Konnect personal access token (`kpat_`) or system account token (`spat_`) in an `Authorization: Bearer` header.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deck-gateway | 57 | Manage Kong Gateway entities with decK: state files, validate/diff/sync/dump workflows and OpenAPI-derived Gateway config. |
| konnect-ai-gateway | 52 | Operate Konnect AI Gateway request flow, provider/model routing, AI Proxy behavior, prompt/response controls and LLM analytics. |
| terraform-konnect | 49 | Manage Konnect resources in Terraform: HCL, import, and plan/apply when the repo already manages Konnect that way. |
| terraform-kong-gateway | 48 | Edit or review Terraform managing self-managed Kong Gateway Admin API entities with the kong/kong-gateway provider. |
| kongctl-query | 47 | Read-only kongctl queries against Konnect: prove auth or scope, discover the right get path, and shape JSON/YAML output. |
| kongctl-declarative | 47 | Author YAML and model APIs from OpenAPI for kongctl-managed Konnect declarative repos, with plan/diff/apply/sync workflows. |
| konnect-gateway-triage | 47 | Triage Konnect Gateway control-plane and data-plane failures such as disconnected planes, missing rollout or live-state drift. |
| konnect-control-plane-bootstrap | 47 | Bootstrap new Konnect Gateway control planes: first-run topology, hosted versus self-hosted data planes, region and ownership. |
| gateway-plugin-datakit | 45 | Design or debug Kong DataKit plugin flows: node selection, DAG wiring, jq transforms, cache or vault usage and phase orchestration. |
| konnect-api-publish | 44 | Operate Konnect API publication from managed API through Catalog and Dev Portal, with audience scoping. |
| konnect-platform-router | 43 | Route broad or ambiguous Konnect requests to the owning specialist skill when the right owner is unclear. |
| konnect-observability-triage | 43 | Diagnose missing, partial, delayed or mis-scoped Konnect observability data across analytics, Explorer and Debugger. |
| konnect-app-auth | 43 | Fix Dev Portal APIs blocked by application auth strategy, registration, approval or app-credential flow issues. |
| konnect-api-catalog | 43 | Diagnose and shape Konnect API Catalog APIs, versions, specs, implementations and packages before publication. |
| konnect-access-scope | 43 | Troubleshoot Konnect operator access and visibility: authentication, wrong region, org or team, scoped roles or IdP access. |
| portal-page-design | 40 | Structure Konnect Dev Portal pages with MDC components like heroes, cards, columns, tabbed panels and callouts. |
| konnect-event-gateway | 40 | Diagnose Konnect Event Gateway request flow across listeners, hostname mapping, clusters, auth and policy evaluation. |
| technical-writing | 39 | Write task-oriented developer documentation and Dev Portal page copy in plain, active-voice prose. |

The remaining 3 indexed listings range from 18 to 37 installs.

## Why This Matters for Hermes Agents

Kong Konnect is a wide surface: control planes, the AI Gateway, decK and kongctl tooling, Terraform providers, Dev Portal pages, observability and billing. Twenty-one skills slice that surface into named ownership, and a platform-router skill forwards ambiguous requests to the right owner, so an agent is far less likely to answer from the wrong toolchain.

The skills are written with explicit do-not-use boundaries: each one states what it is not for and points to the owning skill. That discipline is what makes the suite composable, and it is a pattern builders can copy for their own multi-skill agents.

The repo also ships the kong-konnect MCP server configuration, so agents that need live Konnect data can connect through OAuth rather than scraping dashboards.

## Usage

| You say | What happens |
|---|---|
| "Route this Konnect request to the right skill" | konnect-platform-router finds the owning specialist skill for broad or ambiguous Konnect requests. |
| "Diff my Kong Gateway config before I sync it" | deck-gateway runs decK validate/diff/sync workflows over Gateway state files. |
| "Our data plane disconnected from Konnect" | konnect-gateway-triage separates attachment, network, live-state drift and traffic-path failures. |
| "Set up Terraform for our Konnect resources" | terraform-konnect manages Konnect resources in HCL with import and plan/apply. |
| "Design a Kong DataKit flow" | gateway-plugin-datakit covers node selection, DAG wiring, jq transforms and cache or vault usage. |
| "Why can't I see analytics for this control plane?" | konnect-observability-triage diagnoses missing, partial or mis-scoped observability data. |

## Verification

Probe before installing. The main SKILL.md, install guide and skills list all return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/kong/ai-marketplace/main/plugins/kong-konnect/skills/deck-gateway/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kong/ai-marketplace/main/docs/install/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/kong/ai-marketplace/main/docs/skills.md | head -20
```

Skills live under `plugins/kong-konnect/skills/<name>/SKILL.md`; most also carry a references/ folder. The repo is in tech preview, so confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deck-gateway | Pass | Pass | Pass |
| konnect-ai-gateway | Pass | Pass | Pass |
| terraform-konnect | Pass | Pass | Pass |
| terraform-kong-gateway | Pass | Pass | Pass |
| kongctl-query | Pass | Pass | Pass |
| kongctl-declarative | Warn | Pass | Pass |
| konnect-gateway-triage | Pass | Pass | Pass |
| konnect-control-plane-bootstrap | Pass | Pass | Pass |
| gateway-plugin-datakit | Pass | Pass | Pass |
| konnect-api-publish | Pass | Pass | Pass |
| konnect-platform-router | Pass | Pass | Pass |
| konnect-observability-triage | Pass | Pass | Pass |
| konnect-app-auth | Pass | Pass | Pass |
| konnect-api-catalog | Pass | Pass | Pass |
| konnect-access-scope | Pass | Pass | Pass |
| portal-page-design | Pass | Pass | Pass |
| konnect-event-gateway | Pass | Pass | Pass |
| technical-writing | Pass | Pass | Pass |
| portal-branding | Pass | Pass | Warn |
| konnect-monetization | Pass | Pass | Warn |

The sample covers 20 of 21 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 901 combined installs across 21 indexed listings; 6 GitHub stars; MIT; last pushed 2026-10-27. Counts drift over time.
- The repo is in tech preview; the layout and packaging workflows are actively evolving, and pull requests are currently limited to Kong employees.
- One indexed listing (konnect-reference-platform, 18 installs) was not among the 20 sampled by the security scanners.
- End users normally consume these skills through marketplace catalogs or plugin bundles; reading the repo directly is the contributor path.
- The kong-konnect MCP server requires OAuth (or a Konnect token for headless use); skill-only installs work without MCP authentication.
- Automatic update paths (npx skills update, gh skill update) can pull newer skill instructions and may introduce supply-chain risk.

## Related

- [Maton API Gateway Skill - Managed Auth Setup](/hermes/skills/catalog/maton-ai-api-gateway-skill-setup)
- [New API Skills - AI Gateway Management Setup](/hermes/skills/catalog/quantumnous-skills-setup)
- [9Router Skills - AI Gateway and Model Routing Setup](/hermes/skills/catalog/decolua-9router-setup)
- [MuleSoft DX Skills - Anypoint Integration Setup](/hermes/skills/catalog/mulesoft-dx-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use konnect-platform-router to route broad Konnect requests to the owning skill when multiple surfaces are involved.
- Install a single skill with `--skill` rather than the whole repo when you only need one workflow.
- Preview before installing with `gh skill preview kong/ai-marketplace <skill>`.
- Treat auto-update paths with care; they can pull newer skill instructions silently.
- Read docs/install/README.md for the per-tool install page (Claude Code, Cursor, Codex, other tools) that matches your host.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
