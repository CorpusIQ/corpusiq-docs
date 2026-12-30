---
title: "IBM watsonx.data Integration Skills - Data Flow Suite Setup"
description: "ibm/ibm-watsonx-data-integration-skills: 0.7K combined installs across 13 listings; skills for building and debugging watsonx.data integration flows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ibm-ibm-watsonx-data-integration-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "data integration", "watsonx", "datastage", "etl"]
---

# IBM watsonx.data Integration Skills - Setup Guide

**Source:** [ibm/ibm-watsonx-data-integration-skills](https://www.skills.sh/ibm/ibm-watsonx-data-integration-skills) via skills.sh - 0.7K combined installs across 13 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 1 star, Apache-2.0 license, `main` branch, last pushed 2026-12-10, one skill per folder under `agent/skills/<skill>/SKILL.md`, 133 files.
**Category:** Enterprise data integration (IBM watsonx.data integration, DataStage and StreamSets flows, pyflow authoring, parameter sets)
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 34 Pass, 5 Warn, 0 Fail.

IBM ships these skills so external AI agents can drive IBM watsonx.data integration with natural language, with the GitHub README positioning them for agents like Claude Desktop or IBM Bob. The suite covers the whole flow lifecycle: a router (di-agent-flow-lifecycle) as the entry point, two authoring backends (the DataStage SDK and pyflow), a DataStage parallel-engine knowledge base, parameter-set guidance, a bug reporter and a deep production-failure investigator.

The skills are tools over a hosted Agentic Data Integration MCP server on IBM Cloud, with ready-made MCP config files in `desktop-extension/` and a packaged bundle in `zips/`. skills.sh indexes 13 listings, but only 7 carry a SKILL.md in the current repository; the other 6 (the query and optimization skills plus knowledge-engine-streamsets) are indexed only and cannot be reviewed from source here.

## Installation

The GitHub README carries no skills CLI command; its setup is two steps: register the Agentic Data Integration MCP server with your agent, then add the skills. The skills.sh listing command is:

```bash
npx skills add ibm/ibm-watsonx-data-integration-skills
```

For the MCP server registration and step-by-step instructions, see "Integrating data with the MCP server" in the IBM watsonx.data integration documentation (linked from the README). Two MCP config files ship in `desktop-extension/` for IBM Cloud (Toronto and US South), and the full skill bundle is packaged in `zips/ibm-data-integration-agent.zip`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| di-agent-knowledge-engine-datastage | 121 | Q&A reference for the DataStage parallel engine: parallelism, partitioning, APT config, restart and recovery, disk and resource tuning, and per-stage semantics. |
| di-agent-flow-datastage | 120 | Syntax and stage reference for the verbose DataStage (batch) SDK; load only after flow-lifecycle routes to the datastage-sdk backend. |
| di-agent-flow-pyflow | 119 | API spec for pyflow, the LLM-optimized Python DSL for authoring DataStage and StreamSets flows with compile-time validation. |
| di-agent-bug-report | 112 | Generate a Markdown bug report for a watsonx.data integration session after repeated tool failures; the agent must propose it and wait for acceptance. |
| di-agent-knowledge-engine-streamsets | 60 | Indexed on skills.sh but has no SKILL.md in the current repository; treat as unverified. |
| di-agent-parameter-sets | 58 | Create, edit and use parameter sets: parameter types, value sets, PROJDEF, local and runtime parameters, and reference syntax for DataStage and StreamSets flows. |
| di-agent-query-substrait | 38 | Indexed on skills.sh but has no SKILL.md in the current repository; treat as unverified. |
| di-agent-flow-lifecycle | 28 | Entry point for all flow work: create, edit, run, diagnose a failed run, or back up and restore a flow; routes to exactly one lifecycle state. |
| di-agent-datastage-investigation | 28 | Deep investigation of a failed production DataStage job run, end to end from logs, job config, flow structure and connection health; produces a root-cause diagnosis. |
| di-agent-query-sql | 15 | Indexed on skills.sh but has no SKILL.md in the current repository; treat as unverified. |
| di-agent-query-optimization | 15 | Indexed on skills.sh but has no SKILL.md in the current repository; treat as unverified. |
| di-agent-flow-substrait-datastage | 15 | Indexed on skills.sh but has no SKILL.md in the current repository; treat as unverified. |
| di-agent-flow-pushdown-optimizer | 6 | Indexed on skills.sh but has no SKILL.md in the current repository; treat as unverified. |

No indexed listings fall below the table cutoff; all 13 appear above.

## Why This Matters for Hermes Agents

These skills turn a natural-language request into a production data flow without hand-configuring every stage. The suite is built around a router: di-agent-flow-lifecycle is the single entry point that gathers intent, picks the engine and dispatches to exactly one lifecycle state, so an agent's flow handling is deterministic run to run.

Authoring happens in one of two backends: the verbose DataStage SDK reference (di-agent-flow-datastage) or pyflow (di-agent-flow-pyflow), a compact Python DSL with compile-time validation that trades verbosity for context efficiency and correctness. Around those sit a parallel-engine knowledge base, parameter-set guidance, a bug reporter and a production-failure investigator.

Because the skills are tools over a hosted IBM Cloud MCP server, a Hermes agent gets real DataStage and StreamSets capabilities through one registration rather than a screen-scraper. The trade-off is that six indexed listings cannot be reviewed from source, so treat the suite as a moving target and check skills.sh before depending on any one skill.

## Usage

| You say | What happens |
|---|---|
| "Build a DataStage flow from my requirements" | Loads flow-lifecycle, gathers intent and engine, then routes to the datastage-sdk or pyflow backend to author the flow. |
| "My production job failed, figure out why" | Loads datastage-investigation and works through logs, job config and connection health to a root-cause diagnosis. |
| "Explain how DataStage partitions data" | Loads knowledge-engine-datastage and answers from the parallel-engine reference. |
| "Parameterize this flow" | Loads parameter-sets and creates or edits parameter sets for the flow and its connections. |
| "This tool keeps failing, file a bug" | Loads bug-report, proposes a Markdown bug report and waits for acceptance before writing it. |
| "Write the flow in Python" | Loads flow-pyflow and authors the flow with the pyflow DSL. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ibm/ibm-watsonx-data-integration-skills/main/agent/skills/di-agent-flow-lifecycle/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ibm/ibm-watsonx-data-integration-skills/main/agent/skills/di-agent-bug-report/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| di-agent-knowledge-engine-datastage | Pass | Pass | Pass |
| di-agent-flow-datastage | Pass | Pass | Pass |
| di-agent-flow-pyflow | Pass | Pass | Pass |
| di-agent-bug-report | Pass | Pass | Warn |
| di-agent-knowledge-engine-streamsets | Pass | Pass | Pass |
| di-agent-parameter-sets | Pass | Pass | Pass |
| di-agent-query-substrait | Warn | Pass | Pass |
| di-agent-flow-lifecycle | Pass | Pass | Pass |
| di-agent-datastage-investigation | Pass | Pass | Warn |
| di-agent-query-sql | Pass | Pass | Pass |
| di-agent-query-optimization | Pass | Pass | Warn |
| di-agent-flow-substrait-datastage | Pass | Pass | Pass |
| di-agent-flow-pushdown-optimizer | Pass | Pass | Warn |

All 13 indexed listings are sampled, with 34 Pass, 5 Warn and 0 Fail across the three scanners. Four skills carry a Snyk Warn (di-agent-bug-report, di-agent-datastage-investigation, di-agent-query-optimization and di-agent-flow-pushdown-optimizer) and di-agent-query-substrait carries a Gen Agent Trust Hub Warn; no skill fails a scanner.

## Limitations

- Snapshot data, verified 2026-12-30: 735 combined installs across 13 indexed listings; 1 GitHub star; Apache-2.0; last pushed 2026-12-10. Counts drift over time.
- The install index outruns the repository: 6 of the 13 indexed listings (query-sql, query-substrait, query-optimization, flow-substrait-datastage, flow-pushdown-optimizer and knowledge-engine-streamsets) have no SKILL.md in the tree or the packaged zip.
- These skills are tools over a hosted IBM Cloud MCP server, not standalone; register the MCP server and authenticate before the skills do anything useful.
- The GitHub README carries no skills CLI install command; the npx skills line above is the skills.sh listing convention.

## Related

- [Data Engineering Agent Skills - 73 Pipeline Workflows Setup](/hermes/skills/catalog/data-engineering-agent-skills-setup)
- [Altimate Data Engineering Skills - dbt and Snowflake Setup](/hermes/skills/catalog/altimateai-data-engineering-skills-setup)
- [CData CLI Skills - Data Connectivity Suite Setup](/hermes/skills/catalog/cdatasoftware-cli-skills-setup)
- [Data Engineer Plugin - ETL and Data Skills Setup](/hermes/skills/catalog/pluginagentmarketplace-custom-plugin-data-engineer-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always load di-agent-flow-lifecycle first; it routes to the right authoring backend before you load flow-datastage or flow-pyflow.
- Keep the IBM Cloud MCP server registered only while a job needs it.
- Prefer flow-pyflow for context-efficient authoring; its compact surface and compile-time validation give fast feedback.
- Review the parameter-set reference before parameterizing connection properties, since batch and streaming flows use different syntax.
- Check the skills.sh security pages before production use; six listings have no in-repo SKILL.md to review.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
