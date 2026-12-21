---
title: "Proficiently Skills - AI Job Search Suite Setup"
description: "proficientlyjobs/proficiently-claude-skills: 1.4K combined installs across 7 listings; AI job search, resume tailoring and cover letter writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/proficientlyjobs-proficiently-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "job search", "resume", "career", "claude code"]
---

# Proficiently Skills - Setup Guide

**Source:** [proficientlyjobs/proficiently-claude-skills](https://www.skills.sh/proficientlyjobs/proficiently-claude-skills) via skills.sh - 1.4K combined installs across 7 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 502 stars, no LICENSE file, `main` branch, last pushed 2026-03-12, skills under `skills/<name>/SKILL.md` (35 files).
**Category:** Job search / career automation
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 12 Pass, 8 Warn, 1 Fail.

Proficiently is a Claude Code plugin for AI-powered job searching, resume tailoring and cover letter writing, built by Proficiently. The seven skills form a pipeline: onboard once, search, tailor, write, apply, and scan your network, with a Telegram loop that lets you drive the whole thing from your phone.

All skills share a `~/.proficiently/` directory for personal files, and each job application gets its own folder holding the posting, tailored resume and cover letter. Browser automation for application forms is handled through the Claude in Chrome extension.

## Installation

Add the repository as a Claude Code plugin marketplace, then install the plugin:

```bash
claude plugin marketplace add https://github.com/proficientlyjobs/proficiently-claude-skills.git
claude plugin install proficiently@proficiently
```

Then run setup:

```
/proficiently:setup
```

Setup creates `~/.proficiently/`, prompts for your resume, configures preferences, optionally imports LinkedIn contacts and runs a work history interview. You can also drop your resume in first:

```bash
mkdir -p ~/.proficiently/resume
cp /path/to/your/resume.pdf ~/.proficiently/resume/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| job-search | 641 | Search for jobs matching your resume and preferences, flagging companies where you have connections. |
| tailor-resume | 146 | Tailor your resume for a specific job posting and save it with the posting. |
| cover-letter | 144 | Write a natural, persuasive cover letter for a specific job posting. |
| network-scan | 135 | Scan your LinkedIn contacts' companies for matching job openings. |
| setup | 130 | One-time onboarding: upload resume, set preferences and do a work history interview. |
| apply | 130 | Fill out a job application form on Greenhouse, Lever or Workday. |
| jobsearch-telegram | 101 | Run a headless job search assistant over Telegram: apply, search and check status by chat. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Job search is a long, repetitive pipeline that agents are well suited to drive, but the real win is the shared data model. Proficiently keeps every artifact in one place: the posting, the tailored resume, the cover letter and the application log per job, so each step builds on the last instead of starting over.

The apply and jobsearch-telegram skills show how far agent automation reaches: filling ATS forms on Greenhouse, Lever and Workday, and accepting "apply to this job" as a chat message from a phone. For builders, the ATS navigation patterns and fit-scoring references are the reusable parts.

The plugin is free and open source; the company's paid product handles the whole search on your behalf.

## Usage

| You say | What happens |
|---|---|
| "Find jobs matching my resume" | Searches openings against your preferences and flags companies where you have contacts. |
| "Tailor my resume for this posting" | Rewrites the resume for that job and saves posting and resume together. |
| "Write a cover letter for the last job" | Uses the most recent posting and tailored resume to draft the letter. |
| "Apply to the last job" | Fills the Greenhouse, Lever or Workday form with your tailored resume and letter. |
| "Scan my network for openings" | Checks your LinkedIn contacts' companies for matching roles. |
| "Search data engineer roles" (via Telegram) | The background bot runs the search and replies with matches. |

## Verification

Confirm the job-search skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/proficientlyjobs/proficiently-claude-skills/main/skills/job-search/SKILL.md | head -12
```

After install, run `/proficiently:setup` and confirm `~/.proficiently/` is created with your resume and a profile.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| job-search | Warn | Pass | Warn |
| tailor-resume | Pass | Pass | Warn |
| cover-letter | Pass | Pass | Warn |
| network-scan | Pass | Pass | Warn |
| setup | Pass | Pass | Pass |
| apply | Pass | Pass | Warn |
| jobsearch-telegram | Fail | Warn | Warn |

The sample covers 7 of 7 indexed listings. One skill carries a Fail (jobsearch-telegram on the Gen Agent Trust Hub) and six carry Snyk Warns. The skills hold your resume and job history and drive a browser on application forms, so review what each skill reads and writes before use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,427 combined installs across 7 indexed listings; 502 GitHub stars; no LICENSE file; last pushed 2026-03-12. Counts drift over time.
- The GitHub metadata lists no LICENSE file, while the README states MIT; treat licensing as unconfirmed until a LICENSE file lands.
- The skills are framed as Claude Code plugin commands (`/proficiently:...`); Hermes and other SKILL.md-capable agents can read the skill layer but not the slash-command wiring.
- Browser automation for ATS forms depends on the Claude in Chrome extension and a running Chrome browser.
- The skills store personal data locally under `~/.proficiently/`, including your resume, work history and application logs.

## Related

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)
- [DarkMatter Claude Mods - Operations Skills Collection Setup](/hermes/skills/catalog/darkmatter-claude-mods-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/proficiently:setup` once and fully before the other skills; the work history interview feeds matching and tailoring.
- Use the `last` shorthand (`/proficiently:cover-letter last`, `/proficiently:apply last`) to chain steps without repeating context.
- Keep each application in its own folder under `~/.proficiently/jobs/` so the log, posting and tailored docs stay together.
- Start the Telegram loop with `/loop 1m /proficiently:jobsearch-telegram` to run the bot in the background.
- Read the shared `ats-patterns.md` reference before extending apply to a new ATS.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
