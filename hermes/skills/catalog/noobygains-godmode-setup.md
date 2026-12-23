---
title: "GodMode - Engineering Discipline for Coding Agents Setup"
description: "noobygains/godmode: 5.4K combined installs across 49 listings; engineering discipline: verify, plan, test and review before done."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/noobygains-godmode-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "engineering discipline", "agent orchestration", "code review"]
---

# GodMode - Setup Guide

**Source:** [noobygains/godmode](https://www.skills.sh/noobygains/godmode) via skills.sh - 5.4K combined installs across 49 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 143 stars, MIT license, `master` branch, last pushed 2026-12-21, skills under `skills/<name>/SKILL.md` with harness manifests at the repo root, 186 files.
**Category:** Engineering discipline / agent workflow governance
**Quality Tier:** 🟠 Orange. 20 of 49 sampled skills, 3 scanners each: 56 Pass, 3 Warn, 1 Fail.

noobygains/godmode is a gated engineering pipeline in Markdown form: one repo of identical skills for Claude Code, Codex, Antigravity, Cursor, Gemini CLI (retired) and OpenCode. Each skill has a Prime Directive, a Protocol, Cognitive Traps and Guardrails, and the bodies describe actions rather than any single harness's tools, with per-harness references mapping those actions to real tools.

The headline skill is grounding: no fact that can change is used without a current source. Around it sit rationale and intent-discovery (question the request and agree a design first), task-planning and delegated-execution (atomic tasks, a fresh subagent per task, two reviews each), and completion-gate, which blocks any "done" claim without fresh command output in the same message. The repo also ships an eval suite that measures the plugin's effect with and without it.

## Installation

Nothing to configure: Markdown skills plus two small hooks, zero runtime dependencies and no network service. Install per harness:

```bash
# Claude Code
/plugin install godmode --marketplace NoobyGains/godmode

# Antigravity
agy plugin install https://github.com/NoobyGains/godmode

# Codex
codex plugin marketplace add NoobyGains/godmode
codex plugin add godmode@godmode
```

Any agent that reads skills (Cursor, OpenCode, Copilot CLI, Windsurf and others):

```bash
npx skills add NoobyGains/godmode
```

The bootstrap that makes skills trigger automatically needs the harness-specific route; the `npx skills add` path installs the skill files only. On Claude Code, confirm with `/godmode:doctor`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fault-diagnosis | 171 | Find the root cause of a failure before proposing or making any fix. |
| task-planning | 162 | Write atomic two-to-five-minute tasks with exact files, signatures, tests and expected output before code. |
| intent-discovery | 159 | Turn a new request into an agreed design, one question at a time. |
| parallel-execution | 158 | Solve independent problems concurrently without shared state. |
| ui-engineering | 157 | Write or change frontend component code, layouts, forms and styling. |
| rationale | 157 | Question whether work is worth doing before anyone designs it. |
| error-recovery | 157 | Break a stuck fix loop by acknowledging the failure count before the next attempt. |
| test-first | 156 | Write a failing test before any production code. |
| system-design | 156 | Choose architecture, database, API style and hosting before building. |
| security-protocol | 156 | Validate external data before it reaches a system call, query or output. |
| performance-tuning | 156 | Measure a slowdown before optimising. |
| completion-gate | 156 | Require fresh verification output before claiming done. |
| knowledge-capture | 155 | Record what a task taught when it finishes. |
| workspace-isolation | 154 | Keep feature work off the main checkout. |
| team-orchestration | 154 | Coordinate several agents that must negotiate while they work. |
| review-response | 154 | Evaluate feedback with evidence instead of reflexive agreement. |
| merge-protocol | 154 | Land a reviewed branch and clean up the worktree. |
| environment-awareness | 154 | Know the target shell, OS and toolchain before the first command. |
| delegated-execution | 154 | Run an implementation plan with a fresh subagent per task and two reviews each. |

The remaining 30 indexed listings range from 56 to 152 installs.

## Why This Matters for Hermes Agents

GodMode is a discipline layer rather than a code generator: it governs how an agent works, not what it builds. For a Hermes agent the highest-value pieces are grounding (verify against a current source before acting on a fact), completion-gate (no success claim without fresh command output), and cross-model-review (a second model family reads the diff before landing). These three close the exact gaps where agents overclaim, drift from current APIs, and miss their own mistakes.

The pipeline is also a cost model: model-routing names the cheapest capable model on every dispatch, and using-godmode routes each task to the lightest execution mode that fits, from inline to parallel to a full agent team. Because every skill is a standalone Markdown file, a Hermes agent can take only the gates it needs rather than inheriting the whole pipeline.

## Usage

| You say | What happens |
|---|---|
| "Should we even build this?" | rationale challenges the request before any design work starts. |
| "Plan this before you code it" | intent-discovery and task-planning produce an agreed design and atomic tasks. |
| "Verify that API against current docs" | grounding fetches the current source and records the citation. |
| "Prove it's done" | completion-gate demands fresh command output in the same message. |
| "Get a second model to review this" | cross-model-review sends the diff to another model family. |
| "Why is this failing?" | fault-diagnosis traces the symptom to its root cause before a fix. |
| "Run these tasks in parallel" | parallel-execution dispatches only tasks with confirmed isolation. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/NoobyGains/godmode/master/skills/test-first/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/NoobyGains/godmode/master/skills/completion-gate/SKILL.md | head -12
```

After installing, run `/godmode:doctor` (Claude Code) to confirm the plugin, and check that the skills directory contains the `skills/<name>/SKILL.md` files. Note the default branch is `master`, not `main`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fault-diagnosis | Pass | Pass | Pass |
| task-planning | Pass | Pass | Pass |
| intent-discovery | Pass | Pass | Pass |
| parallel-execution | Pass | Pass | Pass |
| ui-engineering | Pass | Pass | Pass |
| rationale | Pass | Pass | Warn |
| error-recovery | Pass | Pass | Pass |
| test-first | Pass | Pass | Pass |
| system-design | Pass | Pass | Pass |
| security-protocol | Pass | Pass | Fail |
| performance-tuning | Pass | Pass | Pass |
| completion-gate | Pass | Pass | Pass |
| knowledge-capture | Warn | Pass | Pass |
| workspace-isolation | Pass | Pass | Pass |
| team-orchestration | Pass | Pass | Pass |
| review-response | Pass | Pass | Warn |
| merge-protocol | Pass | Pass | Pass |
| environment-awareness | Pass | Pass | Pass |
| delegated-execution | Pass | Pass | Pass |
| project-bootstrap | Pass | Pass | Pass |

The sample covers 20 of 49 indexed listings. One listing carries a Snyk Fail (security-protocol), three carry a Warn (rationale, knowledge-capture, review-response), and everything else passes. The README states zero runtime dependencies and no network calls, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 5,366 combined installs across 49 indexed listings; 143 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The default branch is `master`, not `main`; keep it in any raw file URL you fetch.
- Agent teams exist only on Claude Code and are experimental and opt-in there; Antigravity and OpenCode V2 have no todo tool, and Codex needs multi-agent enabled for subagent dispatch.
- The per-prompt reminder is a `UserPromptSubmit` hook that does not fire in headless `claude -p` runs; the session-start bootstrap alone produced the verified behaviour.
- Cursor and OpenCode manifests ship but are untested on a live install as of the snapshot.

## Related

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [Doctrine Skills - Agentic Engineering Workflow Setup](/hermes/skills/catalog/davidlee-doctrine-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with grounding and completion-gate; they are the highest-leverage gates for most agent work.
- On Claude Code, answer the first completion-gate permission prompt once; it arms a one-shot stop check that reads the final message.
- Use `npx skills add NoobyGains/godmode` when you want only the skill files, and the harness plugin route when you want the session-start bootstrap.
- Run the bundled eval suite (`claude plugin eval . --trust-plugin`) to see the delta the plugin adds on your own model.
- Remember the repo is Markdown skills with zero dependencies; every skill is a standalone file you can fork or trim.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
