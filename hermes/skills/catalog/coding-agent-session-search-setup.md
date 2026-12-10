---
title: "Coding Agent Session Search (cass) - Setup Guide"
description: "dicklesworthstone/coding_agent_session_search: 3.5K combined installs across 1 indexed listing; cass indexes and searches local coding agent history."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/coding-agent-session-search-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "session search", "cli", "rust"]
---

# Coding Agent Session Search (cass) - Setup Guide

**Source:** [dicklesworthstone/coding_agent_session_search](https://www.skills.sh/dicklesworthstone/coding_agent_session_search) via skills.sh - 3.5K combined installs across 1 indexed listing; surfaced in the December 10, 2026 sweep

**GitHub:** [Dicklesworthstone/coding_agent_session_search](https://github.com/Dicklesworthstone/coding_agent_session_search), 1,336 stars, NOASSERTION license, branch main, last pushed 2026-12-09, not archived. The cass skill lives at the repo root as SKILL.md, with the full Rust CLI and TUI alongside it.

**Category:** Local coding agent session history search and indexing.

**Quality Tier:** 🟠 Community. The single sampled skill (cass) carries Fail on Gen Agent Trust Hub and Socket, and Warn on Snyk.

coding-agent-session-search (cass) is a Rust CLI and TUI that indexes and searches local coding agent session history, normalizing the storage formats of 30-plus agents (Codex, Claude Code, Gemini CLI, Cursor, Aider, Copilot, and more) into one searchable timeline. It is purpose-built for agent consumption: a robot mode emits JSON, a pack command produces cited evidence bundles for handoffs, and hybrid search adds an optional local MiniLM semantic tier.

The skill file at the repo root teaches an agent to drive the cass binary. Never run bare cass in an agent context, because it launches an interactive TUI; use the --robot or --json flags for machine-readable output.

## Installation

Install the skill (generic skills.sh form; the README documents the binary, not the skill install):

```bash
npx skills add dicklesworthstone/coding_agent_session_search --skill cass -g
```

Install the cass binary from the README:

```bash
curl -fsSL "https://raw.githubusercontent.com/Dicklesworthstone/coding_agent_session_search/main/install.sh?$(date +%s)" -o /tmp/install-cass.sh
bash /tmp/install-cass.sh --easy-mode --verify
```

Or via a package manager:

```bash
brew install dicklesworthstone/tap/cass
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cass | 3,535 | Unified CLI/TUI that indexes and searches local coding agent session history across providers, with a robot mode for agent consumption. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

cass solves a real agent-amnesia problem: session history is scattered across agent-specific formats, and a solution found in one agent is invisible to another. The robot mode is the notable design choice, with stdout reserved for parseable JSON and diagnostics on stderr, so an agent can consume results without parsing prose. The pack command produces a token-budgeted, cited evidence bundle, which is the right shape for handing context to another agent or a human operator. Trust tiers and provenance keep relevance from being mistaken for correctness, a distinction most search tools skip. Everything stays local by default, so session history is not shipped off-machine. For a Hermes builder, the caveats are the Community tier (Fail verdicts on two auditors) and the alpha-status Rust toolchain.

## Usage

| You say | What happens |
|---|---|
| Find where we fixed this auth bug before | cass search runs a scoped lexical or hybrid query over the local archive and returns cited hits. |
| What did the last session on this project decide | cass sessions lists the current or recent sessions for the workspace. |
| Build a cited handoff for another agent | cass pack produces a token-budgeted evidence bundle with provenance and trust tiers. |
| Index all my local agent history | cass index normalizes and indexes the sessions from every discovered agent store. |
| Check whether the archive is ready | cass triage reports readiness, next steps, and any maintenance needed, as JSON. |
| Export this session as a page | cass export-html renders a styled, optionally encrypted HTML export. |

## Verification

```bash
npx skills list | grep cass
cass --version
cass search --help
curl -sL https://raw.githubusercontent.com/Dicklesworthstone/coding_agent_session_search/main/SKILL.md | head -20
```

The SKILL.md path at the repo root resolves (HTTP 200), and the skills.sh source page resolves (HTTP 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cass | Fail | Fail | Warn |

1 of 1 indexed listing sampled carries real verdicts.

## Limitations

- Snapshot data, verified 2026-12-10: 3,535 combined installs across 1 indexed listing; 1,336 GitHub stars; NOASSERTION license; last pushed 2026-12-09. Counts drift over time.
- The single sampled skill (cass) carries Fail on Gen Agent Trust Hub and Socket; audit before production use.
- GitHub reports NOASSERTION while the README badges the license as MIT + OpenAI/Anthropic Rider, so treat it as source-available rather than a standard OSI license.
- The project is alpha-status software pinned to a nightly Rust toolchain; the install script builds from source on unsupported hosts.
- Always use --robot or --json in agent contexts; bare cass launches a blocking interactive TUI.

## Related

- [QMD Skills - Local Markdown Search Engine Setup](/hermes/skills/catalog/tobi-qmd-setup)
- [Runable Memory - Agent Memory Store Setup](/hermes/skills/catalog/runablehq-memory-setup)
- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Never run bare cass in an agent context; always pass --robot or --json for machine-readable output.
- Start with cass triage --json as the one-shot readiness check before trusting search results.
- Use cass pack instead of search when you need a compact, cited evidence bundle to hand to another agent or a human.
- Semantic search is opt-in: cass models install downloads MiniLM only when you explicitly request it.
- Everything stays local by default; the only network calls are the explicit model download and configured remote syncs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
