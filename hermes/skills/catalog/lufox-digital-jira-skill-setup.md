---
title: "Lufox Jira Skills - Issue, Worklog and Sprint CLI Setup"
description: "lufox-digital/jira-skill: 1.7K combined installs across 3 indexed listings; Jira integration skills for issues, worklogs, sprints and wiki markup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lufox-digital-jira-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "jira", "project management", "cli"]
---

# Lufox Jira Skills - Setup Guide

**Source:** [lufox-digital/jira-skill](https://www.skills.sh/lufox-digital/jira-skill) via skills.sh - 1.7K combined installs across 3 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 94 stars, NOASSERTION license (ships both LICENSE-MIT and LICENSE-CC-BY-SA-4.0), `main` branch, last pushed 2026-12-21, two skills at `skills/jira-communication/` and `skills/jira-syntax/` with Python CLI scripts, references and hooks (194 files).
**Category:** Jira / project management integration
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

Lufox Digital GmbH ships a Claude Code plugin for Jira built from two specialized skills: jira-communication (Jira API operations through Python CLI scripts, with zero MCP overhead and no Docker spin-up) and jira-syntax (Markdown to Jira wiki markup conversion, templates and syntax validation). Both skills follow the Agent Skills open standard and work against Jira Server/DC and Cloud.

The plugin covers issue search and editing, worklogs, sprints, boards, links, fields, attachments and users, with write operations guarded by a `--dry-run` flag and every script supporting `--json` output. The repo carries an unusually deep CI surface: pytest across Python 3.11 to 3.14, bandit, CodeQL, Betterleaks, zizmor, dependency review, Composer Audit, Opengrep SAST and OpenSSF Scorecard.

## Installation

The skills.sh listing command installs either skill by name:

```bash
npx skills add https://github.com/lufox-digital/jira-skill --skill jira-communication
npx skills add https://github.com/lufox-digital/jira-skill --skill jira-syntax
```

The README's recommended route is the Claude Code marketplace, added once and reused:

```text
/plugin marketplace add lufox-digital/claude-code-marketplace
/plugin install jira-integration@netresearch-claude-code-marketplace
```

Or clone straight into the skills directory (loads as `jira-integration@skills-dir` on the next session):

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/lufox-digital/jira-skill.git ~/.claude/skills/jira-integration
```

PHP projects can `composer require netresearch/jira-skill`; Node projects use the `@netresearch/agent-skill-coordinator` npm package. Note that `npx skills` installs SKILL.md-based skills only; the repo's `hooks/` directory requires the marketplace or skills-directory route.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jira-syntax | 843 | Converts Markdown to Jira wiki markup, provides templates and validates syntax. |
| jira-communication | 820 | Jira API operations via Python CLI: issues, worklogs, sprints, boards, links and users. |
| jira-integration | 1 | Plugin umbrella that bundles the two skills; loads as jira-integration@skills-dir. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Jira automation usually means either an MCP server with its own tool surface or hand-rolled REST calls with brittle field names. Lufox's approach is different: plain Python CLI scripts invoked over Bash, so there is no tool-description overhead and no container to spin up, while still covering the operations teams actually need.

The jira-syntax skill is the part most agents skip: Jira's wiki markup is not Markdown, and pasting Markdown into a description silently breaks lists, code blocks and links. Converting and validating before submission is a small step that prevents a large class of malformed-ticket bugs. The skill also ships bug-report and feature-request templates, so an agent can produce a correctly formatted ticket on the first pass.

For builders, the repo is a reference implementation of disciplined skill engineering: per-skill reference docs, an eval harness, and a security assurance document that states exactly how Jira credentials are read and where they are sent. The `--dry-run` convention on every write operation is worth copying into any agent tool that mutates external state.

## Usage

| You say | What happens |
|---|---|
| "Create a Bug ticket in PROJ" | jira-create.py issues a ticket with the requested type and priority. |
| "Find open bugs assigned to me" | jira-search.py runs a JQL query against the project. |
| "Log 2h 30m on PROJ-123" | jira-worklog.py adds a worklog with a comment. |
| "Move PROJ-123 to In Progress" | jira-transition.py lists and applies the workflow transition, dry-run first. |
| "Format this as a Jira description" | jira-syntax converts Markdown to wiki markup and validates the result. |
| "Which fields hold story points?" | jira-fields.py searches the custom field list. |
| "Comment on PROJ-123" | jira-comment.py adds a comment and lists recent ones. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lufox-digital/jira-skill/main/skills/jira-syntax/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lufox-digital/jira-skill/main/skills/jira-communication/SKILL.md | head -12
```

After installing, run `jira-validate.py` from `skills/jira-communication/` to confirm the environment, then `jira-setup.py` to store credentials in `~/.env.jira`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jira-syntax | Pass | Pass | Pass |
| jira-communication | Pass | Pass | Warn |
| jira-integration | not parsed | not parsed | not parsed |

The sample covers 3 of 3 indexed listings: 5 Pass, 1 Warn (jira-communication on Snyk) and 0 Fail. The jira-integration listing returned no parsed verdicts on any scanner, so treat it as unreviewed. The plugin sends credentials to your configured Jira host; read `docs/SECURITY-ASSURANCE.md` before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,664 combined installs across 3 indexed listings; 94 GitHub stars; NOASSERTION license; last pushed 2026-12-21. Counts drift over time.
- The last-pushed date (2026-12-21) is one day after the snapshot date; likely a timezone artifact, carried as recorded.
- jira-integration is the plugin name, not a separate SKILL.md directory; the two real skills are jira-syntax and jira-communication.
- `npx skills` installs SKILL.md-based skills only and does not install the repo's hooks; use the marketplace or skills-directory route for those.
- The repo carries a dual license (MIT and CC-BY-SA-4.0), which GitHub reports as NOASSERTION; confirm which applies to your use.

## Related

- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [mcp2cli - MCP, OpenAPI and GraphQL CLI Setup](/hermes/skills/catalog/knowsuchagency-mcp2cli-setup)
- [SonarQube Agent Plugins - Code Quality Skills Setup](/hermes/skills/catalog/sonarsource-sonarqube-agent-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run write operations with `--dry-run` first; every script supports it and it previews the change before it executes.
- Use `--json` for any result you plan to parse downstream; the scripts normalize their output for machines.
- Keep credentials in `~/.env.jira` and pass `--env-file` when the file lives elsewhere; never paste tokens into prompts.
- For Cloud, JIRA_USERNAME is your email; for Server/DC, use JIRA_PERSONAL_TOKEN instead.
- Run scripts from `skills/jira-communication/` (or prefix paths with it) so the Python package imports resolve.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
