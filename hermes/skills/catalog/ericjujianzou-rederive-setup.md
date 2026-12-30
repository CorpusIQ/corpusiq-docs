---
title: "Rederive Skill - Re-derive Codebase Design Decisions Setup"
description: "ericjujianzou/rederive: 3.0K combined installs; a Claude Code skill that re-derives a repo's design decisions through Socratic questions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ericjujianzou-rederive-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "codebase learning", "code interview", "socratic"]
---

# Rederive - Setup Guide

**Source:** [ericjujianzou/rederive](https://www.skills.sh/ericjujianzou/rederive) via skills.sh - 3.0K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 2,803 stars, MIT license, `master` branch, last pushed 2026-11-19, one skill at `skills/rederive/SKILL.md` with helper scripts, 15 files.
**Category:** Codebase learning and explanation (re-derive design decisions from first principles)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Eric Jujian Zou's rederive is a single Claude Code skill that teaches a codebase by asking questions instead of explaining it. It works on your own repo, a local path, or any open source repo by git URL, so you re-derive each design decision yourself rather than memorizing an agent's explanation. The README frames it as an attempt to restore curiosity through understanding-by-derivation.

It asks how you would build each part of the repo, starting from why the project exists. A background agent maps the code, the import links and the commits where the design changed while you answer, and it distrusts commit messages so repos built in a few large AI commits still work. Everything stays on the machine and sends no telemetry.

## Installation

```bash
npx skills add EricJujianZou/rederive
```

The same command installs it in Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and about 70 other agents, and drops the skill into every agent folder it finds. Add `-g` to install it for every project instead, then type `/rederive`. It needs `git`, `bash` and `python3`. As a Claude Code plugin, run `/plugin marketplace add EricJujianZou/rederive` then `/plugin install rederive@rederive`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rederive | 2,966 | Asks how you would build each part of a repo so you re-derive its design decisions, for interviews, explaining AI-written code, or learning a codebase. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most explainers hand an agent the answer; rederive withholds it and asks Socratic questions until you arrive at the design yourself. For a builder that is the difference between remembering an explanation and understanding the code, which matters when you need to defend a codebase in an interview or change it with confidence.

The skill is cheap to run: `git`, `bash` and `python3`, no API key, no telemetry. The background map holds 5 to 10 problems in the order the system would be built, each with its constraints and the real design, and it keeps a log of where you struggled so you can see what to practice.

## Usage

| You say | What happens |
|---|---|
| `/rederive` | Starts a session on the repo you are in, asking why it exists before walking the design problem by problem. |
| `/rederive ~/code/myapp` | Teaches a local repo by asking how you would build each part. |
| `/rederive https://github.com/expressjs/express` | Clones the repo into the current folder and quizzes you on how you would design it. |
| "I'm stuck" | Narrows the problem to a few approaches to choose from. |
| "skip this one" | Moves to the next problem in the map. |
| "show me where this lives in the code" | Lists the files, functions and commit to read, in order, without showing the code. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ericjujianzou/rederive/master/skills/rederive/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the `/rederive` trigger.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rederive | Pass | Pass | Warn |

The single sampled skill carries 2 Pass and 1 Warn (Snyk). It runs `git`, `bash` and `python3` locally and sends no telemetry, but the Snyk warning is worth re-checking before relying on it in production.

## Limitations

- Snapshot data, verified 2026-12-29: 2,966 combined installs across 1 indexed listing; 2,803 GitHub stars; MIT; last pushed 2026-11-19. Counts drift over time.
- One indexed listing only; the security sample covers 1 of 1 skills with 2 Pass and 1 Warn.
- Needs `git`, `bash` and `python3`; it clones remote repos into the current folder unless `REDERIVE_CLONE_DIR` is set.
- The answers live in `.rederive/map.md`; opening it early defeats the exercise.

## Related

- [PR Lens - Visual Code Understanding Skill Setup](/hermes/skills/catalog/coldteadotai-pr-lens-setup)
- [Codebase - Agent Skill Suite for Code Quality Setup](/hermes/skills/catalog/organizzolini-codebase-setup)
- [ELI5 - Explain Anything to Any Audience Setup](/hermes/skills/catalog/dreambigou-eli5-setup)
- [lencx Skills - Coding Protocol and Keel Setup](/hermes/skills/catalog/lencx-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run it on a repo you already know to calibrate, then on a codebase you want to learn.
- Set `REDERIVE_CLONE_DIR` before starting so cloned repos land where you want them.
- Do not open `.rederive/map.md` until you finish; it holds the answers.
- Read `.rederive/log.md` at the end to see where you struggled and what to practice.
- Use it before an interview to re-derive your own AI-written project's design decisions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
