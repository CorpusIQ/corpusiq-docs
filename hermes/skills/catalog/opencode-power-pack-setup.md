---
title: "OpenCode Power Pack - Multi-Harness Skills Setup"
description: "waybarrios/opencode-power-pack: 4.7K combined installs. 55 portable skills for Claude Code, Codex, OpenCode and Pi: review, security, design and ML."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/opencode-power-pack-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "opencode", "codex", "security review"]
---

# OpenCode Power Pack - Setup Guide

**Source:** [waybarrios/opencode-power-pack](https://www.skills.sh/waybarrios/opencode-power-pack) via skills.sh - 4.7K combined installs across 56 indexed listings; first seen 2026-12-01 (Dec 1 sweep)

**GitHub:** [waybarrios/opencode-power-pack](https://github.com/waybarrios/opencode-power-pack), 562 stars, MIT license, branch main, last pushed 2026-11-30, not archived. Skills live in skills/<name>/SKILL.md at the repo root, packaged as a Claude Code plugin, Codex plugin, OpenCode plugin and Pi package.

**Category:** Multi-Harness Agent Skills - code review, security audit, feature development, frontend design and Hugging Face tooling

**Quality Tier:** 🟠 Orange - 55 Pass, 4 Warn and 1 Fail cell across the 20-skill sample: insecure-defaults (Snyk) carries the Fail cell.

opencode-power-pack is a distribution of fifty-five SKILL.md workflows that targets four harnesses at once: Claude Code, Codex, OpenCode 1 and 2, and Pi. It wraps upstream skills, largely Anthropic's official Claude Code plugins and skills plus obra/superpowers for the OpenCode registration pattern, into a namespaced Claude Code plugin, a Codex marketplace plugin, an OpenCode plugin and a Pi package, with immutable provenance recorded in UPSTREAMS.json and THIRD_PARTY_NOTICES.md.

The README's What's Inside table groups the skills into review, feature development, design, code quality, research, authoring and a large Hugging Face catalog covering model discovery, local inference, training, Spaces and SageMaker deployment. Three skills, code-explorer, code-architect and code-reviewer, double as read-only specialist agents dispatched by the feature-dev workflow. An opt-in fail-closed sandbox runner gives all four agents one least-privilege capability contract.

## Installation

The package supports four harnesses plus a portable npm installer. Prerequisites are Git and Node.js 20.11.0 or newer.

Selective npm install into the shared .agents/skills location recognized by Codex, OpenCode and Pi:

```bash
npx @waybarrios/opencode-power-pack list
npx @waybarrios/opencode-power-pack install --profile recommended
npx @waybarrios/opencode-power-pack install code-review security-review
```

Claude Code plugin (run inside Claude Code):

```text
/plugin marketplace add waybarrios/opencode-power-pack
/plugin install opencode-power-pack@opencode-power-pack
```

Codex plugin:

```bash
codex plugin marketplace add waybarrios/opencode-power-pack --ref main
codex plugin add opencode-power-pack@opencode-power-pack
```

OpenCode plugin (from GitHub):

```bash
opencode plugin add "opencode-power-pack@git+https://github.com/waybarrios/opencode-power-pack.git"
```

On OpenCode 1 the equivalent install is `opencode plugin --global "opencode-power-pack@git+https://github.com/waybarrios/opencode-power-pack.git"`.

Pi package:

```bash
pi install git:github.com/waybarrios/opencode-power-pack
```

A global npm install provides the `opencode-power-pack` CLI and the opt-in sandbox runner:

```bash
npm install --global @waybarrios/opencode-power-pack
opencode-power-pack sandbox doctor
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| security-review | 767 | Security review of pending git changes for exploitable vulnerabilities |
| code-review | 484 | Multi-agent pull request review with confidence filtering |
| code-explorer | 153 | Tracing a feature across a codebase before modifying it |
| agents-md-improver | 153 | Auditing and improving AGENTS.md and CLAUDE.md project rules |
| frontend-design | 148 | Building distinctive, accessible frontend interfaces |
| feature-dev | 144 | Seven-phase feature implementation workflow |
| code-reviewer | 142 | Focused review of a small local change set |
| code-architect | 141 | File-level architecture and implementation blueprint |
| mcp-builder | 112 | Building MCP servers in Python or TypeScript |
| skill-creator | 107 | Creating and improving SKILL.md workflows |
| code-quality | 71 | Linting, complexity and quality gates across languages |
| ai-slop | 68 | Judging whether a design is generic AI slop |
| security-threat-model | 66 | Repository-grounded AppSec threat modeling |
| design-patterns | 65 | Pattern trade-offs in Rust, TS/React and Django/Python |
| agents-md-revise | 65 | Capturing session learnings into project rules |

The remaining 41 indexed listings range from 6 to 64 installs.

## Why This Matters for Hermes Agents

opencode-power-pack is a reference for packaging one skill set across multiple harnesses. It shows how a single SKILL.md directory can be surfaced as a namespaced Claude Code plugin, a Codex marketplace plugin, an OpenCode plugin and a Pi package, with the host-specific orchestration (namespacing, subagent registration, permission maps) kept in per-host adapters rather than duplicated in each skill. The three read-only specialist roles (code-explorer, code-architect, code-reviewer) model least-privilege subagent design, and the sandbox contract maps every skill to a default capability profile with explicit escalation checks. For a Hermes agent builder the suite is a clean example of provenance discipline: UPSTREAMS.json pins every upstream source, and THIRD_PARTY_NOTICES.md records attribution and license for each adaptation. The security-review and feature-dev skills also demonstrate how to encode multi-step, gate-checked workflows as plain Markdown that any agent can follow.

## Usage

| You say | What happens |
|---|---|
| "Review my current branch" | security-review or code-review checks pending changes for vulnerabilities and bugs |
| "Build me a logout button" | feature-dev runs its seven-phase workflow through explorer, architect and reviewer |
| "Design a pricing page" | frontend-design produces a distinctive interface and self-checks accessibility |
| "Audit my AGENTS.md" | agents-md-improver grades the rules file and proposes targeted edits |
| "Write an MCP server for this API" | mcp-builder guides a FastMCP or MCP SDK implementation |
| "Is this design AI slop?" | ai-slop applies the rubric and returns severity and repair actions |

## Verification

After installing, confirm the skills registered with the host. For OpenCode 2:

```bash
opencode debug agents
```

For Codex:

```bash
codex plugin list --marketplace opencode-power-pack
```

For Pi:

```bash
pi list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/waybarrios/opencode-power-pack/main/skills/security-review/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| security-review | Pass | Pass | Warn |
| code-review | Pass | Pass | Warn |
| code-explorer | Pass | Pass | Pass |
| agents-md-improver | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| feature-dev | Pass | Pass | Pass |
| code-reviewer | Pass | Pass | Pass |
| code-architect | Pass | Pass | Pass |
| mcp-builder | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Pass |
| code-quality | Pass | Pass | Pass |
| ai-slop | Pass | Pass | Pass |
| security-threat-model | Pass | Pass | Pass |
| design-patterns | Pass | Pass | Pass |
| agents-md-revise | Pass | Pass | Pass |
| supply-chain-risk-auditor | Pass | Pass | Warn |
| differential-review | Pass | Pass | Pass |
| vuln-report | Pass | Pass | Pass |
| insecure-defaults | Pass | Pass | Fail |
| codeql | Pass | Pass | Warn |

Across the 20 sampled skills there are 55 Pass, 4 Warn and 1 Fail cell. The single Fail is insecure-defaults (Snyk); the Warns are security-review, code-review, supply-chain-risk-auditor and codeql.

## Limitations

- Snapshot data, verified 2026-12-01: 4,650 combined installs across 56 indexed listings; 562 GitHub stars; MIT license (wrapper, with Apache-2.0 and MIT upstream components); last pushed 2026-11-30. Counts drift over time.
- The README and package describe fifty-five skills, while the skills.sh index counts 56 listings; wooyun-legacy (6 installs) is indexed but has no skills/ directory in the current tree.
- The bundled skills are modified upstream works under mixed licenses; review THIRD_PARTY_NOTICES.md and UPSTREAMS.json before redistribution.
- The sandbox runner is opt-in and its contract is advisory until a host adapter is active; sandbox doctor must run inside the agent session that will execute commands.
- Windows native support fails closed and WSL1 is unsupported; the sandbox runner needs macOS Seatbelt or Linux bubblewrap, socat and rg.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Codex - Delegate Coding Tasks to OpenAI Codex CLI](/hermes/skills/catalog/codex-setup)
- [OpenCode Skills - Interface Design and Review Suite Setup](/hermes/skills/catalog/opencode-skills-setup)
- [Superpowers - Agentic Skills Framework Setup](/hermes/skills/catalog/superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the selective npm installer and a profile (recommended, review, security) before adopting the full plugin on any host.
- Prefer the namespaced Claude Code plugin for Claude Code; the selective installer targets the portable .agents/skills location used by Codex, OpenCode and Pi.
- Run sandbox doctor inside the same agent session that will execute sandbox exec, and keep the whole exec invocation in one host shell call.
- Read THIRD_PARTY_NOTICES.md before redistributing these skills, since most skills are adapted from Anthropic's upstream work.
- Use code-review for merge decisions and code-reviewer for focused, single-file iteration.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
