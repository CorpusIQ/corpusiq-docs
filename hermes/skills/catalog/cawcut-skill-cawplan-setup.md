---
title: "CawPlan Skills - Product Release Management Setup"
description: "cawcut/skill-cawplan: 4.7K combined installs across 29 listings; CawPlan skills for release, tickets, QA and TestRail workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cawcut-skill-cawplan-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "release management", "qa", "testrail", "project management"]
---

# CawPlan Skills - Setup Guide

**Source:** [cawcut/skill-cawplan](https://www.skills.sh/cawcut/skill-cawplan) via skills.sh - 4.7K combined installs across 29 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-10, one skill per folder under `skills/<name>/SKILL.md`, 475 files.
**Category:** Product release management and QA workflows (tickets, version plans, TestRail, requirements, coding and QA reports)
**Quality Tier:** 🟠 Orange. 20 of 29 sampled skills, 3 scanners each: 41 Pass, 16 Warn, 3 Fail.

cawcut/skill-cawplan is the skill layer of CawPlan, a product release management platform. It ships 29 skills organized by role (Owner, PM, R&D, QA, UX, Support and viewer) plus the `cawplan` CLI and a CawPlan MCP server. Agents without a shell can reach CawPlan over MCP, while CLI users run the skills directly.

The suite spans the whole release lifecycle: create and track version plans, load ticket context, file defects from failed TestRail runs, analyze requirements, generate test points and test cases, and collect daily coding and QA reports. The install command is role-aware, so each user gets only the skills their product role needs.

## Installation

Install the `cawplan` CLI, sign in, then let it install the skills that match your product roles:

```bash
npm install -g cawplan
cawplan auth login
cawplan skill update
```

`cawplan skill update` installs only the skills for your product roles. See `INSTALL.md` in the repository for the role mapping and every install option. For agents without a shell, use the CawPlan MCP server at `https://api.cawplan.com/core-product/api/v1/public/openapi/mcp` (streamable HTTP) and sign in with OAuth; a read-only variant at `.../mcp/readonly` excludes write tools.

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add cawcut/skill-cawplan`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cawplan-ticket-create | 205 | Create tickets from a request or extract work items from a PRD, Slack thread or meeting notes, and split them into sub-tickets. |
| cawplan-ticket-context | 205 | Load CawPlan ticket details into the session so the daily coding report links them. |
| cawplan-product-report | 204 | Generate a product status report over a date range with progress, risk and priority recommendations. |
| cawplan-coding-insights | 204 | Show AI coding usage: cost, tokens, session activity and breakdowns by member, model, agent or product. |
| cawplan-plan-track | 203 | Track release progress: ticket completion, risk level, open items and stale tickets for a version. |
| cawplan-product-insights | 202 | Aggregate product health: user feedback trends and critical issues. |
| cawplan-plan-create | 198 | Create a version plan, optionally populated with tickets from pasted goals or OKRs. |
| cawplan-coding-commit | 197 | Collect local Claude Code, Cursor and Codex sessions and upload a daily AI coding report. |
| cawplan-testpoint-generate | 195 | Generate test-point coverage outlines from an archived requirement and archive them after QA review. |
| cawplan-requirement-analyze | 195 | Analyze requirement material into five fields and archive it to CawPlan QA Insights. |
| cawplan-testcase-generate | 194 | Expand archived test points into executable test cases and export a team CSV on request. |
| cawplan-my-work | 194 | Show your tickets, critical issues, open work by priority and recent status changes. |
| cawplan-ux-tracking | 190 | Find tickets that need UX design by version, priority or team. |
| cawplan-testcase-import | 186 | Import test cases into TestRail from CawPlan with a preview-first workflow. |
| cawplan-test-execution-progress | 185 | Query TestRail execution progress for a version or run: execution rate, pass quality and failures. |
| cawplan-testplan-layout | 174 | Build TestRail test plans for a version or ticket from imported cases, with a preview first. |
| cawplan-defect-ticket | 174 | File or link CawPlan defects from failed or blocked TestRail results. |

The remaining 12 indexed listings range from 66 to 159 installs.

## Why This Matters for Hermes Agents

Release management is a long chain of small, cross-referenced steps: a ticket becomes a version plan, a plan becomes test points, test points become test cases, cases become TestRail runs, and failed runs become defect tickets. Each step reads the output of the last, and the CawPlan skills encode those handoffs so an agent does not have to re-derive the workflow every time.

The role-aware install is the notable design choice. An agent gets only the skills its role needs, which keeps the skill list short and the routing reliable; a QA agent is not handed the PM planning skills it will never trigger.

The QA chain is the deepest part of the suite: requirement analysis, test-point generation, test-case generation, TestRail import, execution-progress reporting and defect filing are separate skills that pass state to each other, so a Hermes agent can walk a requirement all the way to a filed defect without leaving the workflow.

## Usage

| You say | What happens |
|---|---|
| "Create a HIGH bug for UniFi Access 4.1.10: door stuck after firmware update" | Loads cawplan-ticket-create and files the ticket in CawPlan. |
| "Show the UniFi Access status report for last week" | Loads cawplan-product-report and returns progress, risk and recommendations over the date range. |
| "Track release progress for UniFi Access 4.1.10" | Loads cawplan-plan-track and reports completion, risk and stale tickets for the version. |
| "Analyze ticket CAWP-04606 into five fields" | Loads cawplan-requirement-analyze and archives the structured requirement to QA Insights. |
| "Generate test cases from the test points above" | Loads cawplan-testcase-generate and expands test points into executable cases, then exports CSV on request. |
| "Which high-priority tickets need UX but have no design yet?" | Loads cawplan-ux-tracking and lists tickets missing UX by priority. |
| "File defects from these failed TestRail results" | Loads cawplan-defect-ticket and creates or links CawPlan defects from the failures. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cawcut/skill-cawplan/main/skills/cawplan-ticket-create/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cawcut/skill-cawplan/main/skills/cawplan-ticket-context/SKILL.md | head -8
```

After installing with `cawplan skill update`, confirm the skills land in your agent's skills directory and read a SKILL.md frontmatter to check the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cawplan-ticket-create | Pass | Pass | Warn |
| cawplan-ticket-context | Pass | Pass | Warn |
| cawplan-product-report | Pass | Pass | Warn |
| cawplan-coding-insights | Pass | Pass | Warn |
| cawplan-plan-track | Pass | Pass | Warn |
| cawplan-product-insights | Pass | Pass | Warn |
| cawplan-plan-create | Pass | Pass | Warn |
| cawplan-coding-commit | Pass | Pass | Warn |
| cawplan-testpoint-generate | Pass | Pass | Fail |
| cawplan-requirement-analyze | Pass | Pass | Fail |
| cawplan-testcase-generate | Pass | Pass | Pass |
| cawplan-my-work | Pass | Pass | Warn |
| cawplan-ux-tracking | Pass | Pass | Warn |
| cawplan-testcase-import | Pass | Pass | Warn |
| cawplan-test-execution-progress | Pass | Pass | Pass |
| cawplan-testplan-layout | Pass | Warn | Warn |
| cawplan-defect-ticket | Pass | Pass | Warn |
| cawplan-qa-commit | Pass | Pass | Warn |
| cawplan-knowledge | Pass | Pass | Warn |
| cawplan-ticket-report-generate | Pass | Pass | Fail |

The sample covers 20 of 29 indexed listings, with 41 Pass, 16 Warn and 3 Fail across the three scanners. All three Fail cells land in Snyk, on cawplan-testpoint-generate, cawplan-requirement-analyze and cawplan-ticket-report-generate; the one Socket Warn is cawplan-testplan-layout. The other 9 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-01: 4,673 combined installs across 29 indexed listings; 1 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- Only 20 of the 29 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Several listings (cawplan-internal-qa-coding-session-test and its humaninputs siblings) are internal QA fixtures with no counterpart description in the README.
- The skills target CawPlan users; they need a CawPlan account and the `cawplan` CLI or MCP server, and the MCP server is what agents without a shell use.
- The skills.sh source and URL use lowercase cawcut, while the CLI and npm package are the single word cawplan.

## Related

- [Agile Delivery Skills - Sprint Planning and Delivery Setup](/hermes/skills/catalog/djalmajr-skills-setup)
- [Product Manager Skills - PM Workflow Skill Setup](/hermes/skills/catalog/digidai-product-manager-skills-setup)
- [Lufox Jira Skills - Issue, Worklog and Sprint CLI Setup](/hermes/skills/catalog/lufox-digital-jira-skill-setup)
- [bee - Backlog CLI Setup Guide](/hermes/skills/catalog/nulab-bee-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `cawplan skill update` after changing product roles so your skill list matches the work you actually do.
- Load cawplan-ticket-context before or during ticket work so the next cawplan-coding-commit report links those tickets.
- Prefer the read-only MCP URL when the agent should only read CawPlan data.
- Walk the QA chain in order: requirement, test points, test cases, import, then execution progress and defects.
- Use cawplan-testplan-layout and cawplan-defect-ticket only after cases are imported, as the skill descriptions direct.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
