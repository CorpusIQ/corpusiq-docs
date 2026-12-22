---
title: "Reactive Resume Skills - Career Agent Suite Setup"
description: "reactive-resume/reactive-resume: 1.5K combined installs across 34 listings; resume, cover letter and job search skills from the free resume builder."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/reactive-resume-reactive-resume-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "resume", "cover letter", "job search", "career"]
---

# Reactive Resume Skills - Setup Guide

**Source:** [reactive-resume/reactive-resume](https://www.skills.sh/reactive-resume/reactive-resume) via skills.sh - 1.5K combined installs across 34 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 46,781 stars, MIT license, `main` branch, last pushed 2026-12-19, two skill dirs under `.agents/skills/` in this repo plus 32 resume skills in the separate `reactive-resume/skills` repo (3,534 files).
**Category:** Resume writing / job search
**Quality Tier:** 🟠 Orange. 20 of 34 sampled skills, 3 scanners each: 52 Pass, 7 Warn, 1 Fail.

Reactive Resume is a free, open-source resume builder, and its skills.sh index surfaces 34 listings that cover the whole job-search lifecycle: writing and tailoring resumes, cover letters, interview prep and practice, offer negotiation, and application tracking. The one notable structural quirk is that the skill files are split across two repositories: 32 resume skills live in the separate `reactive-resume/skills` repo, while `fill-translations` and `release` sit in the main repo's `.agents/skills/` directory.

The suite is anchored by `resume-builder` (625 installs), which emits a valid Reactive Resume JSON document that imports at rxresu.me. Around it sit role-specific resume skills (software engineer, project manager, and a long tail of function-specific ones), plus the workflow skills: `resume-tailor` for matching one resume to one posting, `resume-content-guide` for what belongs on a resume, and `interview-prep` plus `mock-interview` for the interview stage. Several skills optionally use the Reactive Resume MCP tools when connected.

## Installation

The main app README carries no `npx skills` line for these skills and points to the separate `reactive-resume/skills` repo; the skills.sh listing command is:

```bash
npx skills add reactive-resume/reactive-resume
```

The 32 resume skills are distributed from the `reactive-resume/skills` repo, so the clone-and-copy path is:

```bash
git clone https://github.com/reactive-resume/skills.git
cp -R skills/skills/* ~/.claude/skills/
```

The two in-tree skills (`fill-translations`, `release`) live under `.agents/skills/` in the main `reactive-resume/reactive-resume` repo.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| resume-builder | 625 | Build a complete resume as Reactive Resume JSON that conforms to the schema and imports at rxresu.me. |
| resume-tailor | 70 | Tailor one resume to one posting with a requirements table, evidence map and tailored copy. |
| resume-content-guide | 60 | Advise what belongs on a resume, section order, length, gaps and country or industry conventions. |
| resume-bullet-writer | 59 | Turn duties into truthful impact bullets, asking for real evidence and preserving estimates. |
| mock-interview | 46 | Run a mock interview for a job description, playing interviewer by round and persona with rubric scores. |
| interview-prep | 46 | Prepare for an interview from real experience: story bank, company brief, predicted questions and debrief. |
| job-application-manager | 44 | Run the job-search pipeline: track applications, follow-ups, a weekly review and drafted outreach. |
| offer-negotiation | 43 | Evaluate and negotiate offers: decode terms, benchmark pay, draft one counter and role-play the recruiter. |
| software-engineer-resume | 32 | Write engineering resumes for frontend, backend, platform, DevOps, SRE and security roles. |
| resume-writer | 29 | Write or rewrite a complete resume as copy-ready text from work history or notes. |
| resume-proofreader | 28 | Proofread resume, CV and cover-letter drafts for grammar, clarity and unsupported wording. |
| cover-letter-writer | 24 | Write or edit a cover letter or application email from experience and a target role. |
| fill-translations | 23 | Fill missing Reactive Resume translations across locales with parallel subagents and prove completeness. |
| linkedin-profile-writer | 22 | Write LinkedIn headlines, About sections and experience descriptions from verified career facts. |
| application-answers | 22 | Draft job-application short answers and selection-criteria responses within supplied limits. |
| accomplishment-inventory | 22 | Interview the user to build a reusable bank of achievements, scope and evidence before writing. |

The remaining 18 indexed listings range from 16 to 20 installs.

## Why This Matters for Hermes Agents

Resume and interview work is a strong fit for agents because it is text-heavy, evidence-driven and repetitive across postings, and the suite is unusually disciplined about honesty. `resume-bullet-writer` refuses to invent metrics, `offer-negotiation` keeps unknowns unknown, and `mock-interview` builds model answers only from the user's real experience. That evidence-before-claims posture is worth copying into any agent skill that produces claims about a person or a company.

The modular split is the other lesson. Instead of one giant skill, the suite separates the workflow steps (tailor, content guide, bullet writer, proofreader) from the role-specific templates and the interview and negotiation stages, and each skill names the others it defers to. That keeps each SKILL.md focused and lets an agent pick the right one for a narrow task.

For builders, the two-repo layout is a practical reminder that a skills.sh listing can be indexed under one repo name while the files actually ship from another, which matters when you clone and copy by hand.

## Usage

| You say | What happens |
|---|---|
| "Tailor my resume to this job posting" | `resume-tailor` builds a requirement table and tailors headline, summary and bullet order. |
| "Make my resume importable JSON" | `resume-builder` emits valid Reactive Resume JSON with UUIDs and layout. |
| "Mock interview me for this role" | `mock-interview` plays the interviewer by round and scores each answer. |
| "I have an interview tomorrow, prep me" | `interview-prep` builds a STAR story bank and a cited company brief. |
| "Rewrite these bullets with real impact" | `resume-bullet-writer` turns duties into truthful, quantified bullets. |
| "I got an offer, is it good?" | `offer-negotiation` decodes the terms and benchmarks against checkable pay data. |
| "Log this application and set a follow-up" | `job-application-manager` records the stage and drafts the follow-up message. |

## Verification

Confirm the skill files exist on the `main` branch of each repo before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/reactive-resume/skills/main/skills/resume-builder/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/reactive-resume/reactive-resume/main/.agents/skills/fill-translations/SKILL.md | head -12
```

The main repo carries only `fill-translations` and `release` under `.agents/skills/`; the other 32 resume skills live in `reactive-resume/skills`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| resume-builder | Pass | Pass | Pass |
| resume-tailor | Pass | Pass | Warn |
| resume-content-guide | Pass | Pass | Warn |
| resume-bullet-writer | Pass | Pass | Warn |
| mock-interview | Pass | Pass | Warn |
| interview-prep | Pass | Pass | Warn |
| job-application-manager | Pass | Pass | Warn |
| offer-negotiation | Fail | Pass | Warn |
| software-engineer-resume | Pass | Pass | Pass |
| resume-writer | Pass | Pass | Pass |
| resume-proofreader | Pass | Pass | Pass |
| cover-letter-writer | Pass | Pass | Pass |
| fill-translations | Pass | Pass | Pass |
| linkedin-profile-writer | Pass | Pass | Pass |
| application-answers | Pass | Pass | Pass |
| accomplishment-inventory | Pass | Pass | Pass |
| project-manager-resume | Pass | Pass | Pass |
| portfolio-case-study | Pass | Pass | Pass |
| technical-writer-resume | Pass | Pass | Pass |
| sales-resume | Pass | Pass | Pass |

The sample covers 20 of 34 indexed listings, with 52 Pass, 7 Warn and 1 Fail. The single Fail is `offer-negotiation` on the Gen Agent Trust Hub; the Warns sit on Snyk across the workflow skills and Socket is Pass everywhere. Skills optionally reach the Reactive Resume MCP when connected, so review which tools they call before use.

## Limitations

- Snapshot data, verified 2026-12-21: 1,508 combined installs across 34 indexed listings; 46,781 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- The 34 indexed listings span two repos: 32 skills ship from `reactive-resume/skills`, while `fill-translations` and `release` live in the main repo's `.agents/skills/`.
- The repository tree for the main repo only shows those two in-tree skills; the other 32 have no counterpart in the main repo.
- Skills are oriented to the Reactive Resume product (JSON schema and MCP tooling); several reference Reactive Resume MCP tools as an optional dependency.
- `offer-negotiation` carries a Gen Agent Trust Hub Fail and seven skills carry a Snyk Warn; read them before production use.

## Related

- [Corporate Role Skills - Role-Based Claude Skills Setup](/hermes/skills/catalog/corporate-role-skills-setup)
- [Gingiris Skills - SEO, GEO and Growth Ops Setup](/hermes/skills/catalog/gingiris-skills-setup)
- [Fintech Algorithms - Quantitative Finance Library Setup](/hermes/skills/catalog/islambaraka90-fintech-algorithms-library-setup)
- [The Job Interview Guide - Interview Prep Skills Setup](/hermes/skills/catalog/proyecto26-thejobinterviewguide-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `resume-builder` when you need a JSON document that imports cleanly, and `resume-writer` for a plain text draft.
- Tailor per posting with `resume-tailor`; do not reuse one generic resume and expect keyword coverage.
- Run `resume-proofreader` as a final editorial pass after any generated content.
- Connect the Reactive Resume MCP only if you actually want the skills reading and writing the app's data.
- Keep the two-repo split in mind: clone `reactive-resume/skills`, not just the main app repo, to get the resume skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
