---
title: "Subagent Cortex Code - Snowflake Routing Skill Setup"
description: "snowflake-labs/subagent-cortex-code: 1.6K combined installs, routes Snowflake work to the Cortex Code CLI with security envelopes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/subagent-cortex-code-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "snowflake", "cortex", "routing"]
---

# Subagent Cortex Code - Setup Guide

**Source:** [snowflake-labs/subagent-cortex-code](https://www.skills.sh/snowflake-labs/subagent-cortex-code) via skills.sh - 1.6K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [snowflake-labs/subagent-cortex-code](https://github.com/snowflake-labs/subagent-cortex-code), 65 stars, NOASSERTION license (README cites a Snowflake Skills License), branch main, last pushed 2026-11-17, not archived. The installable skill ships at skills/cortex-code/SKILL.md; integrations/ holds per-agent installers and notes for Claude Code, Codex, Cursor and a standalone CLI tool.

**Category:** Developer tools - Snowflake-to-Cortex Code routing skill for coding agents

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 2 Pass, 1 Warn, 0 Fail verdicts across the three scanners. Socket reports a Warn, and the repository carries a NOASSERTION license rather than a standard permissive SPDX identifier.

Cortex Code (snowflake-labs/subagent-cortex-code) is a routing skill from Snowflake Labs that hands Snowflake-specific work from a coding agent to the Cortex Code CLI and leaves everything else to the host agent. The skill's detection covers Snowflake databases, warehouses, schemas, SQL, Cortex AI features, Snowpark, dynamic tables, data governance and Snowflake security, and it explicitly declines local file work, general programming, non-Snowflake databases and unrelated infrastructure.

The skill wraps routing in a security layer: three approval modes (prompt, auto, envelope_only), four permission envelopes (RO, RW, RESEARCH, DEPLOY, with NONE rejected), PII sanitization, credential blocking, HMAC-signed caching and tamper-evident JSONL audit logging. It supports Claude Code, Cursor, Windsurf, GitHub Copilot and Codex, plus the 40+ "universal" agents the skills CLI knows, and runs fully headless with stream-JSON output.

## Installation

Install the skill via the skills CLI:

```bash
npx skills add snowflake-labs/subagent-cortex-code --copy --global
```

For Claude Code, move it into the Claude Code skills directory:

```bash
mv ~/.agents/skills/cortex-code ~/.claude/skills/cortex-code
```

Prerequisite for all agents: the Cortex Code CLI installed and configured.

```bash
which cortex
cortex connections list
```

Codex uses a separate CLI installer (not npx):

```bash
git clone https://github.com/Snowflake-Labs/subagent-cortex-code.git
cd subagent-cortex-code
bash integrations/codex/install.sh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cortex-code | 1,579 | Routes Snowflake-related operations to the Cortex Code CLI for specialized Snowflake expertise, with smart routing and security envelopes |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The routing principle is clean: only Snowflake operations go to Cortex Code; everything else stays with the host agent. That means a Hermes agent can delegate data-warehouse expertise to a purpose-built CLI instead of trying to hold Snowflake-specific knowledge itself, and the trigger list (Snowpark, dynamic tables, Cortex Analyst, semantic views) keeps the handoff predictable. The security layer is the more general lesson - a skill that shells out to an external tool benefits from an approval gate, a permission envelope and an audit trail, and this one ships all three with hash-chained JSONL logs and a PII sanitizer. The headless mode (`cortex -p ... --output-format stream-json`) is also a concrete pattern for invoking an external CLI from an agent with no TTY.

## Usage

| You say | What happens |
|---|---|
| "How many databases do I have in Snowflake?" | Routes to Cortex Code, which runs the query under a read-only envelope after approval |
| "Analyze this Snowflake table for data quality" | Detects the Snowflake trigger, routes to Cortex, and returns the analysis while the agent handles surrounding context |
| "Create a Cortex Analyst for macroeconomic questions" | Routes to Cortex Code, which generates a semantic model and deploys a Cortex Analyst |
| "Edit this local Python file" | Stays with the host agent - local file work is explicitly not routed |
| "Run this SQL against my PostgreSQL instance" | Stays with the agent - non-Snowflake databases are out of scope |

## Verification

Confirm the skill landed:

```bash
ls ~/.claude/skills/cortex-code/SKILL.md
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/snowflake-labs/subagent-cortex-code/main/skills/cortex-code/SKILL.md
```

For the CLI path, confirm the tool is on PATH:

```bash
cortexcode-tool --version
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cortex-code | Pass | Pass | Warn |

Across the 1 sampled skill there are 2 Pass, 1 Warn and 0 Fail cells; Socket reports the Warn.

## Limitations

- Snapshot data, verified 2026-12-03: 1,579 combined installs across 1 indexed listing; 65 GitHub stars; NOASSERTION license; last pushed 2026-11-17. Counts drift over time.
- The repository is licensed NOASSERTION (the README cites a Snowflake Skills License); treat it as source-available rather than a standard OSI permissive license and review LICENSE before redistributing.
- It requires the Cortex Code CLI plus an active Snowflake connection; the skill routes to Cortex but does not provision one.
- Socket reports a Warn on the sampled skill; re-check the security pages on skills.sh before production use.
- Codex installs differently from every other agent (a dedicated install.sh rather than npx), so follow the per-agent instructions.

## Related

- [Claude Cortex - Multi-Model Development Orchestration](/hermes/skills/catalog/claude-cortex-setup)
- [Context Engineering Kit - Prompt and MCP Setup](/hermes/skills/catalog/context-engineering-kit-setup)
- [Multi-Agent Review - Adversarial Code Review Setup](/hermes/skills/catalog/multi-agent-review-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Default to approval_mode "prompt"; auto and envelope_only are trusted opt-in modes that may need an organization policy override.
- Copy config.yaml.example to config.yaml to set the approval mode and allowed envelopes.
- Start with the RO envelope for read-only questions and escalate only when a task needs writes.
- On Codex, use the cortexcode-tool CLI (bash integrations/codex/install.sh), never npx.
- If a Codex command stalls waiting for approval, check ~/.local/lib/cortexcode-tool/config.yaml for the approval mode.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
