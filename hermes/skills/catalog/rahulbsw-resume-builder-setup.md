---
title: "Resume Intelligence - Evidence-Backed Resume Builder Setup"
description: "rahulbsw/resume-builder: 837 combined installs across 1 listing; evidence-backed resumes, job match reports, and interview prep."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rahulbsw-resume-builder-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "resume", "career", "job search"]
---

# Resume Intelligence - Setup Guide

**Source:** [rahulbsw/resume-builder](https://www.skills.sh/rahulbsw/resume-builder) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 3 stars, no LICENSE file, `master` branch, last pushed 2026-06-01, single skill under `plugins/resume-intelligence/skills/resume-intelligence/` with Codex, Claude, and Cursor plugin manifests.
**Category:** Career / resume authoring
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`rahulbsw/resume-builder` ships Resume Intelligence, a local Codex, Claude, and Cursor friendly plugin for building evidence-backed resumes, ATS-safe application files, recruiter-facing visual resumes, LinkedIn recommendations, job match reports, and interview prep from approved career evidence.

It is designed for profiles where evidence is spread across LinkedIn exports, local project documents, Confluence, Jira, public GitHub, GitHub Enterprise, open-source work, and job postings. The skill bundles roughly three dozen Markdown templates plus Python helpers for career-vault seeding, DOCX rendering, evidence normalization, and scorecard checks.

## Installation

Codex marketplace install:

```bash
codex plugin marketplace add rahulbsw/resume-builder
codex plugin add resume-intelligence@resume-builder-local
```

Claude Code marketplace install:

```bash
claude plugin marketplace add rahulbsw/resume-builder
claude plugin install resume-intelligence@resume-builder
```

The skills.sh CLI installs only the skill, without the full plugin metadata:

```bash
npx skills add https://github.com/rahulbsw/resume-builder/tree/master/plugins/resume-intelligence/skills/resume-intelligence -a codex
```

Start a new thread after installing so the new skill metadata and templates load.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| resume-intelligence | 837 | Build or tailor resumes with evidence-backed claims, ATS-safe DOCX, recruiter-facing visual HTML/PDF resumes, cover letters, LinkedIn recommendations, job match scoring, and interview prep from approved career evidence. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Resume Intelligence encodes a discipline that a generic prompt cannot: start from evidence, keep a source inventory and tool-usage log, and only then draft polished wording. That ordering is what makes the output trustworthy, and it is exactly the kind of workflow a Hermes agent should run rather than improvise.

The skill separates ATS-facing and human-facing outputs on purpose. The DOCX goes to job portals, while the HTML/PDF resume goes to recruiters and referrals, which keeps keyword coverage from degrading visual quality and vice versa.

The privacy and disclosure rules are part of the skill: never store credentials, ask before uploading private content to Canva or Figma, and treat enterprise Confluence, Jira, and internal metrics as confidential until explicitly approved. That turns a career assistant into a safe default for real user data.

For builders, the layout is a useful pattern: one skill directory, three plugin manifests, and a single marketplace JSON that serves Codex, Claude, and Cursor without per-host rewrites.

## Usage

| You say | What happens |
|---|---|
| "Build my resume from my LinkedIn export and local project docs" | resume-intelligence produces a source inventory, tool usage log, evidence log, ATS DOCX, visual HTML/PDF resume, LinkedIn recommendations, and interview prep. |
| "Tailor my resume and cover letter for this job posting" | It generates a gap analysis and keyword coverage without inventing unsupported claims. |
| "Score jobs against my resume evidence" | It searches for matching roles and scores each against evidence, years of experience, and target technologies. |
| "Prepare interview material from my strongest projects" | It creates project deep dives, technical-stack preparation, behavioral stories, and an interview-readiness scorecard. |
| "Build a Career Knowledge Vault" | It creates an Obsidian-friendly career-vault/ from evidence with project and technology pages, disclosure notes, and a linter report. |
| "Create my ATS DOCX plus a recruiter HTML/PDF resume" | It selects a visual template profile and hands off to Canva or Figma only when you approve it. |

## Verification

Probe the skill before installing. The SKILL.md and README return 200 on the `master` branch (not `main`):

```bash
curl -fsSL https://raw.githubusercontent.com/rahulbsw/resume-builder/master/plugins/resume-intelligence/skills/resume-intelligence/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/rahulbsw/resume-builder/master/README.md | head -20
```

The skill lives at `plugins/resume-intelligence/skills/resume-intelligence/` with a `references/` folder, `assets/` templates, and `scripts/` helpers. Keep the `master` branch in any raw URL you use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| resume-intelligence | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 837 combined installs across 1 indexed listing; 3 GitHub stars; no LICENSE file; last pushed 2026-06-01. Counts drift over time.
- There is no LICENSE file in the repo, so treat the code as all-rights-reserved rather than permissively licensed.
- It is a single-skill suite, narrowly scoped to resume, job match, and interview work.
- Full value depends on optional external tools: GitHub or gh, Confluence and Jira connectors, a browser, LibreOffice soffice, and optionally Figma or Canva.
- The repo has not been pushed since 2026-06-01, so the plugin is stable but not under active development.
- The skill does not scrape LinkedIn; it consumes pasted content, exports, public notes, or user-provided summaries.

## Related

- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)
- [OpportunityOS - Job and Apartment Workflow Setup](/hermes/skills/catalog/arthurzakirov-opportunityos-setup)
- [Author Toolkit - Fiction and Nonfiction Writing Setup](/hermes/skills/catalog/author-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the setup doctor after cloning: `python3 plugins/resume-intelligence/skills/resume-intelligence/scripts/setup_doctor.py .`
- Keep ATS and visual outputs separate; the DOCX is for portals, the HTML/PDF is for humans.
- Require the source inventory and evidence log before letting the skill draft polished wording.
- Use safe local-only mode until connectors and third-party uploads are explicitly approved.
- Treat the `master` branch as canonical and do not "fix" raw URLs to `main`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
