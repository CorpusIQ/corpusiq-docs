---
title: "Agents Best Practices - Harness Design Skill Setup"
description: "Setup guide for denissergeevitch/agents-best-practices: 1.2K combined installs across 1 listing; provider-neutral agentic harness design and audit."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/denissergeevitch-agents-best-practices-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "agent harness", "agent design", "observability"]
---

# Agents Best Practices - Setup Guide

**Source:** [DenisSergeevitch/agents-best-practices](https://www.skills.sh/denissergeevitch/agents-best-practices) via skills.sh - 1.2K combined installs across 1 indexed listing; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)
**GitHub:** 2,459 stars, MIT license, `main` branch, last pushed 2026-10-19. A single SKILL.md at the repo root plus a `references/` directory of 27 topical guides, an `assets/` directory of illustrations, and an icon.jpeg.
**Category:** Agent harness design, runtime architecture, and production readiness
**Quality Tier:** 🟢 Production - MIT license; the single sampled skill passes all three auditors (Gen Agent Trust Hub, Socket, and Snyk).

denissergeevitch/agents-best-practices is a provider-neutral Agent Skill for designing, generating MVP blueprints for, auditing, refactoring, and explaining agentic harnesses. It targets Codex and Claude Code but applies to any agent harness, and it reaches beyond coding agents: research, support, operations, sales, finance, and data analysis agents all need the same runtime discipline.

The skill's core premise is that the model proposes and the harness acts. It defines a provider-neutral loop of instructions, context builder, model call, tool proposal, validation, permission decision, execution or approval pause, observation, and next step. Its references span MVP blueprints, coding agents, architecture, always-on agents, realtime voice, environment-adaptive tools, speculative tool execution, planning, workflow orchestration, adaptive teams, self-refining recursive harnesses, context and memory, prompt caching, skills and connectors, security and observability, and evals.

## Installation

```bash
# Global install (any compatible agent)
npx skills add DenisSergeevitch/agents-best-practices -g
```

Manual install paths:

```bash
# Codex
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/DenisSergeevitch/agents-best-practices.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/agents-best-practices"
```

```bash
# Claude Code, user-level
mkdir -p "$HOME/.claude/skills"
git clone https://github.com/DenisSergeevitch/agents-best-practices.git \
  "$HOME/.claude/skills/agents-best-practices"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agents-best-practices | 1,158 | Provider-neutral guidance for designing, auditing, refactoring, and explaining agentic harnesses, with MVP blueprints, permission models, budgets, and evals. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

Most agent failures are runtime failures, not prompt failures: no step, time, token, or cost budget; compaction that drops active approvals; tool results that mix trusted and untrusted data; no event trace from model output to tool call to observation. This skill gives a Hermes agent a framework for diagnosing and fixing those layers rather than endlessly rewriting prompts.

The guidance is deliberately provider-neutral and audit-first. It separates risk classes so reads, drafts, writes, external messages, financial actions, and destructive actions take different permission paths, and it requires approval records outside the model for high-risk side effects. That maps directly onto a Hermes agent's approval and guardrail design.

It is also honest about scope: it is not a multi-agent framework by default, and it does not replace runtime authorization, sandboxing, or audit logs. The single-agent MVP comes first, and broader autonomy follows measured failures, which keeps an agent from over-engineering a harness before it has evidence.

## Usage

| You say | What happens |
|---|---|
| "Build an agent for account renewal risk" | The skill generates an approval-gated Level 2 harness MVP with a core loop and minimal typed tools. |
| "Audit my agent harness" | It identifies runtime-level failure points and returns a fix order for budgets, compaction, and evals. |
| "Design tools and permissions for my ops agent" | It splits tools by risk class and wraps each action as a narrow typed tool with deterministic permission checks. |
| "Add planning mode without making the agent passive" | It applies the planning-and-goals reference for approval-gated execution. |
| "How should I evaluate my agent harness?" | It points to the evals reference for eval strategy, test cases, and trace grading. |
| "What should I check before launch?" | It applies the checklists reference for implementation and audit checklists. |

## Verification

Confirm the skill landed in the agent skills directory after install, and probe the root SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/DenisSergeevitch/agents-best-practices/main/SKILL.md
```

```bash
npx skills add DenisSergeevitch/agents-best-practices -g
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

The single sampled skill passes all three auditors (Gen Agent Trust Hub, Socket, and Snyk).

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agents-best-practices | Pass | Pass | Pass |

The sample covers the 1 indexed listing.

## Limitations

- Snapshot data, verified Dec 11, 2026: 1,158 combined installs across 1 indexed listing; 2,459 GitHub stars; MIT license; last pushed 2026-10-19. Counts drift over time.
- The skill is a single indexed listing, so the table carries its single row and no smaller listing follows.
- It is guidance, not a runtime: it does not replace authorization, sandboxing, or audit logs.
- It is not a multi-agent framework by default; the single-agent MVP comes first, and broader autonomy follows measured failures.

## Related

- [Agently Skills - Framework Agent Development Setup](/hermes/skills/catalog/agently-skills-setup)
- [Paseo Skills - A Fleet of Coding Agents](/hermes/skills/catalog/paseo-orchestration-skills-setup)
- [Agent Stuff - Agent Skill Toolkit for Builders](/hermes/skills/catalog/agent-stuff-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read SKILL.md first, then references/mvp-agent-blueprint.md when the user asks to build an agent.
- Start from the single-agent MVP and add goal loops, connectors, and autonomy only after measured failures justify them.
- Keep draft and commit separate: high-risk side effects need approval records outside the prompt.
- The skill self-updates against the repo's `main` revision and preserves local changes and installer-managed copies.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
