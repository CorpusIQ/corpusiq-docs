---
title: "Skills for OpenCode - Engineering Workflow Suite Setup"
description: "tusharkrbarman/skills-for-open-code: 2,853 installs across 96 listings; OpenCode skills, agents and commands for security, database and frontend delivery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skills-for-open-code-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "opencode", "security", "frontend", "git workflow"]
---

# Skills for OpenCode - Setup Guide

**Source:** [tusharkrbarman/skills-for-open-code](https://www.skills.sh/tusharkrbarman/skills-for-open-code) via skills.sh - 2.9K combined installs across 96 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [tusharkrbarman/skills-for-open-code](https://github.com/tusharkrbarman/skills-for-open-code), 31 stars, MIT license, branch main, last pushed 2026-06-11, not archived. 184 SKILL.md files in a 444-file tree. Under .opencode/skills/<name>/, with agents, commands, prompts and tools alongside the skill folders.

**Category:** OpenCode Workflow Skills - security review, database migrations, git conventions and frontend delivery in one .opencode workspace.

**Quality Tier:** 🟠 Orange - skill-comply carries a Snyk Fail plus Warn cells on both other scanners, and the rest of the sample is Pass or Warn.

A ready-to-copy `.opencode` workspace: skills for everyday engineering tasks, plus the agents, slash commands, prompts and tools that make them routable. The skill surface is broad - security scanning and review, bounty hunting, database migrations, git workflow, frontend design and patterns, Laravel TDD - and each one ships as a plain SKILL.md directory that also works in Claude Code or any agent that reads the format.

Two skills are unusually specific to agent operations. `security-scan` audits a `.claude/` configuration for misconfigurations and injection risks across CLAUDE.md, settings.json, MCP servers, hooks and agent definitions. `skill-comply` tests whether your skills and rules are actually followed, by generating scenarios at three prompt-strictness levels and classifying the behavioural sequences the agent produces. `autonomous-agent-harness` takes the opposite path and turns the agent into a scheduled, memory-backed loop using native crons and MCP tools.

## Installation

```bash
# Clone the workspace, then copy the skills you want
git clone https://github.com/tusharkrbarman/SkillsForOpenCode.git
cp -r SkillsForOpenCode/.opencode/skills/* ~/.claude/skills/

# Or drop the whole .opencode workspace into a project
cp -r SkillsForOpenCode/.opencode /path/to/project/
```

The repository is an OpenCode workspace, so a project copy also brings agents, commands and tool definitions with it. Copying only the skill folders keeps an existing OpenCode setup unchanged.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| security-scan | 32 | Audit a .claude configuration for misconfigurations and injection risks across settings, MCP servers and hooks. |
| security-review | 32 | Security checklist for auth, user input, secrets, API endpoints and payment features. |
| database-migrations | 32 | Schema and data migration practice across PostgreSQL, MySQL and common ORMs, including rollbacks. |
| strategic-compact | 31 | Suggest context compaction at task boundaries instead of arbitrary auto-compaction. |
| skill-comply | 31 | Measure whether skills and rules are actually followed, with generated scenarios and compliance rates. |
| security-bounty-hunter | 31 | Hunt remotely reachable, reportable vulnerabilities in a repository instead of local-only noise. |
| laravel-tdd | 31 | Test-driven Laravel work with PHPUnit and Pest, factories, fakes and coverage targets. |
| hookify-rules | 31 | Author hookify rules and their syntax for automated session hooks. |
| git-workflow | 31 | Branching, commit conventions, rebase versus merge and conflict resolution. |
| frontend-slides | 31 | Build animation-rich HTML presentations or convert PowerPoint decks to web slides. |
| frontend-patterns | 31 | React and Next.js patterns for state, performance and UI structure. |
| frontend-design | 31 | Production-grade interface design direction when visual quality matters as much as code. |
| architecture-decision-records | 31 | Capture architectural decisions during sessions as an ADR log with alternatives and rationale. |
| autonomous-agent-harness | 31 | Turn the agent into a scheduled, memory-backed loop using native crons and MCP tools. |
| automation-audit-ops | 31 | Inventory live, broken, redundant and missing jobs, hooks, connectors and MCP servers. |
| agent-introspection-debugging | 31 | Structured self-debugging for agent failures: capture, diagnose, recover, report. |

The remaining 80 indexed listings range from 29 to 30 installs.

## Why This Matters for Hermes Agents

The two skills worth installing even if nothing else fits are the ones that police the agent itself. `skill-comply` answers a question most agent setups never measure - did the agent actually follow the skill it was given - and `security-scan` treats the agent configuration as an attack surface, which it is once MCP servers and hooks hold credentials. The rest of the suite is conventional but well organised, and the `.opencode` layout means an OpenCode user gets routing, commands and skills in one copy rather than three separate installs. The autonomous-agent-harness skill overlaps directly with how Hermes already runs, so read it as a comparison of approaches rather than a replacement.

## Usage

| You say | What happens |
|---|---|
| "Scan my agent configuration for risky settings" | security-scan reviews settings.json, hooks, MCP entries and agent definitions. |
| "Are my skills actually being followed?" | skill-comply generates scenarios, runs them and reports compliance rates. |
| "Write a zero-downtime migration for this table" | database-migrations applies the schema and rollback pattern for your database. |
| "Review this endpoint for security issues" | security-review runs the checklist for auth, input handling and secrets. |
| "Build a slide deck from this outline" | frontend-slides produces an animated HTML presentation. |
| "What is running in my automation stack?" | automation-audit-ops inventories jobs, hooks, connectors and MCP servers. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/security-scan/SKILL.md
# Read the configuration scan contract
curl -s https://raw.githubusercontent.com/tusharkrbarman/SkillsForOpenCode/main/.opencode/skills/security-scan/SKILL.md | head -n 12
# List the workspace skill folders
curl -s https://api.github.com/repos/tusharkrbarman/SkillsForOpenCode/contents/.opencode/skills | grep \"name\"
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| security-scan | Warn | Pass | Warn |
| security-review | Pass | Pass | Pass |
| database-migrations | Pass | Pass | Pass |
| strategic-compact | Pass | Pass | Pass |
| skill-comply | Warn | Warn | Fail |
| security-bounty-hunter | Pass | Warn | Pass |
| laravel-tdd | Pass | Pass | Pass |
| hookify-rules | Pass | Pass | Pass |
| git-workflow | Pass | Pass | Pass |
| frontend-slides | Pass | Pass | Pass |
| frontend-patterns | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| architecture-decision-records | Pass | Pass | Pass |
| autonomous-agent-harness | Pass | Warn | Warn |
| automation-audit-ops | Pass | Pass | Pass |
| agent-introspection-debugging | Pass | Pass | Pass |
| opensource-pipeline | Pass | Pass | Pass |
| code-tour | Pass | Pass | Pass |
| seo | Pass | Pass | Warn |
| rules-distill | Pass | Pass | Pass |

Of the 60 sampled cells, 51 are Pass, 8 are Warn, and 1 is Fail; the Fail cell sits on skill-comply.

## Limitations

- Snapshot data, verified 2026-12-05: 2,853 combined installs across 96 indexed listings; 31 GitHub stars; MIT; last pushed 2026-06-11. Counts drift over time.
- Last push was 2026-06-11, so the frontend and framework conventions predate the latest major releases.
- The 96 indexed listings are far more than the skill folders in the tree, so the install index includes aliases and prompt entries.
- The workspace assumes OpenCode conventions; copying the whole `.opencode` directory into an unrelated project can override existing agents and commands.
- Some skills encode tool-specific rules (hookify, Laravel, React) that do not apply outside those stacks.
- The README is a feature tour rather than an installation reference, so read the folder you intend to copy first.

## Related

- [OpenCode Skills - Setup and Skill Layout](/hermes/skills/catalog/opencode-skills-setup)
- [Alibaba Open Code Review - AI Code Review CLI Setup](/hermes/skills/catalog/alibaba-open-code-review-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy individual skill folders unless you want the whole workspace; the .opencode directory carries agents and commands too.
- Run skill-comply after installing a new skill: it is the only check here that tests whether guidance is obeyed.
- Treat security-scan as a recurring audit of your agent configuration, not a one-time install step.
- Pair database-migrations with your own rollback test; the skill documents practice, not your schema.
- Read autonomous-agent-harness as a design comparison if you already run Hermes crons and memory.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
