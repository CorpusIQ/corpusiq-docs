---
title: "InterviewRadar - Chinese Interview Prep Skill Setup"
description: "kunchen1110/interviewradar: 0.1K combined installs across 1 listing; resume-anchored Chinese interview prep built from real interview reports."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kunchen1110-interviewradar-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "interview prep", "chinese", "resume"]
---

# InterviewRadar - Setup Guide

**Source:** [kunchen1110/interviewradar](https://www.skills.sh/kunchen1110/interviewradar) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 252 stars, MIT license, `main` branch, last pushed 2026-11-23, a single SKILL.md at the repository root with a scripts/ and tests/ tree, 79 files.
**Category:** Interview preparation (Chinese interview prep, resume-anchored question chains, source-grounded question extraction)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

InterviewRadar builds a personalized Chinese interview prep package from your resume, anchored to your own projects, by mining real interview reports from NowCoder, GitHub and public blog pages rather than generating questions from scratch. Its differentiator is traceability: every high-frequency question is tied to source evidence, and questions are ranked by independent-source count times recency with a hard 730-day cutoff.

The workflow splits reasoning from deterministic work: an agent (Claude Code or Codex) does the domain judgment, seed words, URL bucketing and project anchoring, while Python scripts handle parsing, recency filtering, dedup ranking and degradation, coordinated through JSON on disk.

## Installation

```bash
npx -y skills add https://github.com/KunChen1110/InterviewRadar -a claude-code -g
```

Or clone and install the Python dependencies manually:

```bash
git clone https://github.com/KunChen1110/InterviewRadar.git
cd InterviewRadar
python3 -m venv .venv
.venv/bin/python -m pip install -U pip
.venv/bin/python -m pip install -r requirements.txt
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| interview-radar | 100 | Generate a source-grounded, resume-anchored Chinese interview prep package with follow-up chains. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Static question banks are the wrong shape for interview prep: interviewers ask from the resume, not from a catalog, and most of a thousand rote questions will never come up. This skill inverts that, pulling only the questions that are both recent and relevant to the candidate's own projects, and anchoring each high-frequency question into a chain of follow-ups tied to a specific project.

For a Hermes agent helping a candidate prepare, traceability is the part that matters: every question carries a source link and an original-evidence snippet, so the answer can be checked rather than trusted, and undated sources are demoted instead of dropped. The output is a Chinese Markdown prep package with a gap analysis and project-anchored question chains.

The caveat is coverage: default text sources (NowCoder, GitHub, blog pages) need no extra crawler, but Xiaohongshu requires a one-time MediaCrawler setup with a browser cookie, and any degradation is stated in the output.

## Usage

| You say | What happens |
|---|---|
| "Prep me for an AI application role" | Loads interview-radar, reads the resume and mines real interview reports. |
| "Run InterviewRadar on my resume" | Loads interview-radar and writes the prep package to corpus_cache/prep_package.md. |
| "Anchor questions to my projects" | Loads interview-radar and maps high-frequency questions to resume projects. |
| "Add Xiaohongshu interview notes" | Loads interview-radar and reads MediaCrawler exports when configured. |
| "Show me the evidence for a question" | Loads interview-radar and returns the source link and original snippet. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/KunChen1110/InterviewRadar/main/SKILL.md | head -8
```

After installing, check the SKILL.md is present and run the Python tests to confirm the deterministic scripts work.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| interview-radar | Pass | Warn | Warn |

The single indexed listing was sampled, with 1 Pass, 2 Warn and 0 Fail across the three scanners (Socket and Snyk both Warn).

## Limitations

- Snapshot data, verified 2026-12-29: 100 combined installs across 1 indexed listing; 252 GitHub stars; MIT; last pushed 2026-11-23. Counts drift over time.
- Default text sources need no crawler, but Xiaohongshu requires a one-time MediaCrawler setup with a browser cookie, and deep mode OCR is needed for image-only notes.
- Coverage depends on the target role, public page availability and site anti-scraping; any degradation is stated in the output.
- The project is for personal, non-commercial use; data-fetching compliance is the user's responsibility.
- The source name on skills.sh is lowercase (kunchen1110/interviewradar); the GitHub repository is KunChen1110/InterviewRadar.

## Related

- [Cracked - Interview and Job Hunt Skills Setup](/hermes/skills/catalog/nishant-tiwari24-cracked-setup)
- [The Job Interview Guide - Interview Prep Skills Setup](/hermes/skills/catalog/proyecto26-thejobinterviewguide-setup)
- [Interview Coach - Job Search Coaching Skill Setup](/hermes/skills/catalog/noamseg-interview-coach-skill-setup)
- [Resume Intelligence - Evidence-Backed Resume Builder Setup](/hermes/skills/catalog/rahulbsw-resume-builder-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give the role direction in Chinese for the best seed queries and URL bucketing.
- Run deep mode for Xiaohongshu so image-only notes are OCR'd.
- Verify the output's source links before relying on a question.
- Install in a virtualenv with .venv/bin/python -m pip to avoid a global pip conflict.
- Keep MediaCrawler logged in; it is reused automatically until the cookie expires.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
