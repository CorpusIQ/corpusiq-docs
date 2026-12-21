---
title: "ObjectStack Skills - Executable Business Ontology Setup"
description: "objectstack-ai/objectstack: 2.4K combined installs across 19 listings; an executable business ontology that AI writes and the runtime runs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/objectstack-ai-objectstack-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "ontology", "low-code", "mcp", "metadata"]
---

# ObjectStack Skills - Setup Guide

**Source:** [objectstack-ai/objectstack](https://www.skills.sh/objectstack-ai/objectstack) via skills.sh - 2.4K combined installs across 19 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 121 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-21, 14 published skills under `skills/<name>/SKILL.md` plus internal tooling under `.claude/skills/` and a `ui/` ObjectUI workspace.
**Category:** Business ontology / metadata-driven app platform
**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 44 Pass, 10 Warn, 3 Fail.

ObjectStack is a platform built around the idea that "the ontology is the software": an AI agent writes a typed business ontology (objects, fields, relations, actions, permissions and flows) as ordinary TypeScript, and a runtime turns that definition into a working app with a database, REST API, UI and MCP tools. The skill bundle teaches an agent the vocabulary for that definition layer rather than leaving it to hand-invent screens and controllers.

The published skills split by domain: data modeling, ObjectQL queries, CEL formulas, REST API design, automation and flows, UI views and dashboards, i18n, platform bootstrapping and major-version upgrades. A separate objectui skill covers the server-driven UI renderer, and the listing objectstack-pm-dispatch points at an internal dispatch skill that lives under `.claude/skills/` rather than the published `skills/` directory.

## Installation

The repo README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add objectstack-ai/objectstack
```

The primary install path is the scaffolder, which writes the skills bundle and an AGENTS.md into a new project:

```bash
npm create objectstack@latest my-app && cd my-app && npm run dev
```

Open `http://localhost:3000/_console/` to see the running app. Point an MCP client at the running runtime to let the agent operate the app under the same permissions as a user:

```bash
claude mcp add --transport http my-app http://localhost:3000/api/v1/mcp
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| objectstack-ai | 244 | Design ObjectStack skills, tools, agents and the MCP server surface. |
| objectstack-query | 244 | Write ObjectQL queries: filter, sort, paginate, aggregate and full-text search. |
| objectstack-i18n | 244 | Translate an app's labels, options and messages per locale. |
| objectstack-automation | 244 | Automate flows, approvals, notifications and record triggers. |
| objectstack-ui | 243 | Build list, form, kanban and calendar views, pages, dashboards and charts. |
| objectstack-api | 243 | Design REST endpoints, auth providers, realtime channels and batch contracts. |
| objectstack-formula | 239 | Write CEL expressions for formula fields, visibility and validation. |
| objectstack-data | 236 | Design objects, fields, relationships, validation and permissions. |
| objectstack-platform | 234 | Bootstrap, configure and operate ObjectStack runtimes and plugins. |
| objectstack-upgrade | 87 | Upgrade a metadata project across a protocol major with a report. |
| objectstack-pm-dispatch | 47 | Internal PM dispatch loop that hands backlog issues to parallel dev subagents. |
| objectui | 14 | Server-driven UI: JSON-driven React interfaces with Shadcn quality. |
| objectstack-schema | 8 | Indexed listing with no counterpart in the current tree. |
| objectstack-quickstart | 8 | Indexed listing with no counterpart in the current tree. |
| objectstack-plugin | 8 | Indexed listing with no counterpart in the current tree. |
| objectstack-hooks | 8 | Indexed listing with no counterpart in the current tree. |
| objectstack-ask | 8 | Answer a business question over a live app via its MCP tools. |

The remaining 2 indexed listings range from 5 to 7 installs.

## Why This Matters for Hermes Agents

The core claim matters for builders who let agents generate code: when an agent invents screens and controllers one by one, its mistakes surface only at runtime. ObjectStack instead gives the agent typed primitives, and four gates (typed, validated, reviewed, governed) catch errors before they reach users. An agent's mistake becomes a located, corrective error message it can read and fix, not a silent failure.

The MCP angle is the second draw. Because the app is typed metadata, the runtime serves it as an MCP server by default, and every object and exposed action doubles as a governed MCP tool. An agent can inspect and operate the app under the same permissions and row-level security as a human, with an audit trail.

The skills are written for any SKILL.md-capable agent, so a Hermes agent can read the same domain skills that Claude Code uses to model data, write queries and wire automation.

## Usage

| You say | What happens |
|---|---|
| "Build a support desk with a ticket object" | objectstack-data defines the object; the runtime derives the table, API and views. |
| "Who can delete accounts?" | objectstack-ask inspects permissions and answers from the app's records. |
| "Add a French locale" | objectstack-i18n adds the locale and fills missing label keys. |
| "When a lead is created, assign an owner" | objectstack-automation writes the record trigger and notification. |
| "Upgrade this project to v17" | objectstack-upgrade runs the conversion chain and produces an upgrade report. |
| "Render this JSON schema as a kanban board" | objectui renders it through the server-driven UI engine. |

## Verification

Confirm representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/objectstack-ai/objectstack/main/skills/objectstack-platform/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/objectstack-ai/objectstack/main/skills/objectui/SKILL.md | head -12
```

After scaffolding, run `npm run validate` (or `os validate`) so the gate rejects metadata that would fail at runtime, then check the Console at `http://localhost:3000/_console/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| objectstack-ai | Pass | Pass | Warn |
| objectstack-query | Pass | Pass | Pass |
| objectstack-i18n | Pass | Pass | Pass |
| objectstack-automation | Pass | Pass | Fail |
| objectstack-ui | Pass | Pass | Warn |
| objectstack-api | Pass | Pass | Warn |
| objectstack-formula | Pass | Pass | Pass |
| objectstack-data | Pass | Pass | Warn |
| objectstack-platform | Pass | Pass | Fail |
| objectstack-upgrade | Pass | Pass | Fail |
| objectstack-pm-dispatch | Pass | Warn | Warn |
| objectui | Pass | Pass | Warn |
| objectstack-schema | Pass | Pass | Pass |
| objectstack-quickstart | Pass | Pass | Pass |
| objectstack-plugin | Pass | Pass | Pass |
| objectstack-hooks | Pass | Pass | Pass |
| objectstack-ask | Pass | Pass | Warn |
| objectstack-project | Pass | Pass | Warn |
| objectstack-mcp-build | Pass | Pass | Warn |

The sample covers 19 of 19 indexed listings: 44 Pass, 10 Warn and 3 Fail verdicts. The three Fails are Snyk results on objectstack-automation, objectstack-platform and objectstack-upgrade; the ten Warns sit on Socket (objectstack-pm-dispatch) and Snyk (the remaining nine). Read the security pages for the three Snyk-flagged skills before granting an agent write access to a live deployment.

## Limitations

- Snapshot data, verified 2026-12-20: 2,371 combined installs across 19 indexed listings; 121 GitHub stars; Apache-2.0 license; last pushed 2026-12-21. Counts drift over time.
- The install index outruns the tree: objectstack-schema, objectstack-quickstart, objectstack-plugin and objectstack-hooks carry install counts but have no matching SKILL.md in the current tree.
- objectstack-pm-dispatch is internal agent tooling: it lives under `.claude/skills/` (not the published `skills/` dir) and its frontmatter marks it internal, so treat it as non-customer tooling.
- The pushed date (2026-12-21) is one day after the sweep snapshot date, a timezone artifact in the repository metadata.
- The repo is Apache-2.0 except the `ui/` Console and `@object-ui/*` packages, which are MIT.

## Related

- [Superpowers Symfony - 44 Symfony Skills for Coding Agents](/hermes/skills/catalog/superpowers-symfony-setup)
- [VoiceStudio Skills - Local Voice Platform Setup](/hermes/skills/catalog/voicestudio-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [ChatCut Agent Plugin - AI Video Editor for Agents Setup](/hermes/skills/catalog/chatcut-inc-agent-plugin-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `os validate` (or `npm run validate`) after every metadata change; it catches dangling bindings and bad CEL that would fail silently at runtime.
- Treat objectstack-ask as the first tool for any "how many" or "how much" question over live records; it finds the governed metric and cites its source.
- Load objectstack-formula alongside objectstack-api when a route guard or auth predicate uses a CEL expression.
- Keep metadata in your repo as typed TypeScript so it stays versioned and reviewable as a diff, not a graph locked in a vendor.
- Before installing, curl the skill's SKILL.md on the `main` branch to confirm the listing matches the current tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
