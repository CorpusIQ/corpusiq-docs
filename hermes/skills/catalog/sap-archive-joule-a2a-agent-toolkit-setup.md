---
title: "SAP Joule A2A Agent Toolkit - Claude Code Plugin Setup"
description: "sap-archive/joule-a2a-agent-toolkit: 0.4K combined installs across 4 listings; build, deploy and connect agents to SAP Joule via A2A on BTP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sap-archive-joule-a2a-agent-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "sap", "joule", "a2a", "btp"]
---

# SAP Joule A2A Agent Toolkit - Setup Guide

**Source:** [sap-archive/joule-a2a-agent-toolkit](https://www.skills.sh/sap-archive/joule-a2a-agent-toolkit) via skills.sh - 0.4K combined installs across 4 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 43 stars, Apache-2.0 license, `main` branch, last pushed 2026-04-21 (archived), one skill per folder under `skills/<name>/SKILL.md` with references and scripts, 24 files.
**Category:** SAP BTP and enterprise AI (Joule A2A agents, BTP CLI, Cloud Foundry CLI, Joule CLI)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 10 Pass, 2 Warn, 0 Fail.

sap-archive/joule-a2a-agent-toolkit is an archived SAP sample for building, deploying and connecting AI agents to SAP Joule via the A2A protocol on BTP Cloud Foundry, directly from Claude Code. It supports TypeScript agents on Express or CAP and Python agents with LangGraph and SAP GenAI Hub.

The toolkit ships four auto-triggered skills (joule-a2a-agent, btp-cli, cf-cli, joule-cli) plus three user-invoked slash commands (create-agent, create-destination, deploy-agent). The repository is archived, so it receives no further updates.

## Installation

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add sap-archive/joule-a2a-agent-toolkit`. The README installs the toolkit as a Claude Code plugin:

```bash
claude --plugin-dir <path-to-sap-a2a-agent-toolkit>
```

Then log in to Cloud Foundry and Joule:

```bash
cf login -a https://api.cf.<landscape>.hana.ondemand.com
joule login
```

Scaffold and deploy an agent with the slash commands:

```bash
/sap-a2a-agent-toolkit:create-agent po-assistant
/sap-a2a-agent-toolkit:deploy-agent ./po-assistant
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| btp-cli | 121 | Generate btp CLI commands for BTP subaccounts, entitlements, service instances, role collections and CF or Kyma environments. |
| cf-cli | 107 | Generate cf CLI v8 commands for app deployment, service binding, routes, domains, orgs, spaces and manifests. |
| joule-cli | 92 | Generate Joule CLI commands for compiling and deploying digital assistant capabilities. |
| joule-a2a-agent | 83 | Scaffold a LangGraph agent with A2A support (Express or CAP), CF manifest or MTA, and Joule capability YAML. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Connecting an agent to SAP Joule touches three CLIs (btp, cf, joule), two deployment paths (CF push versus MTA), and A2A JSON-RPC details, each with exact syntax an agent should not invent. A wrong `btp` entitlement command or a missing destination breaks the whole chain silently, and the failure surfaces only when Joule cannot reach the deployed agent.

These skills turn that into a scaffold-and-deploy flow: create-agent generates a working LangGraph project with A2A support, and deploy-agent chains CF or MTA deploy plus the BTP destination plus the Joule capability into one command. For a Hermes agent doing enterprise integration work, that removes the error-prone middle steps.

The repo is archived, so treat the bundled CLI examples as a starting point and confirm current SAP CLI syntax against the live documentation before relying on them in production.

## Usage

| You say | What happens |
|---|---|
| "Build an agent for Joule" | Loads joule-a2a-agent and scaffolds a LangGraph agent with A2A support. |
| "Deploy my agent to BTP" | Uses deploy-agent for CF or MTA deploy plus destination and capability. |
| "Set up my BTP subaccount" | Loads btp-cli for subaccount, entitlement and role collection commands. |
| "Push my app to Cloud Foundry" | Loads cf-cli for cf push, service binding, routes and manifests. |
| "Compile and deploy a Joule capability" | Loads joule-cli for Joule CLI compile and deploy commands. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sap-archive/joule-a2a-agent-toolkit/main/skills/btp-cli/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/sap-archive/joule-a2a-agent-toolkit/main/skills/cf-cli/SKILL.md | head -8
```

After installing, run `/agents` in Claude Code to confirm the toolkit's expert subagent is loaded, then describe the task to trigger the right skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| btp-cli | Pass | Pass | Pass |
| cf-cli | Pass | Pass | Pass |
| joule-cli | Pass | Pass | Pass |
| joule-a2a-agent | Pass | Warn | Warn |

The sample covers all 4 indexed listings, with 10 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells land in joule-a2a-agent on Socket and Snyk.

## Limitations

- Snapshot data, verified 2026-12-27: 403 combined installs across 4 indexed listings; 43 GitHub stars; Apache-2.0; last pushed 2026-04-21. Counts drift over time.
- The repository is archived, so it receives no further updates and may fall behind current SAP CLI releases.
- joule-cli and joule-a2a-agent carry no frontmatter description in their SKILL.md files; their Use For cells above come from the README's skill table.
- Deployment needs cf CLI v8, the Joule CLI, a BTP subaccount with Cloud Foundry, AI Core and Destination services, and Node.js 24.x (or Python 3.12+ for Python agents).
- CAP agents additionally need the mbt tool and the multiapps CF CLI plugin before cf deploy works with mtar files.

## Related

- [SAP Skills - BTP, CAP and ABAP Agent Suite](/hermes/skills/catalog/sap-skills-setup)
- [SAP AI Skills Library - Enterprise Agent Skills Setup](/hermes/skills/catalog/sap-ai-skills-library-setup)
- [CAP Skills - SAP Cloud Application Programming Setup](/hermes/skills/catalog/capire-skills-setup)
- [SkillOverflow - 41 SAP CAP, Fiori and BTP Agent Skills](/hermes/skills/catalog/dankromp-skilloverflow-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pin the landscape with `--landscape` and keep the capability namespace as `joule.ext`.
- For CAP agents, install `mbt` and the multiapps plugin before running cf deploy.
- Use create-destination to wire the BTP HTTP destination between Joule and your Cloud Foundry agent.
- The repo is archived; confirm current btp, cf and joule syntax against live SAP docs before production use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
