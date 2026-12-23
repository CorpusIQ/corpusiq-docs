---
title: "Busabase Skills - Agent Database and Workspace Setup"
description: "busabase/skills: 0.7K combined installs across 7 listings; agent skills for the Busabase database and workspace, from operating to building apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/busabase-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "busabase", "database", "mcp", "workspace"]
---

# Busabase Skills - Setup Guide

**Source:** [busabase/skills](https://www.skills.sh/busabase/skills) via skills.sh - 0.7K combined installs across 7 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-12-23, `skills/busabase*/SKILL.md` layout plus host-specific dirs (claude/, plugins/busabase/, antigravity/ and more) across 446 files.
**Category:** Busabase database and workspace for AI agents
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 14 Pass, 3 Warn, 4 Fail.

busabase/skills ships agent skills and plugins for Busabase, the open-source database and workspace for AI agents. Every write is a change request with a message and a diff: it lands at once with write access and otherwise waits for a person's review.

Seven skills cover the range: the core busabase skill drives the workspace over HTTP and MCP, busabase-ops runs day-to-day operations, and the creator skills build apps, templates, packages and skills. One repo serves many install paths (skills CLI, Claude Code plugin, Codex plugin, MCP, plus a dozen native platform packages).

## Installation

Install the skills with the skills CLI:

```bash
npx skills add busabase/skills
```

Or install the Claude Code plugin:

```bash
claude plugin marketplace add https://github.com/busabase/skills.git
claude plugin install busabase@busabase
claude mcp login plugin:busabase:busabase
```

For any MCP-capable agent, point at `http://localhost:15419/api/mcp` (local, no auth) or `https://busabase.com/api/mcp` (OAuth in the browser; no API key to paste).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| busabase | 333 | Drive a Busabase workspace over HTTP and MCP: list bases and records, propose and merge change requests. |
| busabase-app-creator | 307 | Create a complete isolated workspace app or author an installable template through a blueprint-approved workflow. |
| busabase-template-creator | 33 | Bring a template up to catalog-publishable quality: cover, screenshots, clean branding and sample records. |
| busabase-skill-creator | 19 | Create or revise a Busabase Skill (a SKILL.md playbook) and package it for installation. |
| busabase-package-creator | 19 | Author or revise a Busabase package with a correct manifest, contents and versioning. |
| busabase-ops | 19 | Operate a workspace day to day with read-before-write discipline, audits and clean-ups. |
| busabase-app-package-creator | 19 | Package an existing AirApp or workspace app into an installable package. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Busabase is where an agent's work outlasts the chat: records, docs, files, skills and apps shared with a team. These skills make that the default home for anything that should survive a session or be visible to someone else, instead of local files or built-in memory.

The change-request model is the notable design choice for agent safety. Every write carries a message and a diff and waits for a person's review unless the agent has write access, which gives a Hermes agent a reversible, auditable path for touching shared data.

The busabase-ops entry is the most practical for steady-state work: it enforces schema-first writes, dedupe-before-create and read-before-write, and verifies what actually landed before reporting it done.

## Usage

| You say | What happens |
|---|---|
| "Save this for the team" | Uses busabase to create a record in the shared workspace and share the link. |
| "Set up a tracker for our leads" | Uses busabase-app-creator to build an isolated workspace app. |
| "Clean up our workspace" | Runs busabase-ops with read-before-write discipline and change requests. |
| "Package this app for install" | Uses busabase-app-package-creator to bundle the AirApp. |
| "Write a repeatable playbook for the team" | Uses busabase-skill-creator to author and package a Skill. |
| "Publish a template to the catalog" | Uses busabase-template-creator to add cover, screenshots and sample records. |
| "Query our customer records" | Reads bases and records over the MCP tools, never the web page. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/busabase/skills/main/skills/busabase/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/busabase/skills/main/skills/busabase-ops/SKILL.md | head -12
```

After installing a plugin, run `codex mcp list` (or the equivalent for your agent) and confirm the busabase connection shows OAuth before starting a task.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| busabase | Pass | Pass | Fail |
| busabase-app-creator | Pass | Pass | Fail |
| busabase-template-creator | Pass | Pass | Fail |
| busabase-skill-creator | Pass | Pass | Warn |
| busabase-package-creator | Pass | Pass | Warn |
| busabase-ops | Pass | Pass | Fail |
| busabase-app-package-creator | Pass | Pass | Warn |

The sample covers all 7 indexed listings with 14 Pass, 3 Warn and 4 Fail. The four Fails are all Snyk hits on busabase, busabase-app-creator, busabase-template-creator and busabase-ops, and the three creator alias entries are Warn. Review the Snyk findings before granting these skills write access to a shared workspace.

## Limitations

- Snapshot data, verified 2026-12-22: 749 combined installs across 7 indexed listings; 3 GitHub stars; MIT license; last pushed 2026-12-23. Counts drift over time.
- The pushed date (2026-12-23) is one day after the snapshot date; treat it as a timezone artifact and re-check before relying on it.
- Four of the seven sampled skills carry a Snyk Fail (busabase, busabase-app-creator, busabase-template-creator, busabase-ops); the three creator alias entries are Warn.
- Installing a plugin does not complete OAuth; each host needs a separate login and, for native platforms, a marketplace submission.
- Several native packages (Junie, Pi, Paseo and portions of Hermes) are partial or pending verification per the README.

## Related

- [Streamlit Agent Skills - Data App Development](/hermes/skills/catalog/streamlit-agent-skills-setup)
- [Flutter BLoC Clean Architecture - App Architecture Setup](/hermes/skills/catalog/abdelhakrazi-flutter-bloc-clean-architecture-skill-setup)
- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)
- [AI Agent Skills - Skill Package Manager and Library](/hermes/skills/catalog/ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read any Busabase URL through the tools, never by fetching the page directly.
- Run `codex mcp list` after login and confirm the busabase row shows OAuth before starting a task.
- Prefer busabase-ops for daily upkeep and the creator aliases only when you are actually authoring a package.
- Merge change requests only when asked; writes that need approval wait for a person.
- Point local agents at `http://localhost:15419/api/mcp` (no auth) and cloud agents at the OAuth endpoint.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
