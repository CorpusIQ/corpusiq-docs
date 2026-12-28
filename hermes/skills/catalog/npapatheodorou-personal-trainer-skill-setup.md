---
title: "Personal Trainer Skill - AI Coach and Nutritionist Setup"
description: "npapatheodorou/personal-trainer-skill: 0.1K combined installs across 1 listing; an evidence-based AI personal trainer and nutritionist coach."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/npapatheodorou-personal-trainer-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "fitness", "nutrition", "health"]
---

# Personal Trainer Skill - Setup Guide

**Source:** [npapatheodorou/personal-trainer-skill](https://www.skills.sh/npapatheodorou/personal-trainer-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 36 stars, no LICENSE file, `main` branch, last pushed 2026-06-22, one skill in `personal-trainer/SKILL.md` with `references/` and blank `assets/` templates, 13 files.
**Category:** Fitness and nutrition coaching
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Coach is a portable, evidence-based AI personal trainer and nutritionist that turns any file-capable agent into a coach for one athlete. It programmes training with RPE-based progressive overload, logs sessions, tracks progress, calculates calorie and macro targets, builds meal plans, and remembers everything between conversations by keeping a profile and logs in files.

It ships two entry points into the same knowledge base: a Claude Code and claude.ai skill in `personal-trainer/SKILL.md`, and a cross-agent `AGENTS.md` that Codex, opencode, Cursor, Gemini CLI and other AGENTS.md-aware tools read automatically. Every recommendation is grounded in the strength-and-conditioning and nutrition literature, and the skill grades its own confidence and refuses to fabricate citations.

## Installation

The README carries no `npx skills add` line; it installs by copying the skill folder or reading `AGENTS.md`. The skills.sh listing command is:

```bash
npx skills add npapatheodorou/personal-trainer-skill
```

For Claude Code, copy the skill into a skills directory:

```bash
cp -r personal-trainer ~/.claude/skills/personal-trainer
```

Then open Claude Code in the folder where you want the `coach-data/` folder to live and say "Be my coach. Let's set up my profile." Confirm the install with `/skills`. For Codex, opencode, Cursor, Gemini CLI and other AGENTS.md-aware tools, open the folder and the root `AGENTS.md` loads automatically; opencode also has a dedicated `.opencode/agent/coach.md` agent. On first use the agent copies blank templates from `assets/` into a working `coach-data/` folder where your data lives.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| personal-trainer | 104 | A complete evidence-based personal trainer and nutritionist that programmes training, logs sessions and builds meal plans with persistent memory. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Persistence is the difference between a coach and a chatbot, and this skill makes it explicit. On every run it reads a `coach-data/` folder and writes updates back after each session log, target calculation or programme change, so the next conversation picks up where the last one left off. The lift log is append-only because it is the source of truth for progress.

The evidence discipline is worth copying too. The skill maps each coaching rule back to its research basis, grades its confidence as strong, moderate or emerging, and rejects pseudoscience outright. For an agent that gives health advice, that honesty layer is what keeps it from confidently dispensing bad guidance.

For Hermes builders, the two-entry-point packaging is a clean pattern: one `SKILL.md` for Claude with frontmatter that auto-activates, and one `AGENTS.md` for everything else, both routing to shared reference files via progressive disclosure so the always-loaded context stays small.

## Usage

| You say | What happens |
|---|---|
| "Be my coach. Let's set up my profile." | Loads the skill, runs onboarding and creates the `coach-data/` folder with your stats and goals. |
| "Build me a 4-day programme" | Returns a full Day 1 plus structure for the remaining days and saves it to `programme.md`. |
| "Log today's workout" | Appends the session to the append-only lift log and checks progressive overload. |
| "Calculate my fat-loss calories and protein" | Runs the Mifflin-St Jeor working, sets targets and saves them to `nutrition.md`. |
| "Build a meal plan for this week" | Produces a practical meal plan that respects your restrictions and macros. |
| "I stalled on bench. What now?" | Diagnoses the plateau and proposes a deload or exercise swap based on the log. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/npapatheodorou/personal-trainer-skill/main/personal-trainer/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| personal-trainer | Pass | Pass | Pass |

The single sampled skill carries 3 Pass, 0 Warn and 0 Fail across the three scanners, a clean verdict. Re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 104 combined installs across 1 indexed listing; 36 GitHub stars; no LICENSE file; last pushed 2026-06-22. Counts drift over time.
- The repository carries no LICENSE file, so licensing is unconfirmed.
- It is a single-skill repository, so the one listing is the whole suite.
- Persistence depends on file read/write access; claude.ai Projects cannot write back, so you must paste updated logs back manually.
- It is a coaching tool, not medical advice: it defers to a qualified professional on diagnosed conditions.

## Related

- [Health Coach - AI Health Management Skill Setup](/hermes/skills/catalog/h1an1-health-coach-setup)
- [Terra API Skills - Health Data Integration Setup](/hermes/skills/catalog/tryterra-agent-skills-setup)
- [Garmin Connect CLI - Fitness Data Skill Setup](/hermes/skills/catalog/eddmann-garmin-connect-cli-setup)
- [Science-Based Lifter - Evidence-Based Training Skills Setup](/hermes/skills/catalog/borisghidaglia-science-based-lifter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the `coach-data/` folder in one stable working directory so the persistent memory follows the session.
- Use the append-only lift log as the single source of truth for progress; never edit old entries.
- Ask "why" or "what's the source" on any recommendation to get the rationale and citation.
- Copy the blank `assets/` templates into `coach-data/` once rather than pasting content into the skill folder.
- Pair it with a health-data integration skill if you want wearable metrics feeding the same coach.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
