---
title: "DX CLI - Developer Experience Platform Skill Setup"
description: "get-dx/cli: 1.7K combined installs; a CLI skill for the DX platform: software catalog, scorecards, snapshots, and engineering productivity data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/get-dx-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "developer experience", "engineering analytics", "cli"]
---

# DX CLI - Setup Guide

**Source:** [get-dx/cli](https://www.skills.sh/get-dx/cli) via skills.sh - 1.7K combined installs across 1 indexed listing; surfaced in the December 11, 2026 morning sweep

**GitHub:** [get-dx/cli](https://github.com/get-dx/cli), 10 stars, no LICENSE file, branch main, last pushed 2026-12-09, not archived. One skill at skills/dx-cli/SKILL.md with seven references covering catalog, scorecards, snapshots, reports, and variables management.

**Category:** Developer experience analytics: a CLI and skill for the DX platform's software catalog, scorecards, snapshots, and engineering productivity data.

**Quality Tier:** 🟡 Beta. One listing sampled: Gen Agent Trust Hub Pass, Socket Pass, Snyk Warn; the repository ships no LICENSE file.

The DX CLI is an AI-native command line interface for interacting with DX (getdx.com). The skill wraps that CLI so an agent can read and manage the Software Catalog, manage Scorecards that track system health, analyze Snapshot survey results, and run data analysis on engineering productivity. It also answers questions about DX itself, such as setup and admin procedures for SSO and connectors, by fetching DX's own documentation.

For a builder or engineering leader measuring productivity, the value is a single agent-facing surface over DX's data instead of hand-rolled API calls. The skill's references break the work into concrete areas (catalog management, scorecards, snapshot analysis, report creation, and variables), so the agent reaches for the right command and the right shape of output for each question.

## Installation

```bash
npm install -g @get-dx/cli
dx init
```

`dx init` interactively logs in and installs the AI agent skill. Run `dx --help` and `dx <subcommand> --help` to explore the command surface.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dx-cli | 1,693 | Interacting with the DX APIs to manage the Software Catalog, manage Scorecards, analyze Snapshot survey results, and analyze engineering productivity, plus DX product and setup questions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Engineering leaders measure productivity through DX, but the data lives behind an API with its own concepts: catalog entities, scorecards, snapshot surveys, and workflow runs. The skill gives an agent that vocabulary and the right commands, so it can answer questions like "which services have no scorecard" or "what did the last snapshot tell us" without fumbling the API. The value is consistency: scorecard and catalog reads come back in the shapes the references define, and the skill fetches DX's own documentation when the question is about the product rather than the data. For a builder wiring DX into an agent loop, that removes a whole class of malformed API calls and invented endpoint behavior.

## Usage

| You say | What happens |
|---|---|
| Show me our software catalog | Runs the DX catalog commands to list and manage catalog entities. |
| Create a scorecard to track system health | Uses the DX scorecards commands. |
| Analyze our last snapshot survey | Runs snapshot analysis on the DX survey results. |
| What does DX do | Fetches DX's own documentation to answer the product question. |
| Set up SSO for DX | Uses the setup and admin procedures reference for SSO and connectors. |
| Why did this check fail | Uses the failing-checks reference to triage DX checks. |

## Verification

```bash
npm install -g @get-dx/cli
dx init
curl -sL https://raw.githubusercontent.com/get-dx/cli/main/skills/dx-cli/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). After running `dx init`, confirm the skill appears in your agent's skills directory and that `dx --help` lists the subcommands.

## Security

skills.sh verdict for the single listing (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dx-cli | Pass | Pass | Warn |

One of one listing sampled carries a real verdict. Gen Agent Trust Hub and Socket both Pass; Snyk reports Warn.

## Limitations

- Snapshot data, verified December 11, 2026: 1,693 combined installs across 1 indexed listing; 10 GitHub stars; no LICENSE file; last pushed 2026-12-09. Counts drift over time.
- The single Snyk Warn is the only non-Pass verdict; review the Snyk report before production use.
- The repository has no LICENSE file, which limits redistribution and reuse.
- The skill assumes a DX account and API access; login happens through dx init.
- Product guidance is fetched from docs.getdx.com on demand rather than stored in the skill.

## Related

- [VictoriaMetrics Skills - Observability and Query Setup](/hermes/skills/catalog/victoriametrics-skills-setup/)
- [SigNoz Agent Skills - Dashboards, Queries, Alerts](/hermes/skills/catalog/signoz-agent-skills-setup/)
- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup/)
- [Data Engineering Agent Skills - 73 Pipeline Workflows Setup](/hermes/skills/catalog/data-engineering-agent-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run dx init once after install to log in and install the agent skill interactively.
- Use dx --help and dx <subcommand> --help to discover the command surface before scripting.
- Route scorecard and snapshot questions through the skill's references so output shapes stay consistent.
- Point the skill at the Software Catalog for catalog management and report creation.
- Re-check the Snyk Warn on skills.sh before relying on the skill in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
