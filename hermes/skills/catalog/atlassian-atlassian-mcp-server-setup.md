---
title: "Atlassian MCP Server - Official Remote MCP Setup"
description: "atlassian/atlassian-mcp-server: 3.7K combined installs. Official remote MCP server connecting Jira, Confluence, Bitbucket and Compass to AI tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/atlassian-atlassian-mcp-server-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "mcp server", "atlassian", "jira"]
---

# Atlassian MCP Server - Setup Guide

**Source:** [atlassian/atlassian-mcp-server](https://www.skills.sh/atlassian/atlassian-mcp-server) via skills.sh - 3.7K combined installs across 15 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** [atlassian/atlassian-mcp-server](https://github.com/atlassian/atlassian-mcp-server) (1,220 stars; Apache-2.0; pushed 2026-12-01; branch main; 15 skills in `skills/<name>/SKILL.md` with `references/` and a `render.py` per skill, a `skills/v1/` archive, and client plugin manifests, 203 files total)
**Category:** MCP Server / Atlassian Productivity
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 32 Pass, 12 Warn, 1 Fail.

Atlassian ships the official Model Context Protocol server for its own cloud: a hosted bridge that gives AI tools real-time, permission-scoped access to Jira, Confluence, Jira Service Management, Bitbucket, Compass, Loom and the wider Teamwork Graph. Authentication runs through OAuth 2.1 or API tokens, so every action respects the user's existing Atlassian access controls, and the server is Generally Available with a recommended v2 endpoint.

The repo packages the server as a plugin for Claude Code, Cursor, Gemini and generic MCP clients, and bundles 15 skills that sit on top of the `/v2/mcp` endpoint. The previous generation lives in `skills/v1/` for anyone still on a v1 endpoint and is not installed by any plugin.

## Installation

The README has no `npx skills add` line; this is a remote MCP server, not a local skills pack. The skills.sh listing command is:

```bash
npx skills add atlassian/atlassian-mcp-server
```

The README's manual setup for Claude Code, then authenticate in a session:

```bash
claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp
```

Other clients use the same URL: Codex via `codex mcp add atlassian --url https://mcp.atlassian.com/v2/mcp`, and Cursor, VS Code, Windsurf and Claude Desktop install through their native plugin or marketplace flows. You can also paste the README's setup prompt into an agent and let it configure and authenticate the server itself.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| triage-issue | 1,469 | Triage bug reports by searching Jira for duplicates, then create or update issues with context |
| search-company-knowledge | 555 | Search Confluence, Jira and internal docs in parallel and return cited answers |
| spec-to-backlog | 425 | Convert a Confluence spec into a structured Jira backlog of Epics and implementation tickets |
| generate-status-report | 396 | Generate project status reports from Jira issues and publish them to Confluence |
| capture-tasks-from-meeting-notes | 376 | Extract action items from meeting notes and create Jira tasks for assigned work |
| jira-sprint-dashboard | 155 | Build a visual Jira sprint dashboard from a project, board, filter or JQL |
| atlassian-mcp-code-search | 61 | Find source, callers and API consumers outside the local workspace via code search operations |
| atlassian-design | 40 | Apply the Atlassian Design System to artifacts, pages, mockups and prototypes |
| teamwork-graph-context | 38 | Gather cross-tool context from Teamwork Graph with labeled sources and stated gaps |
| catch-up | 38 | Summarize what a user missed while away, dated and linked to sources |
| how-it-works | 37 | Explain a product behaviour in plain language from the code that decides it |
| before-you-start | 36 | Find who is already working on a similar idea before starting a project |
| dependency-map | 35 | Map what a project depends on and what depends on it across teams and tools |
| decision-trace | 35 | Trace a decision to its records, timeline, deciders and gaps |
| assess-release | 35 | Assess release readiness with a rule-based verdict, blockers and evidence gaps |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Enterprise agents live or die on whether they can reach the systems where the work actually lives. This server is the sanctioned path into Jira, Confluence, Bitbucket and Compass, which means an agent can summarize a sprint, file a bug, publish a status page and answer "how does this work" without a human copy-pasting between tools. The skills wrap the raw MCP tools into named workflows with a Teamwork Graph backing that crosses Atlassian and connected third-party sources like Slack, Google Drive and GitHub.

The second gain is permission inheritance. Because authentication is OAuth 2.1 or API tokens, every action runs with the user's own Atlassian permissions, so the server can be handed to an agent without inventing a separate credential model or a blanket service account. Admin controls govern which tools and domains may connect, and every tool call lands in the organization audit log.

The third is that the heavy analysis skills, `assess-release`, `before-you-start`, `decision-trace` and `dependency-map`, answer in the conversation first and only render an HTML report when asked, which keeps agent context lean while still producing a shareable artifact for humans.

## Usage

| You say | What happens |
|---|---|
| "Find all open bugs in Project Alpha" | triage-issue searches Jira and offers to create or comment on issues |
| "Summarize the Q2 planning page" | search-company-knowledge returns a cited answer from Confluence |
| "Make five Jira issues from these notes" | capture-tasks-from-meeting-notes extracts action items and assigns them |
| "What depends on the api-gateway service?" | dependency-map reports direction, state, blocked work and owners |
| "Is the Checkout Revamp project on track?" | generate-status-report builds a status report from Jira issues |
| "Why do we do it this way?" | decision-trace reconstructs the decision, its deciders and whether it was reversed |

## Verification

Read a flagship skill before wiring up the server, and confirm the endpoint the README pins. The URLs below returned HTTP 200 when checked with curl on Dec 18, 2026:

```bash
curl -sL https://raw.githubusercontent.com/atlassian/atlassian-mcp-server/main/skills/triage-issue/SKILL.md
curl -sL https://raw.githubusercontent.com/atlassian/atlassian-mcp-server/main/README.md
```

Then confirm your client can reach the v2 endpoint (the README warns the legacy `/v1/sse` endpoint loses support after 30 June 2026):

```bash
curl -sL -o /dev/null -w '%{http_code}' https://mcp.atlassian.com/v2/mcp
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| triage-issue | Pass | Pass | Warn |
| search-company-knowledge | Pass | Pass | Warn |
| spec-to-backlog | Pass | Pass | Pass |
| generate-status-report | Pass | Pass | Warn |
| capture-tasks-from-meeting-notes | Pass | Pass | Pass |
| jira-sprint-dashboard | Pass | Pass | Fail |
| atlassian-mcp-code-search | Pass | Pass | Warn |
| atlassian-design | Pass | Pass | Warn |
| teamwork-graph-context | Pass | Pass | Warn |
| catch-up | Pass | Pass | Warn |
| how-it-works | Pass | Pass | Warn |
| before-you-start | Pass | Pass | Warn |
| dependency-map | Pass | Pass | Warn |
| decision-trace | Pass | Pass | Warn |
| assess-release | Pass | Pass | Warn |

Gen Agent Trust Hub passes all 15 skills, but 12 carry a Warn from Socket or Snyk and one, `jira-sprint-dashboard`, is a Socket Fail. The Fail is the one to read before production: an agent driving a read/write Jira connector with OAuth-scoped permissions is a powerful primitive, and a dashboard skill that builds visual output from arbitrary Jira data is exactly where prompt injection against untrusted ticket content matters. The README itself devotes a security section to MCP prompt-injection and tool-poisoning risk and recommends least-privilege scoped tokens, human confirmation for destructive actions and audit-log monitoring.

## Limitations

- `jira-sprint-dashboard` carries a Socket Fail among the verdicts; treat it as the highest-review skill in the set and re-check its skills.sh page before relying on it.
- `delete_jira` and `manage_jira` are disabled by default and must be enabled by an admin, so destructive tooling is not available out of the box.
- The server is cloud-hosted: it requires an Atlassian Cloud site, and API-token authentication (required for Jira Service Management) must be enabled by an organization admin.
- The bundled skills target the `/v2/mcp` endpoint; the v1 skills are archived in `skills/v1/` and set up manually, and the legacy `/v1/sse` endpoint loses support after 30 June 2026.
- Snapshot data, verified 2026-12-18: 3,731 combined installs across 15 indexed listings; 1,220 GitHub stars; Apache-2.0; last pushed 2026-12-01. Counts drift over time.

## Related

- [Odyssey4Me Agent Skills - Workspace and Git Suite Setup](/hermes/skills/catalog/odyssey4me-agent-skills-setup)
- [Build MCP Server - Anthropic Official Setup Guide](/hermes/skills/catalog/build-mcp-server-setup)
- [native-mcp - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/native-mcp-setup)
- [MCP Use Setup - Fullstack MCP Framework for Hermes Agents](/hermes/skills/catalog/mcp-use-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pin the v2 endpoint in every client and clear cached client IDs or `.well-known` credentials if authentication breaks after the v2 migration.
- Set default cloudId, Jira project and Confluence space in your AGENTS.md so the agent skips discovery calls and caps JQL/CQL results at 10 or 20.
- Prefer OAuth 2.1 for interactive use and reserve API tokens for headless or service-style clients, since Jira Service Management only accepts token auth.
- Use `how-it-works` for support questions and `before-you-start` before starting new work; both answer in-chat first and keep HTML reports opt-in.
- Watch the audit log (filter Rovo MCP User Actions) after the first week to see which tools the agent actually exercises.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
