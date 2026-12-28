---
title: "Chinese Thesis Workbench - Undergraduate Thesis Skill Setup"
description: "zyhsechub/chinese-thesis-workbench-skill: 0.4K combined installs across 1 listing; a workbench turning source, data and literature into a thesis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zyhsechub-chinese-thesis-workbench-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "academic writing", "docx", "chinese", "thesis"]
---

# Chinese Thesis Workbench - Setup Guide

**Source:** [zyhsechub/chinese-thesis-workbench-skill](https://www.skills.sh/zyhsechub/chinese-thesis-workbench-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 634 stars, MIT license, `main` branch, last pushed 2026-05-07, a single root-level SKILL.md with references, scripts and assets alongside, 73 files.
**Category:** Chinese undergraduate thesis writing and DOCX delivery workbench.
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

chinese-thesis-workbench is a Chinese-language skill that turns a student's project source code, database, screenshots and literature into a traceable, revisable and reviewable undergraduate thesis, following the school template and sample style. It is not a one-click paper generator: it breaks the thesis into reviewable steps from material intake through evidence building, outline confirmation, chapter writing and DOCX delivery.

The workbench offers four DOCX delivery paths: default style generation, sample-style approximation, school-template fill (the recommended path for strict-format schools) and editing an existing draft. It ships Python scripts for DOCX analysis and generation, Mermaid and draw.io diagram support, and Playwright screenshots.

## Installation

Install Python dependencies, initialize the workspace, then load the skill in Claude Code:

```bash
pip install -r requirements.txt
python scripts/workspace/init_thesis_workspace.py <your-thesis-project-dir>
```

The GitHub README carries no `npx skills add` line; `npx skills add zyhsechub/chinese-thesis-workbench-skill` is the skills.sh listing command. For screenshots, install the Node dependencies with `npm install && npm run install:browsers`. The M3 template-fill path first runs `python scripts/docx/analyze_docx.py` on the school template, then `apply_textual_edits.py --from-template`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chinese-thesis-workbench | 358 | A Chinese undergraduate thesis workbench that collects materials, builds evidence, controls chapter word counts and delivers DOCX via four paths. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Undergraduate theses in China must match a school's template and sample style, which is a formatting problem generic document tools do not solve. This skill encodes the workflow - material intake, evidence building, literature governance, chapter word budgets and DOCX delivery - as a repeatable pipeline a Hermes agent can drive.

The M3 path is the key differentiator: it copies the school template's OOXML and only swaps placeholder text, so styles, headers, footers and section breaks survive intact. That is the difference between a thesis a reviewer accepts and one that needs manual re-formatting.

Because the workflow is standards-and-evidence driven, it resists the empty prose that AIGC-style governance flags; every claim traces to extracted project evidence or a verified reference.

## Usage

| You say | What happens |
|---|---|
| "Turn my project into a thesis" | Runs the intake workflow, classifies materials, then proposes a delivery path. |
| "Match my school's template exactly" | Uses the M3 path to fill the template copy and reports replaced placeholders. |
| "Generate the DOCX" | Runs the DOCX scripts to produce the thesis and attachment documents. |
| "Check chapter word counts" | Loads the word-count review and compresses chapters over budget. |
| "Revise after my advisor's comments" | Extracts the Word comments and applies the edits without losing formatting. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zyhsechub/chinese-thesis-workbench-skill/main/SKILL.md | head -20
```

After installing, validate the templates with the workspace check: `python scripts/workspace/check_thesis_workspace.py assets/thesis-ai-standard`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chinese-thesis-workbench | Pass | Pass | Warn |

The single indexed listing carries 2 Pass and 1 Warn across the three scanners: Gen Agent Trust Hub and Socket pass, while Snyk flags a warning. Review the Python and Node dependencies before running the scripts on sensitive thesis data.

## Limitations

- Snapshot data, verified 2026-12-28: 358 combined installs across 1 indexed listing; 634 GitHub stars; MIT; last pushed 2026-05-07. Counts drift over time.
- The skill and its documentation are in Chinese; an agent working in English needs to translate the workflow guidance.
- It is a workflow for real projects, not a generator: it refuses to fabricate a thesis from no source data.
- The repository has not been pushed since 2026-05-07, so it may lag current dependency versions.
- Screenshots require Node.js and Playwright; the core DOCX pipeline needs only Python.

## Related

- [Thesis Docx - Academic Word Formatting Skill Setup](/hermes/skills/catalog/the-shy123456-thesis-docx-setup)
- [Academic Writing Skills - Evidence-Locked Manuscript Setup](/hermes/skills/catalog/wenyuchiou-academic-writing-skills-setup)
- [Academic Writing Refiner - CS Paper Polish Setup](/hermes/skills/catalog/zihan-zhu-academic-writing-refiner-setup)
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Choose the delivery path at intake and record it in user-decisions.md; M3 is the recommended path for strict-format schools.
- Analyze the school template with analyze_docx.py before attempting the M3 fill.
- Keep the sample count at three or more so style extraction reaches high confidence in M2.
- Run compileall and the unittest suite before treating a checkout as ready.
- When material is scarce, let the material-gap handoff offer web search and brainstorming rather than blocking.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
