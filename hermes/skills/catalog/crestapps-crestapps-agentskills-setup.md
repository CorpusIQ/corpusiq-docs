---
title: "CrestApps Agent Skills - Orchard Core and .NET Suite Setup"
description: "crestapps/crestapps.agentskills: 0.8K combined installs across 95 listings; Orchard Core and .NET AI agent skills plus MCP tooling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crestapps-crestapps-agentskills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "orchard core", "dotnet", "mcp"]
---

# CrestApps Agent Skills - Setup Guide

**Source:** [crestapps/crestapps.agentskills](https://www.skills.sh/crestapps/crestapps.agentskills) via skills.sh - 0.8K combined installs across 95 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-12-28, skills under `plugins/<plugin>/skills/<name>/SKILL.md` and `src/CrestApps.AgentSkills/<root>/<name>/SKILL.md`, 1,660 files.
**Category:** .NET and Orchard Core agent skills (AI, MCP, content, workflows, theming, tenants) with MCP tooling
**Quality Tier:** 🟢 Green. 20 of 95 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

CrestApps.AgentSkills ships shared AI agent skills and MCP tooling for .NET applications, Orchard Core solutions, CrestApps OrchardCore modules and CrestApps.Core libraries. The repository organizes its skills into three source roots: framework-only Orchard Core skills, skills for CrestApps.OrchardCore modules, and CrestApps.Core skills, with three generated plugins that mirror those roots.

Most indexed listings are Orchard Core skills covering the framework surface, from content types, GraphQL and Lucene search to theming, multi-tenancy and workflows. A smaller set covers CrestApps OrchardCore modules such as AI chat, MCP, A2A and agents. skills.sh indexes 95 listings, all at single-digit install counts.

## Installation

The skills.sh listing command is `npx skills add crestapps/crestapps.agentskills`. The GitHub README carries no skills CLI install line; it installs skills through .NET packages and agent plugin marketplaces instead:

```bash
dotnet add package CrestApps.AgentSkills.OrchardCore
```

```bash
claude plugin marketplace add CrestApps/CrestApps.AgentSkills
claude plugin install orchardcore@crestapps-agentskills
claude plugin install crestapps-orchardcore@crestapps-agentskills
claude plugin install crestapps-core@crestapps-agentskills
```

The same plugins install through Copilot CLI (`copilot plugin marketplace add CrestApps/CrestApps.AgentSkills`), and the MCP engines install as .NET packages (`dotnet add package CrestApps.AgentSkills.Mcp`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| orchardcore-widgets | 9 | Create and manage widgets with zones, layers and layer rules. |
| orchardcore-tester | 9 | Test an Orchard Core site through browser automation with playwright-cli. |
| orchardcore-seo | 9 | Configure SEO meta tags, canonical URLs, robots.txt and JSON-LD structured data. |
| orchardcore-lucene | 9 | Configure Lucene search with index profiles, queries and per-index permissions. |
| orchardcore-indexing-sources | 9 | Register indexing sources for Lucene, Elasticsearch and Azure AI Search. |
| orchardcore-graphql | 9 | Configure and use the GraphQL API with custom types, where filters and rate limiting. |
| orchardcore-flow-bagpart | 9 | Build page layouts with FlowPart and BagPart, including the Blocks Editor. |
| orchardcore-deployments | 9 | Author deployment plans and custom deployment steps with export and import. |
| orchardcore-custom-user-settings | 9 | Create custom user settings sections organized by tabs in the user editor. |
| orchardcore-ai-a2a-host | 9 | Expose AI profiles through the Agent-to-Agent protocol with agent cards. |

The remaining 85 indexed listings each carry 8 installs.

## Why This Matters for Hermes Agents

Orchard Core is a large framework, and most of its feature surface maps one-to-one onto a skill here, so a Hermes agent working in an Orchard Core or .NET codebase can pull the exact skill for the feature it is touching instead of recalling framework details from memory. Each skill lists the concrete types, permissions and recipe steps it covers, which keeps guidance version-accurate for Orchard Core 4.0.

The three-project structure separates concerns: a generic MCP skill engine any .NET app can host, a dev-time package that copies skills into `.agents/skills`, and a runtime MCP package that bundles them. That means the same skills can be consumed three ways depending on how a project is set up.

For builders who host agents inside a .NET service, the MCP layer is the notable piece: it exposes skills as MCP prompts and resources without a separate agent install. The skills themselves are written as SKILL.md files with a required name and description, so they stay portable.

## Usage

| You say | What happens |
|---|---|
| "Add a widget layer to this Orchard Core site" | Loads orchardcore-widgets and walks zones, layers and placement. |
| "Set up SEO meta tags and robots.txt" | Loads orchardcore-seo and covers SeoMetaPart and canonical URLs. |
| "Configure Lucene search" | Loads orchardcore-lucene and sets up index profiles and queries. |
| "Test this Orchard Core site in a browser" | Loads orchardcore-tester and drives playwright-cli with Auto Setup. |
| "Expose my agents over A2A" | Loads orchardcore-ai-a2a-host and publishes agent cards. |
| "Export a deployment plan" | Loads orchardcore-deployments and builds the plan and steps. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/CrestApps/CrestApps.AgentSkills/main/plugins/orchardcore/skills/orchardcore-seo/SKILL.md | head -8
```

After installing, check the skill is present under the plugin or source root and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| orchardcore-widgets | Pass | Pass | Pass |
| orchardcore-tester | Pass | Pass | Pass |
| orchardcore-seo | Pass | Pass | Pass |
| orchardcore-lucene | Pass | Pass | Pass |
| orchardcore-indexing-sources | Pass | Pass | Pass |
| orchardcore-graphql | Pass | Pass | Pass |
| orchardcore-flow-bagpart | Pass | Pass | Pass |
| orchardcore-deployments | Pass | Pass | Pass |
| orchardcore-custom-user-settings | Pass | Pass | Pass |
| orchardcore-ai-a2a-host | Pass | Pass | Pass |
| orchardcore-yessql-indexes | Pass | Pass | Pass |
| orchardcore-workflows | Pass | Pass | Pass |
| orchardcore-users-roles | Pass | Pass | Pass |
| orchardcore-url-rewriting | Pass | Pass | Pass |
| orchardcore-theming | Pass | Pass | Pass |
| orchardcore-theme-creator | Pass | Pass | Pass |
| orchardcore-tenants | Pass | Pass | Pass |
| orchardcore-templates | Pass | Pass | Pass |
| orchardcore-taxonomies | Pass | Pass | Pass |
| orchardcore-startup-code | Pass | Pass | Pass |

The sample covers 20 of 95 indexed listings, with 60 Pass, 0 Warn and 0 Fail across the three scanners; all 20 sampled skills cleared every scanner. The other 75 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-29: 770 combined installs across 95 indexed listings; 16 GitHub stars; MIT; last pushed 2026-12-28. Counts drift over time.
- Only 20 of the 95 indexed listings carry a sampled security verdict; the other 75 are unreviewed here.
- The skills.sh source name (crestapps/crestapps.agentskills) uses a dot, while the GitHub repository is CrestApps/CrestApps.AgentSkills; install and marketplace commands use the GitHub casing.
- Install counts are single digits across the board, so adoption is early and the skills are most useful inside Orchard Core and .NET projects specifically.
- The generated plugin bundles under plugins/ are rebuilt by a publish workflow; edit the source roots, not the generated copies.

## Related

- [Dotnet Artisan - .NET Engineering Skill Suite Setup](/hermes/skills/catalog/dotnet-artisan-setup)
- [Managed Code Dotnet Skills - .NET Skill Catalog Setup](/hermes/skills/catalog/managedcode-dotnet-skills-setup)
- [DevExpress Agent Skills - .NET, JS/TS and VCL Setup](/hermes/skills/catalog/devexpress-agent-skills-setup)
- [Mark Pitt Skills - Blazor, .NET and Azure Setup](/hermes/skills/catalog/markpitt-claude-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the orchardcore and crestapps-orchardcore plugins together for the full Orchard Core experience.
- Add the .NET package rather than copying files when you want skills without touching the repository.
- Pick the skill that names the exact Orchard Core feature; each SKILL.md lists its types and permissions.
- Do not edit generated plugin bundles directly; they are rebuilt by a workflow.
- For MCP hosting, register skills with AddAgentSkills or AddOrchardCoreSkills in the MCP server setup.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
