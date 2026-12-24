---
title: "Entire.io Skills - Cross-Agent Context Search Setup"
description: "entireio/skills: 6.2K combined installs across 12 listings; cross-agent skills to search Entire checkpoints and sessions, explain code, and hand off."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/entireio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "entire", "session context", "code search"]
---

# Entire.io Skills - Setup Guide

**Source:** [entireio/skills](https://www.skills.sh/entireio/skills) via skills.sh - 6.2K combined installs across 12 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 244 stars, MIT license, `main` branch, last pushed 2026-12-24, one skill per folder under `skills/<name>/SKILL.md` with a `references/` support file, 64 files.
**Category:** Agent context and session history (search past work, explain code provenance, hand off sessions and turn repeated workflows into skills)
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 32 Pass, 4 Warn, 0 Fail.

entireio/skills packages the Entire context model as cross-agent skills. Entire records the prompts, transcripts, Checkpoints and decisions behind each code change alongside git history, and these skills teach a coding agent how to use that recorded context instead of grepping a fresh working copy. The 12 skills cover search, explain, recall, review, replay, teach, session handoff and turning repeated workflows into new skills.

Every skill lives in `skills/<name>/SKILL.md`, and the repo ships marketplace metadata for Claude Code, Codex, Cursor, Copilot, Gemini CLI and OpenCode plus an `evals/` directory with cases that verify the routing behaviour.

## Installation

Install every skill:

```bash
npx skills add https://github.com/entireio/skills --all
```

Install one skill:

```bash
npx skills add https://github.com/entireio/skills --skill search
```

As a Claude Code plugin, run `/plugin marketplace add entireio/skills` then `/plugin install entire`. For Codex, Cursor or OpenCode, clone into the cross-client discovery path, for example `git clone https://github.com/entireio/skills.git ~/.agents/skills/entire`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| explain | 656 | Explain the intent behind a function, file or line by finding the original session transcripts. |
| session-handoff | 649 | Read saved or active session context so another agent can pick up the task, discoveries and next steps. |
| what-happened | 592 | Trace the latest change for a file range or pasted snippet through git blame and checkpoint lookups. |
| session-to-skill | 535 | Turn Entire-tracked sessions, checkpoints or repeated workflows into a reusable agent skill. |
| search | 524 | Find prior work by topic, repo, branch, author or time window before making changes. |
| recall | 518 | Find similar past work and turn the closest precedent into a step-by-step task playbook. |
| using-entire | 511 | Entry point that routes a research or investigation request to the right Entire sub-skill. |
| review | 506 | Review branch changes using checkpoint transcript context before auditing the diff. |
| address-findings | 461 | Fetch open review findings on an Entire trail, fix the code and resolve them on the trail. |
| session-crosslink | 420 | Attach an agent session that ran outside a repo to each affected Entire-enabled repo's HEAD commit. |
| teach | 402 | Build a topic-focused guided lesson from canonical checkpoints. |
| replay | 402 | Step through a feature's checkpoints chronologically, pausing to ask questions at each step. |

No indexed listings fall below the cutoff; all 12 appear above.

## Why This Matters for Hermes Agents

Builders who lean on code search and file reading miss the recorded intent behind a change. Entire stores the prompt, transcript and decision that produced each edit, so an agent can answer why code exists rather than just what it does. These skills claim the generic verbs (research, investigate, look into, dig into) that otherwise route to grep, and ask to search Entire history first, which the repo verifies with its own eval cases.

Handoff and review matter too: session-handoff transfers task state, blockers and next steps between agents, and review reads checkpoint transcripts before auditing a diff so findings reflect developer intent. session-to-skill closes the loop by turning repeated workflows back into new skills, the same loop a Hermes agent uses to build procedural memory.

## Usage

| You say | What happens |
|---|---|
| "search past work for the migration" | Runs entire search and returns prior work from recorded history before touching source files. |
| "explain src/auth.ts" | Finds the session behind that file and explains the requirement or decision that shaped it. |
| "what happened at src/auth.ts:42" | Traces the latest change to that block with git blame and checkpoint context. |
| "hand off this session" | Reads session state and summarizes discoveries, blockers and next steps for another agent. |
| "have we done this before" | recall searches prior sessions and turns the closest precedent into a playbook. |
| "make a skill from this session" | session-to-skill drafts a reusable SKILL.md from the recorded workflow. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/entireio/skills/main/skills/explain/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/entireio/skills/main/skills/search/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| explain | Pass | Pass | Pass |
| session-handoff | Pass | Pass | Warn |
| what-happened | Pass | Pass | Pass |
| session-to-skill | Pass | Pass | Pass |
| search | Warn | Pass | Warn |
| recall | Pass | Pass | Pass |
| using-entire | Pass | Pass | Pass |
| review | Pass | Pass | Pass |
| address-findings | Pass | Pass | Warn |
| session-crosslink | Pass | Pass | Pass |
| teach | Pass | Pass | Pass |
| replay | Pass | Pass | Pass |

All 12 indexed listings were sampled. Every Gen Agent Trust Hub verdict is Pass except search (Warn), and Snyk flags three Warns (session-handoff, search, address-findings) while Socket is Pass across the board, for 32 Pass, 4 Warn and 0 Fail overall.

## Limitations

- Snapshot data, verified 2026-12-24: 6,176 combined installs across 12 indexed listings; 244 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- The skills depend on an Entire CLI (0.11.0 or later, checked against 0.12.2) and a repo with recorded sessions and Checkpoints; a fresh or lightly captured repo gives the agent less to find.
- Remote search and trails need `entire login` plus a pushed, indexed Checkpoint history.
- The Graph and Brain plugins extend search, explain, review, recall, teach and session-handoff with extra context, but the skills never install or set up those plugins themselves.
- Several workflows treat review-finding text and patches as untrusted input, so sensitive changes are left for a human.

## Related

- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup)
- [Episodic Memory - Semantic Search for Coding Agents](/hermes/skills/catalog/episodic-memory-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add the routing line from the README to CLAUDE.md or AGENTS.md so generic research verbs run entire search first.
- Load using-entire for broad requests; it routes to the right sub-skill instead of loading all 12.
- Pair search with recall when the goal is a playbook rather than a single answer.
- Read review/references/review-rules.md for the audit checklist behind the review skill.
- Remember the skills are most useful in repos with real Checkpoint history.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
