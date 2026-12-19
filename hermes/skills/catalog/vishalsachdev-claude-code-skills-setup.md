---
title: "Vishal Sachdev Claude Code Skills - Agent Skills Setup"
description: "vishalsachdev/claude-code-skills: 1.4K combined installs across 10 listings; professional Claude Code skills following the Agent Skills spec."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vishalsachdev-claude-code-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "eval", "premortem"]
---

# Vishal Sachdev Claude Code Skills - Setup Guide

**Source:** [vishalsachdev/claude-code-skills](https://www.skills.sh/vishalsachdev/claude-code-skills) via skills.sh - 1.4K combined installs across 10 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 3 stars, NOASSERTION license, `main` branch, last pushed 2026-08-01, archived; ten skills at `skills/<name>/SKILL.md` (46 files).
**Category:** Claude Code skills collection (archived)
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 28 Pass, 1 Warn, 1 Fail.

This is a collection of ten Claude Code skills by Vishal Sachdev, following the Agent Skills open specification. The spread is broad: academic paper writing, a premortem for high-stakes plans, an LLM council, validation hooks, eval-first development, codebase discipline, session bookends and a tweet extractor. The paper-writing skill is the heavyweight, at 1,274 installs.

The repository is archived and read-only. The author moved all ten skills to vishalsachdev/claude-skills and notes that several copies here fell behind their maintained versions, so treat this listing as a snapshot rather than the current source. The README claims an MIT license, while GitHub reports NOASSERTION.

## Installation

The repo README carries no `npx skills add` line; it documents a download-and-extract path and a clone-and-copy path for the paper-writing skill. The skills.sh listing command is:

```bash
npx skills add vishalsachdev/claude-code-skills
```

The README's own install steps target `~/.claude/skills/` and cover only paper-writing; for the rest, clone and copy each `skills/<name>` folder. Because the repo is archived, prefer the maintained vishalsachdev/claude-skills repository for anything you intend to rely on.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| paper-writing | 1,274 | Academic and research paper writing with templates, references and a quality checker script. |
| llm-council | 12 | Convening a three-model council (Claude, GPT via codex, Gemini) on high-stakes decisions. |
| formbuilder-admin | 11 | Creating and managing forms in the University of Illinois ATLAS FormBuilder admin. |
| wrap-up-session | 8 | Ending a session with git operations, documentation and roadmap updates. |
| premortem | 8 | Running a premortem on a plan or decision, working backward from a failed outcome. |
| agentic-validators | 8 | Designing and installing validation hooks that make agent changes safer and deterministic. |
| agentic-eval-first-development | 8 | Architecting and iterating on AI evaluations with the Data-Task-Score framework. |
| codebase-singularity | 7 | Reliable codebase understanding and change with guardrails and verification gates. |
| tweet-series-extractor | 7 | Extracting tweet series from X profiles with content, links and engagement metrics. |
| start-session | 7 | Reading project context, git status and recent commits to orient a new session. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

The value here is breadth: paper writing, premortems, an LLM council, validation hooks, eval-first development, codebase discipline and session bookends in one collection. Because the repository is archived, treat it as a snapshot; the author moved all ten skills to vishalsachdev/claude-skills and says the copies here have fallen behind their maintained versions. The portable pieces (premortem, llm-council, agentic-validators, eval-first development) encode repeatable decision and quality loops that transfer to any harness that reads SKILL.md. The archived status is the main caveat: prefer the maintained repo for anything you plan to depend on.

## Usage

| You say | What happens |
|---|---|
| "Help me write a research paper" | paper-writing loads templates, reference guides and a style checker for the draft. |
| "Premortem this launch before we commit" | premortem assumes failure and works backward to surface every reason why. |
| "Convene a council on this architecture decision" | llm-council runs Claude, GPT and Gemini in cross-critique rounds. |
| "Harden Claude Code with validation hooks" | agentic-validators designs post-tool-use and stop hooks with audit logs. |
| "Build an eval for this workflow" | agentic-eval-first-development sets up a Data-Task-Score evaluation. |
| "Let's get started" | start-session reads CLAUDE.md, git status and recent commits to orient the session. |
| "Let's wrap up for today" | wrap-up-session handles git, documentation and roadmap updates. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vishalsachdev/claude-code-skills/main/skills/paper-writing/SKILL.md | head -20
```

After install, list the extracted folder to confirm the templates and checker script arrived:

```bash
ls -la ~/.claude/skills/paper-writing/
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| paper-writing | Pass | Pass | Pass |
| llm-council | Fail | Pass | Pass |
| formbuilder-admin | Pass | Pass | Pass |
| wrap-up-session | Pass | Pass | Pass |
| premortem | Pass | Pass | Pass |
| agentic-validators | Pass | Pass | Pass |
| agentic-eval-first-development | Pass | Pass | Pass |
| codebase-singularity | Pass | Pass | Pass |
| tweet-series-extractor | Pass | Pass | Warn |
| start-session | Pass | Pass | Pass |

The sample covers 10 of 10 indexed listings with 28 Pass, 1 Warn and 1 Fail. The single Fail is llm-council on the Gen Agent Trust Hub, and the single Warn is tweet-series-extractor on Snyk. llm-council also drives external CLIs (codex and gemini), so review its dispatch before use.

## Limitations

- Snapshot data, verified 2026-12-18: 1,350 combined installs across 10 indexed listings; 3 GitHub stars; NOASSERTION license; last pushed 2026-08-01. Counts drift over time.
- The repository is archived and read-only; the author moved all ten skills to vishalsachdev/claude-skills, and several copies here have fallen behind their maintained versions.
- The README claims an MIT license while GitHub reports NOASSERTION; individual skills may carry their own LICENSE.txt files.
- The README's install steps cover only paper-writing; the other nine skills install by copying their folders by hand.
- tweet-series-extractor depends on Chrome browser automation tools, and llm-council needs both the codex and gemini CLIs installed.

## Related

- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)
- [Claude Code Thinking Skills - Mental Models Setup](/hermes/skills/catalog/cc-thinking-skills-setup)
- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer vishalsachdev/claude-skills for new installs; this snapshot is archived and read-only.
- paper-writing is the only skill with a packaged `.skill` release; the rest install from source folders.
- llm-council needs both the codex and gemini CLIs installed before it can convene the council.
- tweet-series-extractor depends on Chrome browser automation tools; check the harness before using it.
- Review the archived skill files before install; several have fallen behind their maintained copies.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
