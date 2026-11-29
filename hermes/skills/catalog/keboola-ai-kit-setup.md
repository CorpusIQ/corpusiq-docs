---
title: "Keboola AI Kit - Setup Guide"
description: "keboola/ai-kit: 5.7K combined installs. Keboola prompt and agent plugin library for components, data apps, semantic layer and security."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/keboola-ai-kit-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "keboola", "data apps", "semantic layer"]
---

# Keboola AI Kit - Setup Guide

**Source:** [keboola/ai-kit](https://www.skills.sh/keboola/ai-kit) via skills.sh - 5.7K combined installs across 32 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [keboola/ai-kit](https://github.com/keboola/ai-kit) - 17 stars, MIT license, branch main, last pushed 2026-11-27; skills live under `plugins/<plugin>/skills/<name>/SKILL.md` with commands, agents and evals beside each plugin.

**Category:** Keboola plugin suite - Python component development, data apps, semantic layer, Power BI migration and row-level security

**Quality Tier:** 🟠 Orange - three of the 20 sampled listings carry a Snyk Fail (dataapp-development, semantic-layer, mcp-data-app) with Warn cells on seven others; re-check the security pages on skills.sh before production use.

Keboola AI Kit (repository keboola/ai-kit, published to the Claude Code plugin marketplace as keboola/claude-kit) is Keboola's central prompt and agent library for building on the Keboola Connection platform. It uses a plugin-based architecture: seven plugins under `plugins/` cover Python component development (component-developer), data app development and deployment (dataapp-developer), project management and review (keboola-cli), Keboola-managed Git (keboola-git), Power BI to semantic layer migration (powerbi-to-sl), row- and column-level security (rls-toolkit), and semantic layer tooling (sl-toolkit).

The skills.sh index lists 32 skills at 5,736 combined installs. Each skill is a SKILL.md under `plugins/<plugin>/skills/<name>/` with `references/` and `templates/` beside it, plus per-plugin commands and review agents. One plugin, kbagent, is an external entry published by this marketplace but sourced from the separate keboola/cli repository, so its skills live outside this tree.

## Installation

Install the whole kit with the skills tool:

```bash
npx skills add keboola/ai-kit
```

Or add the Claude Code plugin marketplace and enable the plugins you need:

```bash
/plugin marketplace add keboola/claude-kit
/plugin install component-developer
```

The other plugin IDs are dataapp-developer, keboola-cli, keboola-git, powerbi-to-sl, rls-toolkit and sl-toolkit; kbagent installs the same way via `/plugin install kbagent`. Some commands and plugins need MCP servers, so run `/mcp` to authenticate when a command reports missing MCP tools.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| get-started | 343 | Mandatory init workflow for new Keboola Python components: cookiecutter command, post-template cleanup, KBC_DATADIR layout and first-commit format. |
| test-component | 333 | Write and maintain component tests: datadir, unit, mock and VCR functional tests. |
| migrate-to-uv | 332 | Migrate Keboola Python components to the uv build system with deterministic dependencies and Ruff linting. |
| build-component-ui | 332 | Build Keboola config schemas (configSchema.json, configRowSchema.json): conditional fields, UI elements, sync actions and schema testing. |
| debug-component | 331 | Debug failing Keboola components via the Keboola MCP, Datadog logs, issue trackers and local reproduction. |
| keboola-context | 329 | Platform context for any component task: how Keboola runs jobs and manages configuration, state and parallelism. |
| review | 328 | Full code review of Keboola Python components covering code quality and backward compatibility. |
| develop-component | 325 | Ongoing component development: features, extractors and writers, incremental loads, schema design and Ruff. |
| component-defaults | 325 | Canonical template files (Dockerfile, pyproject.toml, push.yml) to keep components aligned with the cookiecutter. |
| dataapp-development | 318 | Build, deploy and debug Keboola apps (Streamlit or Python/JS) across the full lifecycle. |
| powerbi-to-sl | 317 | Migrate a Power BI semantic model into a Keboola semantic layer model. |
| semantic-layer | 316 | Semantic layer reference: metastore API, payload shapes, CRUD procedures and validation. |
| semantic-layer-usage | 310 | Ground SQL in a semantic model's physical mapping before building apps, queries or reports. |
| mcp-data-app | 310 | Host an MCP server as a private, single-tenant Keboola data app with client auth. |
| keboola-config | 306 | Work with Keboola project configurations: JSON configs, transformations, orchestrations and extractors. |
| keboola-git | 305 | Access Keboola-managed Git (Forgejo) repos for data apps via the kbagent CLI. |
| duckdb-transformation | 305 | Write, optimize and migrate DuckDB transformations in Keboola, including Snowflake migration. |
| rls-policies | 106 | Author and bind row- and column-level security (RLS/CLS) policies for Keboola. |

The remaining 14 indexed listings range from 2 to 32 installs.

## Why This Matters for Hermes Agents

Keboola AI Kit is a worked example of packaging a domain-specific platform suite as a plugin marketplace: every capability ships as a self-contained SKILL.md with `references/`, `templates/` and per-plugin `evals/`, so a builder can copy the layout for a vertical of their own. The get-started skill shows a strong pattern for mandatory initialization, forcing the exact cookiecutter command and post-template cleanup before any code is written, which is the kind of guardrail that prevents early mistakes from compounding. The component skills split cleanly by lifecycle stage (init, develop, build UI, test, debug, review), which makes routing predictable for an agent. The security and semantic-layer skills are worth studying for how they encode platform-specific rules, such as binding RLS policies per IdP group or grounding SQL in a semantic model's physical mapping, rather than generic advice. The external kbagent entry demonstrates a real plugin-sourcing pattern: a marketplace can pin another repo's plugin to a release tag, and the index and the tree can therefore intentionally diverge.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new Keboola Python component" | Uses get-started to run the cookiecutter template, clean up and set the first-commit format. |
| "My component job failed with exit code 2" | Uses debug-component to inspect the job and config through the Keboola MCP and reproduce locally. |
| "Review this component PR before merge" | Uses review to check code quality and backward compatibility of config schemas and state. |
| "Add tests for this extractor" | Uses test-component to set up datadir, unit and VCR functional tests. |
| "Migrate our Power BI model to the Keboola semantic layer" | Uses powerbi-to-sl to map tables and measures into semantic datasets and metrics. |
| "Deploy my Streamlit app to Keboola" | Uses dataapp-development to choose the app type, wire storage and deploy through GitHub org auth. |
| "Set up row-level security for this data app" | Uses rls-policies to author and bind RLS/CLS policies per IdP group. |

## Verification

Skills live under `plugins/<plugin>/skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/keboola/ai-kit/main/plugins/component-developer/skills/get-started/SKILL.md
curl -sL https://raw.githubusercontent.com/keboola/ai-kit/main/plugins/sl-toolkit/skills/semantic-layer/SKILL.md
```

After a clone, list the plugin directories:

```bash
git clone --depth 1 https://github.com/keboola/ai-kit.git /tmp/keboola-ai-kit
ls /tmp/keboola-ai-kit/plugins/
```

## Security

skills.sh verdicts for sampled skills (verified Nov 28 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| get-started | Pass | Pass | Pass |
| test-component | Pass | Pass | Pass |
| migrate-to-uv | Pass | Pass | Pass |
| build-component-ui | Warn | Warn | Warn |
| debug-component | Pass | Pass | Warn |
| keboola-context | Pass | Pass | Pass |
| review | Pass | Pass | Pass |
| develop-component | Pass | Warn | Pass |
| component-defaults | Pass | Warn | Pass |
| dataapp-development | Pass | Pass | Fail |
| powerbi-to-sl | Pass | Pass | Pass |
| semantic-layer | Pass | Pass | Fail |
| semantic-layer-usage | Pass | Pass | Pass |
| mcp-data-app | Pass | Warn | Fail |
| keboola-config | Pass | Pass | Pass |
| keboola-git | Pass | Pass | Warn |
| duckdb-transformation | Pass | Pass | Pass |
| rls-policies | Pass | Pass | Warn |
| dataapp-dev | Pass | Pass | Pass |
| Keboola Configuration | not parsed | not parsed | not parsed |

## Limitations

- Snapshot data, verified Nov 28 2026: 5,736 combined installs across 32 indexed listings; 17 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- The kbagent plugin is an external entry sourced from the separate keboola/cli repo, so its skills (kbagent, kbagent-cicd-migration, kbagent-promotion-pipeline) live outside this tree and are not among the 32 indexed listings.
- One indexed listing (Keboola Configuration, 29 installs) uses a space in its name instead of the slug form every other listing uses.
- Only 20 of the 32 indexed listings carry security verdicts; the remaining 12 were not sampled.
- Install counts are modest (the top listing has 343 installs), so treat this as an early-stage, Keboola-specific suite rather than a broadly adopted catalog.

## Related

- [DuckDB Skills - Local Analytics for Agents](/hermes/skills/catalog/duckdb-skills-setup)
- [Microsoft Fabric Skills - Power BI Agent Suite](/hermes/skills/catalog/microsoft-fabric-skills-setup)
- [Power BI Agentic Development - Skills and Agents Suite](/hermes/skills/catalog/power-bi-agentic-dev-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing; each is one file with frontmatter plus instructions and a references/ directory beside it.
- Use `npx skills add keboola/ai-kit` for the whole kit, then `/plugin install <name>` to enable only the plugins you need.
- Run `/mcp` when a command reports "MCP tools not available", authenticate, then re-run the command.
- The get-started skill is mandatory before writing any new component code; the other component skills assume that init already ran.
- For contributors, run `claude plugin validate .` before committing to catch frontmatter and version-consistency errors.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
