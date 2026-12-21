---
title: "Upwork Agent Plugin - Hiring Workflow Setup"
description: "upwork/upwork-agent-plugin: 1.2K combined installs across 4 listings; portable agent workflows for hiring and finding work on Upwork."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/upwork-upwork-agent-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "freelance", "hiring", "mcp", "upwork"]
---

# Upwork Agent Plugin - Setup Guide

**Source:** [upwork/upwork-agent-plugin](https://www.skills.sh/upwork/upwork-agent-plugin) via skills.sh - 1.2K combined installs across 4 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 29 stars, Apache-2.0 license, `master` branch, last pushed 2026-12-11, four skills under `skills/<name>/SKILL.md` plus `mcp.json` and `plugin.json` at the repo root (20 files).
**Category:** Freelance marketplace / hiring workflows
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 8 Pass, 4 Warn, 0 Fail.

The Upwork Agent Plugin packages portable agent workflows for hiring and finding work on Upwork. It follows the Agent Plugins specification v1.0.0: compatible clients discover a remote MCP server from `mcp.json` and the four agent skills from immediate subdirectories of `skills/`.

The four skills split cleanly by role. write-job-post and hire-on-upwork serve clients, write-proposal serves freelancers and agencies, and upwork-workflows defines the cross-cutting conventions: account selection, tool discovery, role routing, identifier handling, draft-confirm chains, pagination and error handling. Every write operation requires confirmation, and draft-based workflows require a second confirmation before the final marketplace action.

## Installation

The README recommends the skills CLI for any Agent Skills host:

```bash
npx skills add https://github.com/upwork/upwork-agent-plugin
```

The installer finds all four skills and prompts for which ones to install, which agents to configure, and project or global scope. For Claude Code, run `/plugin marketplace add upwork/upwork-agent-plugin` then `/plugin install upwork-agent-plugin@upwork`. For Codex, run `codex plugin marketplace add upwork/upwork-agent-plugin` then `codex plugin add upwork-agent-plugin@upwork`. The plugin install includes the skills and the Upwork MCP server declaration; complete the browser-based authorization flow when prompted.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| write-proposal | 357 | Research a job and a freelancer's real experience to write a tailored, honest proposal. |
| upwork-workflows | 338 | Orchestrate reliable multi-step workflows with the Upwork MCP server. |
| hire-on-upwork | 264 | Guide a client from candidates to a signed contract. |
| write-job-post | 260 | Create clear, specific Upwork job posts and guide clients through publishing. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Upwork's value to an agent is not the copy it writes but the workflows it can drive: searching freelancers, shortlisting, posting jobs, writing evidence-based proposals and moving a contract to signature. The plugin encodes those workflows as skills plus an MCP server declaration, so a single install wires both the guidance and the tool access.

The confirmation discipline is the part worth copying: the plugin requires the agent to request confirmation before any write, and draft-based workflows need a second confirmation before the final marketplace action. For a Hermes agent driving external marketplace writes, that two-step confirmation is a sound default. The upwork-workflows skill is also a general reference for pagination, draft-confirm chains and error recovery over a remote MCP server.

## Usage

| You say | What happens |
|---|---|
| "Help me turn this brief into an Upwork job post" | write-job-post drafts, publishes and can later update or close the post. |
| "Write a proposal for this job using my real history" | write-proposal researches the job and drafts a tailored proposal for review. |
| "Find me a freelancer and hire them" | hire-on-upwork searches, shortlists, invites and prepares the contract offer. |
| "Show my active contracts and milestones" | upwork-workflows chains reads through the Upwork MCP server. |
| "Upload this file and update the job" | upwork-workflows handles pagination, uploads and draft-confirm steps. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/upwork/upwork-agent-plugin/master/skills/write-proposal/SKILL.md | head -12
```

Note the repository's default branch is `master`. After installing, ask the agent to connect to Upwork and describe a task; the plugin requires confirmation before any write operation.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| write-proposal | Pass | Pass | Warn |
| upwork-workflows | Pass | Pass | Warn |
| hire-on-upwork | Pass | Pass | Warn |
| write-job-post | Pass | Pass | Warn |

The sample covers all 4 indexed listings. Every listing passes the Gen Agent Trust Hub and Socket, and each carries a Snyk Warn. The skills drive a live marketplace over the Upwork MCP server, so keep credentials out of `mcp.json` and confirm write actions before they run.

## Limitations

- Snapshot data, verified 2026-12-20: 1,219 combined installs across 4 indexed listings; 29 GitHub stars; Apache-2.0 license; last pushed 2026-12-11. Counts drift over time.
- The plugin is a thin layer over the Upwork MCP server; most capability lives in that server, and the skills assume a completed Upwork authorization.
- The default branch is `master`, not `main`.
- All four listings carry a Snyk Warn; there are no Fail verdicts.
- The README notes that on hosts without full Agent Plugins support, MCP connector setup remains a separate client step.

## Related

- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)
- [OpportunityOS - Job and Apartment Workflow Setup](/hermes/skills/catalog/arthurzakirov-opportunityos-setup)
- [ACE Studio Agent Skills - AI Music Studio Setup](/hermes/skills/catalog/beatmagic-acestudio-agent-plugin-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install via the skills CLI first; it prompts for scope and agent targets rather than assuming a default.
- Let write-proposal gather your real work history before drafting, so the proposal is evidence-based rather than generic.
- Use upwork-workflows as the reference for account selection and pagination whenever you chain multiple Upwork tools.
- Never put secrets, tokens or fixed authorization headers into `mcp.json`.
- For Antigravity without its CLI, clone into `~/.gemini/config/plugins/upwork-agent-plugin`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
