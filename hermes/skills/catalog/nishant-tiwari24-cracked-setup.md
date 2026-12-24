---
title: "Cracked - Interview and Job Hunt Skills Setup"
description: "nishant-tiwari24/cracked: 1.9K combined installs across 19 listings; interview-prep skills for mock DSA rounds, resume roasts and offer decoding."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nishant-tiwari24-cracked-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "interviews", "career", "leetcode"]
---

# Cracked - Setup Guide

**Source:** [nishant-tiwari24/cracked](https://www.skills.sh/nishant-tiwari24/cracked) via skills.sh - 1.9K combined installs across 19 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 400 stars, MIT license, `main` branch, last pushed 2026-11-14, skills under `skills/<category>/<name>/SKILL.md` across core, interview, profile and strategy, 277 files.
**Category:** Interview and job-hunt agent skills (mock interviews, online assessments, resume review, offer negotiation)
**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 47 Pass, 8 Warn, 2 Fail.

nishant-tiwari24/cracked turns Claude Code, Codex, Cursor, GitHub Copilot or Gemini CLI into an interviewer, coach and career team. It covers company-wise mock DSA interviews for Google, Amazon, Microsoft, Flipkart and 470+ companies, timed online assessments graded against hidden test cases, system design and HR rounds, a resume roast with an ATS score, and a prep plan built from real weak spots.

The 19 skills are small and composable, with a shared memory layer (cracked-profile) that logs scorecards to a local journal under ~/.cracked. Company questions come from a community-maintained dataset fetched at runtime, and everything runs locally with no account or server.

## Installation

Claude Code:

```bash
claude plugin marketplace add nishant-Tiwari24/cracked
claude plugin install cracked@cracked
```

Codex:

```bash
codex plugin marketplace add nishant-Tiwari24/cracked
codex plugin add cracked@cracked
```

Other agents:

```bash
npx skills@latest add nishant-Tiwari24/cracked -a <agent>
```

Then run `/setup-cracked` once to create the profile, build company research, check the toolchain and get three starter sessions.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cracked-profile | 108 | Load, create and update the candidate profile and journal; the shared memory every other skill calls first. |
| setup-cracked | 104 | One-time setup: profile, target-company research, environment check and first three sessions. |
| roast-my-resume | 104 | Brutal resume review with an ATS score, recruiter scan and fabrication-free rewrites. |
| system-design-mock | 102 | Run a system design interview (HLD or LLD) calibrated to the candidate's level. |
| company-intel | 102 | Build a cached prep dossier for a target company: rounds, OA format, reported questions. |
| defend-my-project | 101 | Cross-examine the candidate on their real project code and write a defense sheet. |
| referral-dm | 100 | Write hiring-post comments, connection notes, DMs and outreach that get referrals. |
| resume-blueprint | 99 | Produce a company-specific resume blueprint and fill-in skeleton from real experience. |
| mock-interview | 99 | Run a timed DSA interview with company-wise questions, hints, code execution and a verdict. |
| jd-match | 99 | Match a resume against a job description with a transparent score and gap triage. |
| hr-round | 99 | Practice HR and behavioral rounds scored on STAR, saved to a story bank. |
| rejection-review | 98 | Structured post-mortem after an interview, finding root causes and three drills. |
| prep-plan | 98 | Build a week-by-week prep plan from deadline, targets and journal weak spots. |
| core-viva | 98 | Rapid-fire CS fundamentals viva across OS, DBMS, CN, OOP and SQL. |
| offer-decode | 97 | Decode a job offer or CTC into in-hand pay, red flags and a negotiation draft. |
| oa-sim | 97 | Simulate a timed online assessment graded against hidden test cases. |
| make-it-hireable | 97 | Upgrade a college project to production grade in reviewed steps on a branch. |
| github-glowup | 97 | Audit and upgrade a GitHub profile the way recruiters see it. |

The remaining 1 indexed listing is pattern-coach (96 installs), Socratic DSA pattern coaching that never hands over the solution.

## Why This Matters for Hermes Agents

Interview prep skills are a natural fit for an agent because the value is in the process, not the data: a timed interviewer that withholds constraints, gives graded hints and runs your code against hidden cases is exactly the interactive workflow an agent can sustain that a static list of 450 problems cannot.

The cracked design leans on two ideas worth copying: a shared memory layer (cracked-profile plus the journal) so every session starts from the candidate's real history, and a hard rule against fabrication so resumes and prep plans never invent metrics or facts.

Company mode is the differentiator: naming a company anywhere adapts every skill, backed by a cached company dossier built from a community dataset of reported questions.

## Usage

| You say | What happens |
|---|---|
| "Roast my resume" | roast-my-resume gives an ATS score and line-by-line rewrites without inventing metrics. |
| "Mock interview for Google, medium" | mock-interview runs a timed DSA round with company-wise questions and a verdict. |
| "Run an OA for Amazon" | oa-sim generates a timed assessment graded against hidden tests. |
| "Decode this offer letter" | offer-decode computes in-hand pay and flags red flags. |
| "Am I a fit for this job?" | jd-match scores the resume against the JD and triages gaps. |
| "Build my 4-week prep plan" | prep-plan plans around deadline, targets and journal weak spots. |
| "Write a referral DM for this hiring post" | referral-dm picks the channel and writes the message. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/nishant-Tiwari24/cracked/main/skills/interview/mock-interview/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cracked-profile | Pass | Pass | Pass |
| setup-cracked | Pass | Pass | Pass |
| roast-my-resume | Warn | Pass | Pass |
| system-design-mock | Warn | Pass | Pass |
| company-intel | Pass | Pass | Warn |
| defend-my-project | Pass | Pass | Warn |
| referral-dm | Pass | Pass | Pass |
| resume-blueprint | Pass | Pass | Pass |
| mock-interview | Fail | Pass | Warn |
| jd-match | Pass | Pass | Warn |
| hr-round | Pass | Pass | Pass |
| rejection-review | Pass | Pass | Pass |
| prep-plan | Pass | Pass | Pass |
| core-viva | Pass | Pass | Pass |
| offer-decode | Pass | Pass | Warn |
| oa-sim | Warn | Pass | Pass |
| make-it-hireable | Pass | Pass | Pass |
| github-glowup | Pass | Pass | Fail |
| pattern-coach | Pass | Pass | Pass |

The sample covers all 19 listings: 47 Pass, 8 Warn, 2 Fail. The two Fails are mock-interview on the Gen Agent Trust Hub and github-glowup on Snyk; both skills run code or scan a GitHub profile, so review their pages before unattended use.

## Limitations

- Snapshot data, verified 2026-12-24: 1,895 combined installs across 19 indexed listings; 400 GitHub stars; MIT; last pushed 2026-11-14. Counts drift over time.
- All data lives in ~/.cracked (or CRACKED_HOME) as plain Markdown; there is no account, server or tracking, and company questions are community-sourced and labeled frequently reported, never leaked.
- Skills hand off to each other; in agents without a Skill tool, install the whole set and always include cracked-profile.
- mock-interview and github-glowup carry a Fail verdict from one scanner, so treat those two with extra care.

## Related

- [TrainWithShubham Skills - DevOps Career Tools Setup](/hermes/skills/catalog/trainwithshubham-skills-setup)
- [ARC-1 - SAP ABAP MCP Server Setup](/hermes/skills/catalog/arc-mcp-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Doctrine Skills - Agentic Engineering Workflow Setup](/hermes/skills/catalog/davidlee-doctrine-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /setup-cracked once before anything else; it builds the profile and company research.
- Keep the whole set installed and always include cracked-profile so handoffs work.
- Use company mode by naming the company anywhere; every skill adapts.
- Review the mock-interview and github-glowup security pages before unattended use.
- Everything is local Markdown under ~/.cracked; back it up alongside the rest of your dotfiles.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
