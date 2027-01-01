---
title: "Claude Context Optimizer - Setup Guide"
description: "egorfedorov/claude-context-optimizer: 3.6K combined installs across 27 listings; a Claude Code plugin for tracking token usage and wasted context."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/egorfedorov-claude-context-optimizer-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "token optimization", "claude code", "cost tracking", "context management"]
---

# Claude Context Optimizer - Setup Guide

**Source:** [egorfedorov/claude-context-optimizer](https://www.skills.sh/egorfedorov/claude-context-optimizer) via skills.sh - 3.6K combined installs across 27 indexed listings; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 164 stars, MIT license, `main` branch, last pushed 2026-12-22, six skills in `skills/<name>/SKILL.md` (the `cco` skill plus five standalone skills) and 24 `/cco` subcommand files under `skills/cco/commands/`, 92 files.
**Category:** Claude Code token and cost optimization (context tracking, budget alerts, session auditing, prompt coaching)
**Quality Tier:** 🟡 Yellow. 20 of 27 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

Context Optimizer (CCO) is a Claude Code plugin from egorfedorov that shows what a session costs and then trims the wasted context behind it. Every message re-sends the whole conversation, so long chats and coding sessions burn through limits fast; the plugin keeps the context small by moving cheap reading and test work to two Haiku 5.5 subagents, deduplicating unchanged file reads, and warning on budget and cache levels. It runs locally, is MIT licensed, and sends no telemetry.

The 27 indexed listings split into the main `cco` skill, 20 `cco-*` subcommands that live under `skills/cco/commands/`, and five standalone skills (`token-check`, `fresh-start`, `sharpen-prompt`, `project-context`, `doc-digest`) that also run in claude.ai and Cowork. In long Opus sessions the levers that matter are a smaller context and a cheaper model for the reading; the author reports 30-50 percent savings from compacting at the right time and not letting a big prompt cache go cold.

## Installation

For Claude Code, install from the plugin marketplace:

```bash
claude plugin marketplace add egorfedorov/claude-context-optimizer
claude plugin install context-optimizer@cco
```

Then restart Claude Code. On claude.ai, the desktop app and Cowork, open the Directory, search for Context Optimizer, and add it. To run from a clone instead:

```bash
git clone https://github.com/egorfedorov/claude-context-optimizer.git ~/claude-context-optimizer
claude --plugin-dir ~/claude-context-optimizer
```

Update later with `claude plugin marketplace update cco` then `claude plugin update context-optimizer@cco`. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add egorfedorov/claude-context-optimizer`. The plugin was renamed in 4.21 from claude-context-optimizer to context-optimizer, so a stale install may need one reinstall:

```bash
claude plugin uninstall claude-context-optimizer@cco
claude plugin marketplace update cco
claude plugin install context-optimizer@cco
```

Your history stays in `~/.claude-context-optimizer/`. Requirements: Claude Code with plugin support, Node.js 18 or later, and a POSIX shell (macOS and Linux as-is, Git Bash or WSL on Windows).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cco | 266 | Session board and cost dashboard: what this session costs and where the tokens go, plus the entry point for every /cco subcommand. |
| cco-claudemd | 256 | Analyzes CLAUDE.md files for token bloat: oversized sections, duplicate lines, verbose phrasing and long code blocks, with suggested fixes. |
| smart-loader | 208 | Indexed on skills.sh with installs only; no counterpart in the current repository tree. |
| cco-budget | 208 | Budget and auto-compact: warns at 50/70/85/95 percent of budget and sets the budget and auto-compaction levels. |
| cco-report | 204 | Trends across sessions: where the money went and what the plugin saved. |
| cco-anatomy | 200 | A project map of the current repository structure and key files. |
| cco-clean | 198 | Wipes stored data; /cco clean --reset-all removes everything the plugin keeps. |
| cco-digest | 196 | Digests session trends into a compact cross-session summary. |
| cco-git | 195 | Git-aware context: what changed and how the repository state shapes the session. |
| cco-shield | 191 | ContextShield status and .contextignore suggestions, plus apply, to block files that waste context across sessions. |
| cco-export | 191 | Exports session data as Markdown or one offline HTML page with inline SVG charts. |
| cco-templates | 190 | Named sets of files to pre-load for common task types like bug-fix or review. |
| cco-replay | 179 | Replays recent sessions so work can resume where it left off. |
| cco-roi | 177 | Return on investment across sessions: cost trends and the savings the plugin produced. |
| cco-pack | 131 | Packs the files a task needs with line ranges so only the relevant context loads. |
| cco-doctor | 130 | Diagnoses the plugin: per-hook timing and install health on this machine. |

The remaining 11 indexed listings range from 8 to 126 installs.

## Why This Matters for Hermes Agents

Context cost, not compute, is the variable most agent builders underprice. Every turn re-sends the whole conversation, so a long session compounds its own weight: the same files get re-read, and a cold prompt cache on a big context re-bills the full window. This plugin makes that cost visible and then attacks it with the two levers that actually move it: a smaller context and a cheaper model for the reading.

Delegating reads and test runs to the Haiku subagents means only short answers enter the expensive model's context, while read dedup and `.contextignore` stop unchanged files from being re-billed at all. The budget and cache warnings turn a silent leak into a signal an agent can act on mid-session.

For Hermes agents the same economics apply: routing cheap work to a cheap model and compacting at the right moment is the difference between a session that stays under budget and one that burns through it. The `/cco audit` and `/cco roi` views close the loop by showing, from the agent's own transcripts, what the session cost and what the tooling saved.

## Usage

| You say | What happens |
|---|---|
| "What does this session cost?" | Opens the /cco board with budget, spend, savings, waste and the active task. |
| "Where did last week's tokens go?" | /cco audit reads your transcripts and prints per-session totals and what the plugin saved. |
| "Pack the files for this bug fix" | /cco pack lists the files the task needs with line ranges, so only relevant context loads. |
| "Summarize this long document" | doc-digest produces a working digest with a section map at about a tenth of the size. |
| "Let's continue in a new chat" | fresh-start writes a handoff under 300 words to paste into the new conversation, with the savings. |
| "How many tokens is this?" | token-check sizes the text or files and estimates cost over a conversation. |
| "Use the cheap model for the reading" | /cco orchestrate <task> runs a task through the Haiku scout and runner subagents. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/egorfedorov/claude-context-optimizer/main/skills/cco/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/egorfedorov/claude-context-optimizer/main/skills/token-check/SKILL.md | head -8
```

After installing, run `/cco` to open the session board and confirm the plugin loaded, then `/cco doctor` to check per-hook timing on this machine.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cco | Warn | Pass | Pass |
| cco-claudemd | Pass | Pass | Pass |
| smart-loader | Pass | Pass | Pass |
| cco-budget | Warn | Pass | Pass |
| cco-report | Pass | Pass | Pass |
| cco-anatomy | Pass | Pass | Pass |
| cco-clean | Pass | Pass | Pass |
| cco-digest | Warn | Pass | Pass |
| cco-git | Pass | Pass | Pass |
| cco-shield | Pass | Pass | Pass |
| cco-export | Pass | Pass | Pass |
| cco-templates | Warn | Pass | Pass |
| cco-replay | Pass | Pass | Pass |
| cco-roi | Warn | Pass | Pass |
| cco-pack | Pass | Pass | Pass |
| cco-doctor | Pass | Pass | Pass |
| cco-coach | Pass | Pass | Pass |
| cco-task | Pass | Pass | Pass |
| cco-overhead | Pass | Pass | Pass |
| cco-tools | Pass | Pass | Pass |

The sample covers 20 of the 27 indexed listings, with 55 Pass, 5 Warn and 0 Fail across the three scanners. The five Warn cells all come from the Gen Agent Trust Hub (cco, cco-budget, cco-digest, cco-templates, cco-roi); Socket and Snyk pass on every sampled skill. The other seven listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-31: 3,598 combined installs across 27 indexed listings; 164 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- Only 20 of the 27 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The install index outruns the tree: smart-loader carries 208 installs but has no counterpart in the current repository, and 20 of the 27 listings are /cco subcommands under skills/cco/commands/ rather than separate skill directories.
- Needs Node.js 18 or later and a POSIX shell; Windows needs Git Bash or WSL for the hooks.
- The plugin was renamed in 4.21 from claude-context-optimizer to context-optimizer; both marketplace names map, but a stale install may need a one-time reinstall.
- /cco audit reads your own transcripts under ~/.claude/projects/ and prints only totals; all data stays in ~/.claude-context-optimizer/.

## Related

- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [Token Efficiency - Token Waste Reduction Skill Setup](/hermes/skills/catalog/undefdev-token-efficiency-setup)
- [tare - Claude Code Usage Forensics Setup](/hermes/skills/catalog/kelviq-tare-setup)
- [read-pdfs - Token-Efficient PDF Reading Setup](/hermes/skills/catalog/brainqub3-read-pdfs-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Open /cco once at the start of a session so the budget and cache warnings are visible while you work.
- Review /cco shield suggest before applying, so .contextignore keeps the files you really need.
- Use /cco task to track a task's cost across /compact; the state survives compaction.
- Read /cco audit after a long session to see what actually cost money, not just what you guessed.
- Save a template for repeat task types (bug-fix, review) so the agent pre-loads the right files instead of re-reading everything.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
