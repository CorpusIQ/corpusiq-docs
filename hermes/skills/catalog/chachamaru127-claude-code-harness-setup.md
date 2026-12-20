---
title: "Claude Code Harness - Plan Work Review Setup"
description: "chachamaru127/claude-code-harness: 1.4K combined installs across 56 listings; plan, work, review and release workflow for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chachamaru127-claude-code-harness-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "code review", "orchestration"]
---

# Claude Code Harness - Setup Guide

**Source:** [chachamaru127/claude-code-harness](https://www.skills.sh/chachamaru127/claude-code-harness) via skills.sh - 1.4K combined installs across 56 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 3,248 stars, MIT license, `main` branch, last pushed 2026-12-14, skills at `skills/<name>/SKILL.md` with host-specific copies under `codex/.codex/skills/`, `opencode/skills/` and `skills-codex/` (1,793 files).
**Category:** Agent workflow orchestration
**Quality Tier:** 🟠 Orange. 20 of 56 sampled skills, 3 scanners each: 52 Pass, 4 Warn, 4 Fail.

Claude Code Harness, by Chachamaru127, is a plan-work-review-release workflow that keeps the AI writing the code while you manage the work. It writes a specification into `spec.md` and tasks into `Plans.md`, then runs `/harness-plan`, `/harness-work`, `/harness-review` and `/harness-release` so planning, implementation and review stay separate. The 56 indexed listings span the verb skills, per-host setup and review helpers, plus utility skills for auth, CRUD, UI, deploy, media and Google Workspace.

The repo ships a Go-native guardrail engine that applies runtime floors and guardrails before or after agent actions, and it is explicit about limits: Cursor has no traditional filesystem isolation, and a reviewer role alone is not read-only isolation. The install index outruns the current tree: several high-install listings such as generate-video, session-memory and auth resolve at earlier commits rather than the current `skills/` directory.

## Installation

For Claude Code, run these commands inside the assistant:

```text
/plugin marketplace add Chachamaru127/claude-code-harness
/plugin install harness@claude-code-harness-marketplace
/harness-setup
```

For Codex, Cursor and Grok, clone the repo and run the per-tool setup script:

```bash
git clone https://github.com/Chachamaru127/claude-code-harness.git
cd claude-code-harness
scripts/setup-codex.sh --user
```

The skills.sh listing command is `npx skills add chachamaru127/claude-code-harness`. On Codex, use `$harness-plan`, `$harness-work all` and `$harness-review` instead of the slash form.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-browser | 59 | Browser automation through the repo agent-browser CLI: navigation, forms, screenshots and scraping. |
| generate-video | 51 | Auto-generate product demo videos via an explicit /generate-video command or a parent media workflow. |
| session-memory | 49 | Internal sub-skill for cross-session handoff, durable learning and memory persistence. |
| auth | 49 | Authentication and payment implementation with Clerk, Supabase Auth or Stripe. |
| memory | 47 | Manage SSOT, memory and cross-tool memory search; guardian of decisions.md and patterns.md. |
| crud | 47 | CRUD scaffolding and API endpoint generation. |
| ci | 44 | CI fire brigade: pipeline and deploy triage for CI failures, build errors and test failures. |
| vibecoder-guide | 43 | Coaching for non-technical VibeCoder users on what to ask next and how to stay safe. |
| harness-review | 42 | Multi-angle code, plan and scope review with security and quality checks. |
| breezing | 42 | Team execution mode; backward-compatible alias for harness-work with worker delegation. |
| notebookLM | 41 | Generate NotebookLM YAML and slides for presentations. |
| workflow-guide | 40 | Guidance for a Cursor PM to Claude Code two-agent workflow. |
| generate-slide | 40 | Generate project intro slides with Nano Banana Pro. |
| session-state | 39 | Manage session state transitions per SESSION_ORCHESTRATION.md. |
| session-init | 39 | Session startup checks: Plans.md status, git state and harness-mem resume pack. |
| session-control | 39 | Control session resume/fork for /work based on --resume/--fork flags. |
| gogcli-ops | 39 | Google Workspace CLI operations for Drive, Sheets, Docs and Slides. |
| deploy | 39 | Deploy to Vercel or Netlify with analytics and health checks. |
| cc-cursor-cc | 39 | Validate brainstormed ideas with Cursor PM and hand back; two-agent round trip. |

The remaining 37 indexed listings range from 3 to 38 installs.

## Why This Matters for Hermes Agents

Harness solves the core trust problem of autonomous coding: the model that writes the change should not be the one that signs it off. It separates the spec, the plan, the work, the review and the release into distinct steps, keeps the record in files, and reports failed checks as unfinished work with evidence. The guardrail engine is the standout: a Go binary that applies runtime floors (billing, external sends, secret reads, production deploy) and file-level guardrails without Node, and it is honest that coverage depends on the host. For Hermes builders, the verb-skill split and the explicit completion criteria are a template for turning a single agent into a reviewable process.

## Usage

| You say | What happens |
|---|---|
| "/harness-plan stop the form sending twice" | Drafts spec.md and Plans.md and asks you to approve before work. |
| "/harness-work all" | Works through approved tasks with checks and corrections. |
| "/harness-review" | Requests a review separate from the implementation. |
| "/harness-progress" | Shows task status and pending decisions recorded in Plans.md. |
| "/harness-work --resume latest" | Recovers the recorded plan, changes and remaining work after an interruption. |
| "review my PR" | Loads harness-review for a multi-angle code, plan and scope review. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chachamaru127/claude-code-harness/main/skills/harness-review/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/chachamaru127/claude-code-harness/main/skills/agent-browser/SKILL.md | head -12
```

After installing, run `/harness-setup` and confirm `spec.md` and `Plans.md` are created in the project before delegating work.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-browser | Pass | Pass | Fail |
| generate-video | Pass | Pass | Pass |
| session-memory | Pass | Pass | Pass |
| auth | Pass | Pass | Warn |
| memory | Pass | Pass | Warn |
| crud | Pass | Pass | Pass |
| ci | Pass | Pass | Warn |
| vibecoder-guide | Pass | Pass | Pass |
| harness-review | Pass | Pass | Fail |
| breezing | Pass | Pass | Fail |
| notebookLM | Pass | Pass | Pass |
| workflow-guide | Pass | Pass | Pass |
| generate-slide | Pass | Pass | Pass |
| session-state | Pass | Pass | Pass |
| session-init | Pass | Pass | Fail |
| session-control | Pass | Pass | Pass |
| gogcli-ops | Pass | Pass | Warn |
| deploy | Pass | Pass | Pass |
| cc-cursor-cc | Pass | Pass | Pass |
| ui | Pass | Pass | Pass |

The sample covers 20 of 56 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; on Snyk, agent-browser, harness-review, breezing and session-init carry Fail, while auth, memory, ci and gogcli-ops carry Warn. The harness applies its own guardrails on top, but it is explicit that checks do not guarantee containment and that Cursor lacks traditional filesystem isolation, so review the guardrail configuration and the companion review route before delegating sensitive work.

## Limitations

- Snapshot data, verified 2026-12-19: 1,381 combined installs across 56 indexed listings; 3,248 GitHub stars; MIT license; last pushed 2026-12-14. Counts drift over time.
- The install index outruns the tree: generate-video, session-memory, auth, crud, vibecoder-guide, notebookLM, workflow-guide, generate-slide, session-state, session-init, session-control, gogcli-ops, deploy, cc-cursor-cc, ui, session and principles resolve only at earlier commits, not in the current skills directory.
- Hermes Agent is listed as a candidate tier: experimental manual skill loading, with automatic guardrail enforcement not connected.
- The guardrail checks do not guarantee containment; coverage depends on the tool and how the operation is launched.
- HARNESS_AUTO_APPROVE=on only records an eligibility check; it does not skip approval prompts.

## Related

- [dancorreia-swe Skills - Autonomous PR Workflow Setup](/hermes/skills/catalog/dancorreia-swe-skills-setup)
- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with one small change whose result you can check, then run /harness-plan, /harness-work all and /harness-review in that order.
- Read the differences-between-tools doc before delegating sensitive work; Cursor and native Codex child agents have specific limits.
- On Codex, use $harness-plan, $harness-work all and $harness-review instead of the slash form.
- Do not treat a failed check as a completed task; keep the exact error and ask the assistant to explain the rule and required permission.
- The optional harness-mem repo adds cross-session memory and search; the basic workflow does not require it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
