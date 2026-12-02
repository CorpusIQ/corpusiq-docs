---
title: "ServiceNow Skills - Enterprise Platform Skill Library Setup"
description: "happy-technologies-llc/happy-platform-skills: 4.2K combined installs across 96 indexed listings. 184 ServiceNow platform skills across 23 categories."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/servicenow-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "servicenow", "itsm", "enterprise platform"]
---

# ServiceNow Skills - Setup Guide

**Source:** [happy-technologies-llc/happy-platform-skills](https://www.skills.sh/happy-technologies-llc/happy-platform-skills) via skills.sh - 4.2K combined installs across 96 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [Happy-Technologies-LLC/happy-platform-skills](https://github.com/Happy-Technologies-LLC/happy-platform-skills), 42 stars, Apache-2.0 license, branch main, last pushed 2026-11-09, not archived. Skills live in skills/<category>/<name>/SKILL.md across 23 categories.

**Category:** Enterprise Platform - ServiceNow skill library

**Quality Tier:** 🟡 Yellow. 12 of 96 skills sampled: 12 Pass on Gen Agent Trust Hub, 6 Pass and 6 Warn on Socket, 6 Pass and 6 Warn on Snyk.

Happy Platform Skills is Happy Technologies LLC's enterprise skill library for the ServiceNow platform, published on skills.sh. The repository ships 184 skills across 23 categories, of which 96 are indexed on skills.sh today. Each skill is packaged instructions that teach an agent a procedure or decision flow, which the README contrasts with MCP tools: "MCP = the kitchen and ingredients; Skills = the recipes."

Coverage spans administration, development, ITSM, CSM, HRSD, SecOps, GRC, reporting, and more, backed by a bundled Happy Platform MCP v6.1 contract that carries 60 live tools. The library works with Claude Code, Claude Desktop, ChatGPT, Cursor, and any agentic system that can read the skill files.

## Installation

```bash
# npm package
npm install happy-platform-skills

# skills.sh (installs every skill with full depth)
npx skills add Happy-Technologies-LLC/happy-platform-skills --all --full-depth
```

The bundled CLI exposes the catalog:

```bash
npx hps list                    # list every skill and description
npx hps search "incident"       # narrow the catalog
npx hps load itsm/incident-triage   # load a skill into your session
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| happy-platform-skills | 74 | The umbrella listing for the package: reusable enterprise platform instructions across 184 skills and 23 categories |
| automated-testing | 47 | Automated Test Framework (ATF) guidance for creating, managing, and executing automated tests |
| trend-analysis | 45 | Incident volume trends, category distribution, seasonal patterns, and predictive indicators |
| task-analysis | 45 | Analyzing task trends, spotting bottlenecks, predicting SLA breaches, and recommending workload redistribution |
| sla-analysis | 45 | SLA performance tracking with breach detection, achievement metrics, and trend analysis |
| scripted-rest-apis | 45 | Creating, securing, and testing Scripted REST APIs for custom integrations and external connectivity |
| script-includes | 45 | Developing Script Includes: class-based, client-callable (GlideAjax), inheritance patterns, and best practices |
| schema-discovery | 45 | Exploring ServiceNow table schemas, field definitions, and relationships |
| scheduled-jobs | 45 | Creating and managing scheduled jobs: run frequencies, conditional execution, performance, error handling, and debugging |
| request-fulfillment | 45 | Service catalog request processing, fulfillment workflows, and task management |
| major-incident | 45 | P1/Major incident coordination including bridge calls, stakeholder communication, and post-incident review |
| executive-dashboard | 45 | Executive KPI generation including MTTR, MTBF, resolution rates, and report data aggregation |
| data-import | 45 | ServiceNow data import with Import Sets, Transform Maps, and multiple data sources, with error handling and performance tuning |
| business-rules | 45 | Developing secure, efficient business rules with correct timing, conditions, Glide API patterns, error handling, and tests |
| application-scope | 45 | Scoped application development including application context and update set alignment |
| analytics-generation | 45 | Generating analytics dashboards and visualizations from natural language, covering PA indicators, data collectors, and widgets |
| generic-crud-operations | 45 | Generic table operations for querying, creating, updating, and reading records in any ServiceNow table |
| process-mining-insights | 45 | Process mining insights to surface inefficiencies, bottlenecks, compliance deviations, and optimization opportunities |

The remaining 78 indexed listings range from 43 to 44 installs.

## Why This Matters for Hermes Agents

Happy Platform Skills is a worked example of separating capabilities from knowledge. The repo's own framing, MCP tools as the kitchen and skills as the recipes, maps directly onto how a Hermes agent should be composed: thin tools on one side and rich procedural knowledge on the other. With 184 skills spanning every ServiceNow domain from incident triage to GRC, it is also a reference catalog for what a mature enterprise skill library looks like when it is split by category and versioned. The bundled natural-language MCP contract is a concrete pattern for keeping an agent's tool surface aligned with the skills that reference it. For anyone automating ServiceNow specifically, the library is broad enough to cover admin, development, and reporting tasks without rebuilding procedure docs from scratch. The main caution is index drift: more skills exist in the tree than are indexed on skills.sh, so install counts undercount the full library.

## Usage

| You say | What happens |
|---|---|
| "List the skills available for incident work" | npx hps search "incident" narrows the catalog to the relevant skills |
| "Load the incident triage procedure" | npx hps load itsm/incident-triage brings the procedure into the session |
| "Explore the incident table schema" | schema-discovery walks the table schema, fields, and relationships |
| "Create a scheduled job to run weekly" | scheduled-jobs supplies run frequency, conditional execution, and error handling guidance |
| "Write a Scripted REST API for this integration" | scripted-rest-apis covers creation, securing, and testing |
| "Build an executive KPI dashboard" | executive-dashboard aggregates MTTR, MTBF, and resolution rate reporting |

## Verification

After install, confirm the CLI sees the catalog:

```bash
npx hps list
```

Review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/happy-technologies-llc/happy-platform-skills/main/skills/admin/schema-discovery/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| happy-platform-skills | Pass | Warn | Warn |
| automated-testing | Pass | Pass | Pass |
| trend-analysis | Pass | Pass | Warn |
| task-analysis | Pass | Pass | Warn |
| sla-analysis | Pass | Pass | Pass |
| scripted-rest-apis | Pass | Pass | Pass |
| script-includes | Pass | Pass | Warn |
| schema-discovery | Pass | Pass | Pass |
| scheduled-jobs | Pass | Pass | Pass |
| request-fulfillment | Pass | Pass | Warn |
| major-incident | Pass | Pass | Warn |
| executive-dashboard | Pass | Pass | Pass |

No Fail verdicts were returned, but several skills carry Socket and Snyk Warns.

## Limitations

- Snapshot data, verified 2026-12-01: 4,233 combined installs across 96 indexed listings; 42 GitHub stars; Apache-2.0 license; last pushed 2026-11-09. Counts drift over time.
- Only 96 of the repo's 184 skills are indexed on skills.sh; the rest exist in the tree but carry no install count.
- Many skills describe tool usage against a live ServiceNow instance and the bundled Happy Platform MCP server, so value depends on that context being present.
- Install counts are skills.sh metrics and may not reflect actual repository usage.
- It is a knowledge library, not executable tooling: the agent must apply the procedures against a real platform.

## Related

- [Serac Skills - ServiceNow MCP Agent Guides Setup](/hermes/skills/catalog/serac-labs-serac-setup)
- [PeterHdd Agent Skills - Role-Based Engineering Setup](/hermes/skills/catalog/peterhdd-agent-skills-setup)
- [Boshu2 AgentOps Skills - AI Coding Ops Setup](/hermes/skills/catalog/boshu2-agentops-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair the skills with the Happy Platform MCP server so the procedures have live tools to act against.
- Use `npx hps search` before loading; 96 indexed skills is too many to read linearly.
- The skills are plain Markdown with YAML frontmatter, so you can lift individual SKILL.md files into your own agent skill directory.
- Keep the capabilities-vs-knowledge split in mind: install the MCP server for tools, and the skills for the procedures that use them.
- Only a sample of skills have security verdicts, so check the skills.sh security pages for any skill you plan to depend on.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
