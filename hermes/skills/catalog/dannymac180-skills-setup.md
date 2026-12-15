---
title: "DannyMac180 Skills - Agent Audit and Prompt Craft Setup"
description: "dannymac180/skills: 1.5K combined installs across 21 listings; skills for prompt and harness audits, workflow planning, writing and eval."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dannymac180-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "prompt audit", "harness audit", "writing"]
---

# DannyMac180 Skills - Setup Guide

**Source:** [dannymac180/skills](https://www.skills.sh/dannymac180/skills) via skills.sh - 1.5K combined installs across 21 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 1,137 stars, MIT license, `main` branch, last pushed 2026-12-09, skill dirs at the repo root (`<name>/SKILL.md`) with a Claude Code plugin marketplace
**Category:** Agent auditing, prompt craft and workflow skills
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 50 Pass, 9 Warn, 1 Fail.

`dannymac180/skills` is a public suite of AI agent skills by Dan McAteer (DannyMac180), part of the Attention Heads Agent Skills project. The 21 indexed listings span prompt and harness auditing, workflow planning and orchestration, writing and editing, and model evaluation, with companion dispatches at attentionheads.ai.

The top indexed skill, be-ambitious, carries 419 installs and deepens a prompt without expanding its scope. codex-dynamic-workflows follows at 359 installs for multi-agent orchestration, then be-delusional at 289. The slop-editor family bundles eight writing and editing skills behind a router, and the audit pair (prompt-audit and harness-audit) reviews agent instruction files and harness code for dated patterns.

## Installation

The README offers a Claude Code plugin marketplace install, a GitHub URL flow, and a clone-and-copy fallback into an agent skills directory:

```text
/plugin marketplace add DannyMac180/skills
/plugin install modsmith-all@modsmith
```

```bash
git clone https://github.com/DannyMac180/skills.git
cd skills
mkdir -p "$HOME/.agents/skills"
cp -R codex-dynamic-workflows "$HOME/.agents/skills/"
```

Point any agent at a skill's GitHub URL and ask it to install, or copy the skill folder into your agent's skills directory. modsmith is the plugin-packaged skill, with `/plugin install modsmith@modsmith` for the skill alone and `/plugin install quiz-after@modsmith` for individual mods.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| be-ambitious | 419 | Turn a task or prompt into a deeper version of itself, naming what a top professional would add before rewriting. |
| codex-dynamic-workflows | 359 | Design and run a supervised multi-agent workflow with goal mode, approval gates and verification. |
| be-delusional | 289 | Push a task or improvement by an order of magnitude with a hard invariant and proof bar, then rewrite the prompt. |
| move-37 | 101 | Step back to the real problem, ban obvious answers, and search five structural axes for a grounded "Move 37". |
| be-superintelligent | 50 | Break dual conservatism with a 4-layer anti-slop harness, a 10x-100x play and an IMPOSSIBLE.md log. |
| explain-this | 37 | Explain any digital artifact (paper, PDF, article, diff, codebase) with a learner profile, quizzes and spaced repetition. |
| harness-audit | 24 | Audit any agent harness (loop mechanics, tools, orchestration, context) for anti-patterns and stale workarounds. |
| prompt-audit | 23 | Audit prompts and agent instruction files for dated patterns, stale facts and contradictions, reporting file:line findings. |
| modsmith | 20 | Build, vet and compose Claude Mods (function-hook plugins) with templates, cost review and composition rules. |
| codex-relay | 20 | Open one new native Codex task with a compact handoff and receive a single completion or blocker message back. |
| fable-5-2-prompt-audit | 19 | Audit prompts and CLAUDE.md for lines written for earlier Claude models that Fable 5.2 reconsiders. |
| earn-your-tokens | 17 | Audit agent-facing prose, replace enforceable rules with code and lints, and run a blinded ablation eval. |
| worldview-eval | 11 | Run a reproducible Attention Heads Observatory evaluation against a frontier model with immutable JSONL logs. |
| slop-variations | 11 | Generate five distinct variations of one clunky sentence or paragraph. |
| slop-think | 11 | Clarify what you are trying to say, to whom, and why before writing prose. |
| slop-short | 11 | Edit a tweet, Substack Note, or short post for clarity, scroll-stop pull, compression and voice. |
| slop-play | 11 | Run playful literary lenses on a passage to break elevator-music sameness. |
| slop-outline | 11 | Explore 3-4 distinct structural outlines before writing a throwaway draft. |
| slop-editor | 11 | Route a writing piece to the right slop-editor stage. |
| slop-cut | 11 | Audit a draft against Stephen King's -10% rule, flagging hedges, filler and dead weight. |
| slop-cold-read | 11 | Critique a draft as a cold first reader in a fresh context without rewriting it. |

No indexed listings fall below the threshold; all 21 appear above.

## Why This Matters for Hermes Agents

This suite is aimed squarely at the harness and prompt quality problem: agents shipped instructions and loops for older models keep working but stop being optimal after a model upgrade. harness-audit and prompt-audit turn that drift into a file:line report with a proposed diff, which is a cheap way to keep an agent's instruction stack honest.

The be-ambitious, be-delusional, move-37 and be-superintelligent family is prompt craft for raising the bar: each takes a task and either deepens, escalates, or reframes it with a verifiable proof bar before any work starts. For builders, the slop-editor router plus its sub-skills is a self-contained writing and editing pipeline an agent can invoke without a separate editing tool.

modsmith is the standout pattern for Claude Code users: it packages ready-made function-hook plugins (quiz-after, assumption ledger, supervisor) with the cost and composition review that plugin authoring usually leaves out.

## Usage

| You say | What happens |
|---|---|
| "Audit my agent harness" | harness-audit reviews loop mechanics, tools and context management, reporting anti-patterns with file:line. |
| "Review my prompts for dated patterns" | prompt-audit scans AGENTS.md, CLAUDE.md and other instruction files and proposes diffs. |
| "Make this prompt deeper" | be-ambitious names what a top professional would add and rewrites the prompt. |
| "Run a multi-agent workflow" | codex-dynamic-workflows plans and supervises the orchestration with approval gates. |
| "Edit this post for clarity" | slop-editor routes the piece to the right stage (think, outline, cut, variations, short). |
| "Explain this paper so I understand it" | explain-this shapes the explanation with a learner profile, quizzes and spaced review. |

## Verification

Probe the skills before installing. The harness-audit and be-ambitious skills and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/DannyMac180/skills/main/harness-audit/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/DannyMac180/skills/main/be-ambitious/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/DannyMac180/skills/main/README.md | head -20
```

Skills live at the repo root as `<name>/SKILL.md`, with the slop-editor family nested under `slop-editor/skills/<name>/SKILL.md`. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| be-ambitious | Pass | Pass | Warn |
| codex-dynamic-workflows | Pass | Pass | Pass |
| be-delusional | Pass | Pass | Warn |
| move-37 | Pass | Pass | Warn |
| be-superintelligent | Pass | Pass | Warn |
| explain-this | Pass | Pass | Warn |
| harness-audit | Pass | Pass | Warn |
| prompt-audit | Pass | Pass | Fail |
| modsmith | Pass | Pass | Warn |
| codex-relay | Pass | Pass | Warn |
| fable-5-2-prompt-audit | Pass | Pass | Pass |
| earn-your-tokens | Pass | Pass | Warn |
| worldview-eval | Pass | Pass | Pass |
| slop-variations | Pass | Pass | Pass |
| slop-think | Pass | Pass | Pass |
| slop-short | Pass | Pass | Pass |
| slop-play | Pass | Pass | Pass |
| slop-outline | Pass | Pass | Pass |
| slop-editor | Pass | Pass | Pass |
| slop-cut | Pass | Pass | Pass |

The sample covers 20 of 21 indexed listings. prompt-audit is the notable flag with a Snyk Fail, and nine of the audit-family skills carry Snyk Warn verdicts, so review those before production use.

## Limitations

- Snapshot data, verified 2026-12-15: 1,477 combined installs across 21 indexed listings; 1,137 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- The security sample covers 20 of 21 listings; slop-cold-read is not sampled, so its scanners are unknown.
- Some skills carry opinions tuned for Claude Code (Fable 5.2, Claude Mods), so their guidance may not transfer to every agent.
- The slop-editor family is nested under one directory, so its eight sub-skills install together rather than independently.
- worldview-eval writes immutable JSONL logs, so it needs a directory you do not mind filling.

## Related

- [ECC - Agent Harness Performance Optimization](/hermes/skills/catalog/ecc-agent-harness-setup)
- [Prompt Master - AI Prompt Engineering Skill Setup](/hermes/skills/catalog/nidhinjs-prompt-master-setup)
- [Stop Slop - AI-Prose Pattern Cleaner Setup](/hermes/skills/catalog/stop-slop-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install via the plugin marketplace for modsmith plus its mods, or copy individual skill folders for the standalone skills.
- Run harness-audit and prompt-audit after any model upgrade; they exist to catch instructions written for older models.
- The slop-editor router is the entry point for writing work; do not invoke the sub-skills out of order.
- Treat be-ambitious, be-delusional, move-37 and be-superintelligent as escalation levels, not interchangeable.
- Point worldview-eval at a scratch directory, since it logs immutable JSONL files on every run.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
