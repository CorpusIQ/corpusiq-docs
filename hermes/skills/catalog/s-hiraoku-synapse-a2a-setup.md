---
title: "Synapse A2A Skills - Multi-Agent Orchestration Setup"
description: "s-hiraoku/synapse-a2a: 3.1K combined installs across 46 listings; A2A multi-agent orchestration and engineering skills for Claude, Codex and OpenCode."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/s-hiraoku-synapse-a2a-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "a2a", "orchestration"]
---

# Synapse A2A Skills - Setup Guide

**Source:** [s-hiraoku/synapse-a2a](https://www.skills.sh/s-hiraoku/synapse-a2a) via skills.sh - 3.1K combined installs across 46 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 19 stars, no LICENSE file, `main` branch, last pushed 2026-12-16, skills mirrored across `.agents/skills/`, `.claude/skills/` and `plugins/synapse-a2a/skills/` (846 files).
**Category:** Multi-agent orchestration / A2A protocol
**Quality Tier:** 🟠 Orange. 20 of 46 sampled skills, 3 scanners each: 51 Pass, 8 Warn, 1 Fail.

Synapse A2A is a framework that lets CLI agents (Claude Code, Codex, Gemini, OpenCode, GitHub Copilot CLI) collaborate over the Google A2A Protocol without changing their behavior. It transparently wraps each agent's input and output, auto-assigns ports, and adds agent-to-agent messaging, shared memory, a wiki and file locking.

The repo's 46 indexed listings split into the core Synapse skills (synapse-a2a, synapse-manager, synapse-reinst) and a large engineering tail covering React, API design, security auditing, testing, documentation and CI/PR automation. Two high-install listings, opencode-expert and code-quality, no longer have directories in the current tree; their descriptions below come from SKILL.md files at earlier commits.

## Installation

Install the CLI, then the skills (skills require GitHub CLI 2.90.0+):

```bash
pipx install synapse-a2a
gh skill install s-hiraoku/synapse-a2a synapse-a2a
gh skill install s-hiraoku/synapse-a2a synapse-manager
```

Then start agents in separate terminals:

```bash
synapse claude
synapse codex
```

The legacy `npx skills add s-hiraoku/synapse-a2a` path still works, but the README now recommends `gh skill install` for version pinning and provenance. Developers can run from source with `uv sync` or `pip install -e .`, and add gRPC support with `pip install "synapse-a2a[grpc]"`. Ports are auto-assigned by agent type (Claude 8100-8109, Gemini 8110-8119, Codex 8120-8129, OpenCode 8130-8139, Copilot 8140-8149).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| synapse-a2a | 382 | Inter-agent messaging, spawning, delegation, shared memory, wiki and file locking via the synapse CLI. |
| opencode-expert | 295 | OpenCode CLI guidance: commands, keyboard shortcuts, agents, slash commands, tools, skills and MCP servers. |
| synapse-reinst | 234 | Re-inject Synapse A2A instructions and SYNAPSE_AGENT_ID after a context reset or /clear. |
| security-audit | 161 | OWASP Top 10, dependency, authentication, authorization, input validation and secrets review. |
| system-design | 115 | Architecture decisions, trade-off evaluation and design documents with data flow and decision records. |
| synapse-manager | 113 | Multi-agent management: task delegation, progress monitoring, regression testing and cross-review. |
| code-simplifier | 102 | Structural cleanup: deduplication, branching simplification, naming and dead-code removal. |
| frontend-design | 100 | Production-grade frontend interfaces, design systems and visual quality review. |
| anthropic-skill-creator | 99 | Design, review and improve Claude/Codex skills using Anthropic's skill-building guide. |
| task-planner | 97 | Decompose large tasks into a dependency-ordered plan and distribute work across agents. |
| react-performance | 93 | React and Next.js performance: waterfalls, bundle size, server optimization and re-renders. |
| code-quality | 92 | Run ruff, mypy and pytest checks, then optionally simplify recently modified code. |
| code-review | 82 | Structured code reviews for correctness, readability, security and maintainability. |
| react-composition | 81 | Compound components, context state, explicit variants and React 19 composition patterns. |
| web-accessibility | 79 | WCAG compliance, semantic HTML, keyboard navigation, screen readers and forms. |
| project-docs | 79 | Project documentation (README, guides, API specs) with doc/code synchronization checks. |

The remaining 30 indexed listings range from 2 to 77 installs.

## Why This Matters for Hermes Agents

Most multi-agent tooling asks you to rebuild your agents around a new runtime. Synapse A2A wraps existing CLIs behind A2A servers, so Claude, Codex, Gemini, OpenCode and Copilot keep their own prompts and permissions and still exchange tasks, memory and file locks.

The non-invasive wrapper is the interesting architecture decision: agent identity rides in the SYNAPSE_AGENT_ID environment variable, a readiness gate returns 503 until each agent is initialized, and a file-safety layer prevents two agents from editing the same file. For anyone wiring agents together, those are the three primitives that prevent the usual cross-agent races.

The skills layer is what makes it usable day to day: synapse-a2a teaches the agent the send/reply/broadcast vocabulary, and synapse-manager encodes a delegation workflow with regression testing and cross-review. The engineering tail (React, API design, security, testing) is a general-purpose skill set that happens to ship alongside the framework.

## Usage

| You say | What happens |
|---|---|
| "Send a task to the Codex agent" | synapse send codex routes an A2A message; the sender is auto-detected from SYNAPSE_AGENT_ID. |
| "Start a Claude agent and a Codex agent" | synapse claude and synapse codex each start an A2A server on an auto-assigned port. |
| "Delegate this plan to a team of agents" | synapse-manager coordinates delegation, progress monitoring and cross-review. |
| "Watch this PR until CI is green" | pr-guardian polls every 5 minutes and auto-fixes conflicts, CI failures and review comments. |
| "Check code quality on my recent changes" | code-quality runs ruff, mypy and pytest, then optionally simplifies the code. |
| "Re-inject my Synapse identity after /clear" | synapse-reinst restores the A2A protocol and SYNAPSE_AGENT_ID. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/s-hiraoku/synapse-a2a/main/plugins/synapse-a2a/skills/synapse-a2a/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/s-hiraoku/synapse-a2a/main/plugins/synapse-a2a/skills/synapse-manager/SKILL.md | head -12
```

After installing, confirm the CLI is present with `pipx list`, and verify skills with `gh skill list` or by checking the central store under `~/.synapse/skills/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| synapse-a2a | Pass | Warn | Pass |
| opencode-expert | Pass | Pass | Warn |
| synapse-reinst | Pass | Pass | Pass |
| security-audit | Pass | Pass | Pass |
| system-design | Pass | Pass | Pass |
| synapse-manager | Warn | Pass | Pass |
| code-simplifier | Pass | Pass | Warn |
| frontend-design | Pass | Pass | Pass |
| anthropic-skill-creator | Pass | Pass | Warn |
| task-planner | Pass | Pass | Pass |
| react-performance | Pass | Pass | Pass |
| code-quality | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| react-composition | Pass | Pass | Pass |
| web-accessibility | Pass | Pass | Pass |
| project-docs | Pass | Pass | Pass |
| release | Pass | Pass | Warn |
| skill-creator | Pass | Warn | Fail |
| react-native | Pass | Pass | Pass |
| api-design | Pass | Pass | Pass |

The sample covers 20 of 46 indexed listings. Most pass cleanly; synapse-manager carries a Gen Agent Trust Hub Warn, synapse-a2a and skill-creator carry Socket Warns, and skill-creator is the only Snyk Fail, with Snyk Warns on opencode-expert, code-simplifier, anthropic-skill-creator, code-review and release.

## Limitations

- Snapshot data, verified 2026-12-17: 3,142 combined installs across 46 indexed listings; 19 GitHub stars; no LICENSE file; last pushed 2026-12-16. Counts drift over time.
- The repo metadata reports no LICENSE file even though the README badge claims MIT; treat licensing as unresolved until a LICENSE file lands.
- Two high-install listings (opencode-expert, code-quality) have no directory in the current tree; their descriptions came from SKILL.md files at earlier commits, so verify before relying on them.
- The recommended skill install path (gh skill install) requires GitHub CLI 2.90.0+, which is newer than many pinned environments.
- The framework wraps PTY-based CLIs, so Windows needs WSL2, and the A2A servers run as per-agent processes with auto-assigned ports.
- Skills are mirrored in three directories (.agents, .claude, plugins/synapse-a2a), so a skill edit must be synced across all three.

## Related

- [The Claude Protocol - Multi-Agent Orchestration Setup](/hermes/skills/catalog/avivk5498-the-claude-protocol-setup)
- [EvoMap ScriptsHub - GEP-A2A Agent Tools Setup](/hermes/skills/catalog/nowloady-evomapscriptshub001-setup)
- [Teneo Skills - Onchain Agent Network Setup](/hermes/skills/catalog/teneo-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer synapse list --json or the MCP list_agents tool for programmatic status instead of the interactive list.
- Wait until both agents show READY before sending; the readiness gate returns 503 during initialization.
- Pin skill installs to a release with gh skill install ... --pin so updates stay explicit.
- Use priority 5 as an emergency interrupt (SIGINT before the message) when an agent needs stopping.
- Keep file edits coordinated through synapse file-safety locking to avoid two agents writing the same file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
