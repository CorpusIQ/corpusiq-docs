---
title: "Reactive Resume Skills - Job Search Suite Setup"
description: "reactive-resume/skills: 1.2K combined installs across 32 listings; resume and job-search skills for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/reactive-resume-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "resume", "job search", "career"]
---

# Reactive Resume Skills - Setup Guide

**Source:** [reactive-resume/skills](https://www.skills.sh/reactive-resume/skills) via skills.sh - 1.2K combined installs across 32 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 7 stars, MIT license, `main` branch, last pushed 2026-11-27, 32 skills under `skills/<name>/SKILL.md` with a `references/` folder per skill (85 files).
**Category:** Resume / job search
**Quality Tier:** 🟠 Orange. 20 of 32 sampled skills, 3 scanners each: 47 Pass, 11 Warn, 2 Fail.

Reactive Resume Skills is a 32-skill suite from the team behind Reactive Resume (rxresu.me) for the whole job-search pipeline: writing and tailoring resumes, preparing for interviews, negotiating offers, and tracking applications. The suite is built around a "truthful by design" rule: skills never invent employers, dates, numbers or results, and estimates stay approximate.

Skills work standalone or composed, and an optional Reactive Resume MCP server lets them read your resumes and applications and write changes back only after approval. Fourteen role-specific resume skills ask the questions that matter in each field, from quota attainment in sales to licensure in healthcare.

## Installation

```sh
npx skills add reactive-resume/skills --list
npx skills add reactive-resume/skills
npx skills add reactive-resume/skills --skill resume-tailor
```

For Claude Code, install the plugin and connect the MCP server in one step:

```sh
claude plugin install reactive-resume --marketplace reactive-resume/skills
```

For Codex:

```sh
codex plugin marketplace add reactive-resume/skills
codex plugin add reactive-resume@reactive-resume
codex mcp login reactive-resume
```

For other agents, connect the MCP server manually with `npx add-mcp https://rxresu.me/mcp --name reactive-resume`. Without a connection, every skill still works on text you paste into the chat.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| resume-tailor | 59 | Tailor one resume to one job posting: requirement table, evidence map, tailored copy and ATS guidance. |
| resume-content-guide | 56 | Advise what belongs on a resume or CV, what to omit, and country or industry conventions. |
| resume-bullet-writer | 54 | Turn resume duties into truthful impact bullets, asking for real evidence and estimates. |
| resume-proofreader | 48 | Proofread resume, CV and cover letter drafts for grammar, clarity and consistency. |
| software-engineer-resume | 44 | Write software engineering resumes for frontend, backend, mobile, DevOps and security roles. |
| resume-writer | 43 | Write or rewrite a complete resume as copy-ready text, plus standalone headlines and summaries. |
| resume-builder | 42 | Build a complete resume as Reactive Resume JSON that imports at rxresu.me. |
| linkedin-profile-writer | 40 | Write LinkedIn headlines, About sections and experience descriptions from verified career facts. |
| cover-letter-writer | 40 | Write or edit a cover letter or application email from experience and a target role. |
| mock-interview | 39 | Run a mock interview for a job, scoring answers with quote-backed rubrics. |
| job-application-manager | 39 | Track applications, stages and follow-ups, and draft networking and recruiter messages. |
| accomplishment-inventory | 39 | Interview the user to build a reusable bank of real achievements and evidence. |
| interview-prep | 37 | Prepare for a specific interview: story bank, company brief, likely questions, debrief. |
| entry-level-resume | 37 | Write first-job, student, internship and recent-graduate resumes from education and projects. |
| data-resume | 36 | Write data analyst, engineer and scientist resumes, connecting methods to decisions. |
| application-answers | 35 | Draft job-application short answers and selection-criteria responses from resume evidence. |

The remaining 16 indexed listings range from 30 to 34 installs.

## Why This Matters for Hermes Agents

The "truthful by design" constraint is the defining idea here: estimates stay approximate, and learning, planned work and team contributions are kept apart from completed individual achievements. That is the same discipline that should govern any agent producing a document on a user's behalf, not just resumes.

The composability model is clean: each skill is independent, and related skills hand off to each other when installed (resume-bullet-writer defers to resume-tailor for one posting, resume-builder for JSON). The optional MCP connection is a good pattern for skills that stay useful offline but become materially better with account access.

The role-skill grid (fourteen professions, each with a worked example) is a compact reference for how to specialize a general skill without duplicating its core workflow.

## Usage

| You say | What happens |
|---|---|
| "Write my resume from these notes" | Uses resume-writer or the matching role skill for a copy-ready draft. |
| "Tailor my resume to this job posting" | Uses resume-tailor to build a requirement table and tailored copy. |
| "I can't remember what I achieved last year" | Uses accomplishment-inventory to recover achievements into an evidence bank. |
| "Make me a resume I can import into Reactive Resume" | Uses resume-builder to produce importable Reactive Resume JSON. |
| "Mock interview me for this role" | Uses mock-interview to play the interviewer and score answers. |
| "Track this application and remind me to follow up" | Uses job-application-manager to log the stage and set a follow-up. |
| "I got an offer. Should I negotiate?" | Uses offer-negotiation to decode the offer and plan one counter. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/reactive-resume/skills/main/skills/resume-tailor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/reactive-resume/skills/main/skills/resume-builder/SKILL.md | head -12
```

After installing, list the suite with `npx skills add reactive-resume/skills --list`, and if you want account access, run `npx add-mcp https://rxresu.me/mcp --name reactive-resume` then sign in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| resume-tailor | Pass | Pass | Fail |
| resume-content-guide | Pass | Pass | Warn |
| resume-bullet-writer | Pass | Pass | Warn |
| resume-proofreader | Pass | Pass | Pass |
| software-engineer-resume | Pass | Pass | Warn |
| resume-writer | Pass | Pass | Warn |
| resume-builder | Pass | Pass | Pass |
| linkedin-profile-writer | Pass | Pass | Warn |
| cover-letter-writer | Pass | Pass | Warn |
| mock-interview | Pass | Pass | Warn |
| job-application-manager | Pass | Pass | Warn |
| accomplishment-inventory | Pass | Pass | Pass |
| interview-prep | Pass | Pass | Warn |
| entry-level-resume | Pass | Pass | Pass |
| data-resume | Pass | Pass | Pass |
| application-answers | Pass | Pass | Pass |
| offer-negotiation | Fail | Pass | Warn |
| designer-resume | Pass | Pass | Pass |
| technical-writer-resume | Pass | Pass | Pass |
| product-manager-resume | Pass | Pass | Warn |

The sample covers 20 of 32 indexed listings. Two skills carry a Fail (resume-tailor on Snyk and offer-negotiation on the Gen Agent Trust Hub) and eleven carry a Warn. Drafting never submits an application, sends a message or publishes a profile on the user's behalf.

## Limitations

- Snapshot data, verified 2026-12-21: 1,203 combined installs across 32 indexed listings; 7 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- The skills work on pasted text without an account, but the MCP connection is what lets them read and edit your real resumes; without it they are drafting assistants only.
- Employer instructions and the user's actual experience always take precedence over role defaults; the skills are explicitly designed never to invent facts.
- resume-tailor (Snyk Fail) and offer-negotiation (Gen Agent Trust Hub Fail) warrant a read of the skills.sh pages before production use.
- The Claude Code and Codex plugins are the convenient path, but the underlying skills stay portable to any SKILL.md-capable agent.

## Related

- [Corporate Role Skills - Role-Based Claude Skills Setup](/hermes/skills/catalog/corporate-role-skills-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Proficiently Skills - AI Job Search Suite Setup](/hermes/skills/catalog/proficientlyjobs-proficiently-claude-skills-setup)
- [The Job Interview Guide - Interview Prep Skills Setup](/hermes/skills/catalog/proyecto26-thejobinterviewguide-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the deliverable: resume-writer for text, resume-builder for importable JSON, a role skill for professional emphasis, resume-tailor for one specific posting.
- Build the accomplishment-inventory first; the bullet writer, tailor and interview skills all draw from it.
- Keep the MCP connection optional in your workflow: paste text for quick drafts, connect only when you want read/write access.
- Ask the skills to name their sources when they cite pay data or market norms; the negotiation skill keeps unknowns explicit.
- Install one skill at a time with --skill to keep context lean, rather than all 32 at once.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
