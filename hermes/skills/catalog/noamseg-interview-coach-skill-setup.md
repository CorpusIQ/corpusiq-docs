---
title: "Interview Coach - Job Search Coaching Skill Setup"
description: "noamseg/interview-coach-skill: 0.3K combined installs across 1 listing; a Claude Code interview coach covering the full job search lifecycle."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/noamseg-interview-coach-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "interview prep", "career coaching", "job search"]
---

# Interview Coach - Setup Guide

**Source:** [noamseg/interview-coach-skill](https://www.skills.sh/noamseg/interview-coach-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 2,657 stars, MIT license, `main` branch, last pushed 2026-05-29, a single SKILL.md at the repo root with a `references/commands/` directory, 51 files.
**Category:** Career coaching / interview preparation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

noamseg/interview-coach-skill is a Claude Code-based interview coach covering the full job search lifecycle, from job description analysis and resume optimization through mock interviews to post-offer negotiation. It ships 23 commands across application materials, interview prep, practice, analysis and compensation coaching.

Rather than a generic question bank, it scores answers across five dimensions (Substance, Structure, Relevance, Credibility, Differentiation), diagnoses root causes behind weak spots, builds a storybank you can retrieve under pressure, and adapts to your patterns. State persists in a `coaching_state.md` file so you pick up where you left off across sessions.

## Installation

The README has no `npx skills add` command; it uses clone-and-rename activation. For Claude Code:

```bash
git clone https://github.com/noamseg/interview-coach-skill.git
cd interview-coach-skill
mv SKILL.md CLAUDE.md
```

Then open the folder in Claude Code and say `kickoff`. For OpenAI Codex, rename `SKILL.md` to `AGENTS.md` instead. The skills.sh listing command is:

```bash
npx skills add noamseg/interview-coach-skill
```

The README notes the coach also works with Cursor or any environment with file system access, and requires a paid Claude or ChatGPT plan.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| interview-coach | 277 | A full job search coach: JD analysis, resume optimization, mock interviews, transcript analysis and negotiation. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

For an agent used as a career or prep assistant, this skill supplies the structure that a bare prompt lacks: a five-dimension scoring rubric calibrated to seniority, a decision tree that routes each weak area to the right drill, and a storybank with fit scoring so the agent retrieves the right story under pressure instead of improvising. The multi-format transcript analysis (behavioral, system design, panel, mixed) means the agent can ingest real interviews from Otter, Zoom, Teams and similar and normalize them automatically.

The persistence model is also worth noting: `coaching_state.md` tracks storybank, scores, patterns and calibration across sessions, and the system even tracks whether its practice scores predict real outcomes, recalibrating after enough real interviews.

## Usage

| You say | What happens |
|---|---|
| "kickoff" | Sets up your profile, track and preferences and produces an action plan. |
| "research Notion" | Builds a claim-verified company snapshot with a fit assessment. |
| "prep Stripe" | Builds a role-specific prep brief with predicted questions and story mapping. |
| "analyze" | Ingests a pasted transcript, auto-detects format, scores each unit and triages gaps. |
| "practice ladder" | Runs a constraint drill in progression, with gating thresholds. |
| "mock behavioral Stripe" | Runs a full 4-6 question interview simulation with holistic feedback. |
| "negotiate" | Coaches post-offer negotiation with strategy and exact scripts. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/noamseg/interview-coach-skill/main/SKILL.md | head -12
```

After installing, confirm the `references/commands/` directory contains the 23 per-command workflow files, and read the SKILL.md frontmatter to confirm the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| interview-coach | Pass | Pass | Warn |

The sample covers the single indexed listing. It carries one Snyk Warn and nothing fails. This is a prompt-and-workflow skill with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 277 combined installs across 1 indexed listing; 2,657 GitHub stars; MIT license; last pushed 2026-05-29. Counts drift over time.
- Installation is clone-and-rename (SKILL.md to CLAUDE.md or AGENTS.md), not a `npx skills add`; the skills.sh listing command may not reproduce the exact activation the README describes.
- The coach is high-candor and evidence-based by design; feedback directness (levels 1-5) is set during kickoff, with the challenge protocol active only at level 5.
- It is self-hosted: transcripts, resumes and coaching state are stored locally in your checkout, and the README describes no hosted service or telemetry.
- It requires a paid Claude (or ChatGPT for Codex) plan and file system access; it is not a cloud API.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `kickoff` first and share a real resume, not a summary; the coach's scoring quality depends on real material.
- Paste full transcripts into `analyze`; format auto-detection and normalization are what make the triage accurate.
- Keep a living storybank with `stories` and extract an earned secret for every story; that feeds resume, pitch and outreach.
- Run `progress` weekly to track self-assessment accuracy, and log real outcomes with `feedback` so calibration can work.
- Use `decode` before applying to a role, and batch triage (2-5 JDs) to find your market-validated sweet spot.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
