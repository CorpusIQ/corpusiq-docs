---
title: "HireReady - Resume Benchmark and Job Application Setup"
description: "charliecl-lau/hireready: 0.1K combined installs across 1 listing; resume benchmark, rewrite and job application help in three languages."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/charliecl-lau-hireready-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "resume", "job search", "career"]
---

# HireReady - Setup Guide

**Source:** [charliecl-lau/hireready](https://www.skills.sh/charliecl-lau/hireready) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 390 stars, MIT license, `main` branch, last pushed 2026-12-24, one skill under `skills/benchmark-resume/` (`SKILL.md`, assets, scripts and playbook), 27 files.
**Category:** Job search and resume preparation (benchmarking, rewriting and application autofill)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

charliecl-lau/hireready is an AI agent skill for job seekers. It benchmarks a resume against documented peers, rewrites or tailors a resume through a short evidence interview, and prepares job applications the user submits. Each feature works alone, in English, Traditional Chinese or Simplified Chinese, and with Claude Code, Codex, Gemini CLI and more.

The skill has three features: Resume Benchmark, Resume Rewrite and Auto Apply. HireReady never submits an application itself: it prepares the answers, fills in forms where the agent's browser supports it, and stops for sign-ins, CAPTCHAs, consent and voluntary questions.

## Installation

Send the setup prompt to your agent, or install the skill directly. The direct install command per platform (add `--yes` to skip prompts):

```bash
npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent claude-code --global
npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent codex --global
npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent gemini-cli --global
```

To update, run `npx skills update benchmark-resume --global`. Without npx, download and extract the repository ZIP and run `python install.py claude`, `python install.py codex`, `python install.py gemini`, `python install.py grok` or `python install.py muse` for your agent. You can also skip installation entirely: attach your resume in ChatGPT or another chat and paste one of the plain-text feature files from `web/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| benchmark-resume | 123 | Benchmark a resume against documented peers, rewrite or tailor it through a short evidence interview, and prepare job applications the user submits, in three languages. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A resume rewrite usually fails because the best evidence is missing from the page, and the agent fills the gap with guesses. HireReady inverts that: it asks one question at a time about the user's part, decisions and results, then writes only facts the user confirmed, and it shows the evidence for each main change.

For builders shipping a job-search assistant, the safety model is the notable part. The benchmark reports a score, rank and percentile with an explicit confidence label and a caveat that it rests on public profiles and is not calibrated against hiring outcomes. Auto Apply stops for sign-ins, CAPTCHAs and consent, and the user submits each form, so the agent never files an application on its own.

## Usage

| You say | What happens |
|---|---|
| "How competitive am I?" | Loads benchmark-resume and reports a score, rank and percentile against documented peers. |
| "Improve my resume" | Loads the rewrite feature, interviews for facts, and returns an editable Word resume or a revised bullet. |
| "Help me apply to this job" | Loads Auto Apply, prepares a private application for approval, then fills the form where supported. |
| "Set up my HireReady profile" | Saves confirmed facts into an optional My application profile.md file for reuse. |
| "Show me the HireReady playbook" | Opens the playbook with each feature, examples and common fixes. |
| "Skip the interview" | Goes straight to a resume draft without the evidence questions. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/skills/benchmark-resume/SKILL.md | head -8
```

After installing, check for an existing copy with `npx skills list --global` or look for `benchmark-resume` in the skills folder, then compare the version at the top of its SKILL.md with the published one.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| benchmark-resume | Pass | Pass | Warn |

The single sampled listing scores Pass from Gen Agent Trust Hub and Socket, with a Warn from Snyk. This is the only indexed listing, so the verdict covers the whole suite.

## Limitations

- Snapshot data, verified 2026-12-29: 123 combined installs across 1 indexed listing; 390 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- The benchmark rests on public profiles and has not been calibrated against hiring outcomes; treat it as a guide, not a prediction.
- Auto Apply stops for sign-ins, CAPTCHAs, consent and voluntary questions, and the user submits each form; no employer site has been tested yet.
- The profile form sends nothing, but the saved profile is readable text with no password; when an agent reads it, that agent's provider processes the contents.
- The README uses the Charliecl-Lau/HireReady casing while the skills.sh source URL uses charliecl-lau/hireready.

## Related

- [Cracked - Interview and Job Hunt Skills Setup](/hermes/skills/catalog/nishant-tiwari24-cracked-setup)
- [Interview Coach - Job Search Coaching Skill Setup](/hermes/skills/catalog/noamseg-interview-coach-skill-setup)
- [Reactive Resume Skills - Job Search Suite Setup](/hermes/skills/catalog/reactive-resume-skills-setup)
- [Resume Intelligence - Evidence-Backed Resume Builder Setup](/hermes/skills/catalog/rahulbsw-resume-builder-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Say "skip the interview" to go straight to a draft if you want the rewrite without questions.
- Keep the accepted rewrite as your master resume so you do the evidence interview once.
- Name a role or city when benchmarking to target the right hiring market; the default sample is 50 peers.
- Say "Show me the HireReady playbook" whenever you want the guide to each feature.
- Add `--yes` to the npx skills add command so neither prompt waits for an answer.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
