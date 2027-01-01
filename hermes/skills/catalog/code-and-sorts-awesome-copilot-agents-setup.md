---
title: "Awesome Copilot Agents - GitHub Copilot Skills Setup"
description: "code-and-sorts/awesome-copilot-agents: 0.7K combined installs across 4 listings; a curated list of Copilot instructions, prompts, skills and MCPs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/code-and-sorts-awesome-copilot-agents-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "github copilot", "instructions", "mcp"]
---

# Awesome Copilot Agents - Setup Guide

**Source:** [code-and-sorts/awesome-copilot-agents](https://www.skills.sh/code-and-sorts/awesome-copilot-agents) via skills.sh - 0.7K combined installs across 4 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 608 stars, CC0-1.0 license, `main` branch, last pushed 2026-04-29, skills under `skills/<name>/SKILL.md` and `skills/cloud/<name>/SKILL.md`, 438 files.
**Category:** GitHub Copilot customization (instructions, prompts, skills, MCPs, custom agents)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 11 Pass, 1 Warn, 0 Fail.

This is a curated awesome list of GitHub Copilot resources rather than a single skill suite: repository-specific instruction files, reusable prompts, custom agents, agent skills and MCP servers that shape how Copilot behaves in a codebase. The skills.sh index surfaces four of its agent skills, but the repository also carries hundreds of instruction, prompt and agent markdown files across languages, frameworks and cloud tooling.

The four indexed skills are general-purpose: a Jira CLI, an arbitrary-precision calculator, an Azure pricing lookup and an Azure CLI reference. The rest of the repository is a browsable directory you copy from, not an installable bundle.

## Installation

This is a curated list, so the primary workflow is to browse and copy the files that fit a project, placing instructions in `.github/instructions/`, prompts in `.github/prompts/` and custom agents in `.github/agents`. For the four indexed agent skills, use the skills CLI; the README carries no plain `npx skills add` line, so `npx skills add code-and-sorts/awesome-copilot-agents` is the skills.sh listing form:

```bash
npx skills add code-and-sorts/awesome-copilot-agents
```

Skill files live in folders that contain a `SKILL.md` defining the skill's behavior.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jira-cli | 684 | Create, list, view, edit and transition Jira issues, sprints and epics from the command line. |
| calculator | 55 | Arbitrary-precision arithmetic to avoid floating-point errors. |
| azure-prices | 3 | Look up and compare Azure service pricing through the Azure Retail Prices API. |
| az-cli | 3 | Manage Azure resources with the Azure CLI. |

No indexed listings fall below the table cutoff; all 4 appear above.

## Why This Matters for Hermes Agents

Copilot customization files matter because they give an agent durable, repository-specific context that a chat prompt alone does not: coding standards, framework choices and project rules. This list gathers those files in one place, so a Hermes agent that needs a Jira integration, a precise calculator, or Azure pricing and CLI reference can reach for a tested skill instead of writing one from scratch. The Jira CLI skill carries the bulk of the installs and covers the full issue, sprint and epic workflow. The Azure skills are small but useful for cost and resource questions, and the calculator fills the precision gap that floating-point arithmetic leaves in agent math. Because the repository is CC0-1.0 licensed, the files can be reused freely.

## Usage

| You say | What happens |
|---|---|
| "Create a Jira issue for this task" | Loads jira-cli to create, list and manage issues and sprints. |
| "Calculate 0.1 plus 0.2 precisely" | Loads calculator for arbitrary-precision arithmetic. |
| "What does an Azure VM cost in this region" | Loads azure-prices to query the Azure Retail Prices API. |
| "Create a resource group in Azure" | Loads az-cli to run the matching Azure CLI commands. |
| "Set up Copilot instructions for my repo" | Points to the instruction and prompt templates in the list. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/code-and-sorts/awesome-copilot-agents/main/skills/jira-cli/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/code-and-sorts/awesome-copilot-agents/main/skills/calculator/SKILL.md | head -8
```

After installing, confirm the skill folder is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jira-cli | Pass | Pass | Warn |
| calculator | Pass | Pass | Pass |
| azure-prices | Pass | Pass | Pass |
| az-cli | Pass | Pass | Pass |

The sample covers all 4 indexed listings, with 11 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell is Snyk on jira-cli; the other three skills are clean on all scanners.

## Limitations

- Snapshot data, verified 2027-01-01: 745 combined installs across 4 indexed listings; 608 GitHub stars; CC0-1.0; last pushed 2026-04-29. Counts drift over time.
- The repository is a curated list, not an installable suite; the four indexed skills are only a slice of its contents.
- The repository has not been pushed to since 2026-04-29, so some listed resources may have drifted from upstream.
- azure-prices and az-cli sit at the table floor with 3 installs each, so they are lightly used.

## Related

- [github/awesome-copilot](/hermes/skills/catalog/awesome-copilot-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [Awesome Android Agent Skills - Compose and Kotlin Setup](/hermes/skills/catalog/awesome-android-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only the files a project needs rather than importing the whole list.
- Use YAML front matter (`applyTo`, `mode`, `description`) on instruction and prompt files as the list shows.
- Prefer the Jira CLI and calculator skills for concrete tasks; treat the cloud skills as reference material.
- Follow the list's file-type conventions so Copilot discovers the files in the right directories.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
