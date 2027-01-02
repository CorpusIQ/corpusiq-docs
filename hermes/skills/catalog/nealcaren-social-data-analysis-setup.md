---
title: "Social Data Analysis - Sociology Research Skills Setup"
description: "nealcaren/social-data-analysis: 1.1K combined installs across 24 listings; Claude Code plugins for quantitative and qualitative sociological research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nealcaren-social-data-analysis-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "sociology", "quantitative analysis", "qualitative research"]
---

# Social Data Analysis - Setup Guide

**Source:** [nealcaren/social-data-analysis](https://www.skills.sh/nealcaren/social-data-analysis) via skills.sh - 1.1K combined installs across 24 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 106 stars, MIT license, `main` branch, last pushed 2026-10-16, one plugin per `plugins/<name>/skills/<name>/SKILL.md` with `phases/` and `techniques/` subfolders, 193 files.
**Category:** Sociological research methods (quantitative Stata/R, qualitative interviews, text analysis, literature)
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

nealcaren/social-data-analysis is a Claude Code plugin marketplace for collecting and analyzing data in sociology and related social sciences. Its skills guide researchers through systematic, publication-ready workflows, each with mandatory pauses between phases for user review. The marketplace is described as covering data collection and analysis only, and the README explicitly states it does not include manuscript drafting or editing skills.

skills.sh indexes 24 listings, but the current public tree holds 16 plugins. Eight writing skills (lecture-designer, interview-writeup, lit-writeup, revision-coordinator, methods-writer, case-justification, genre-skill-builder and interview-bookends) were moved to a `private/` directory in a commit on 2026-08-29 and no longer appear in the public tree.

## Installation

The README documents a Claude Code plugin marketplace install; it carries no `npx skills add` command, so the skills.sh listing command is `npx skills add nealcaren/social-data-analysis`.

```text
/plugin marketplace add nealcaren/social-data-analysis
/plugin install r-analyst@social-data-analysis
/plugin install stata-analyst@social-data-analysis
/plugin install interview-analyst@social-data-analysis
```

Each plugin provides one focused skill. Install only the plugins you need; the full list covers r-analyst, stata-analyst, interview-analyst, abductive-analyst, text-analyst, prompt-optimizer, dag-development, lit-search, lit-synthesis, reading-agent, zotero-rag, verifier, bibliography-builder, peer-reviewer, project-scaffold and research-coordinator.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| interview-analyst | 152 | Code, interpret and synthesize interview data with quality checkpoints. |
| stata-analyst | 119 | Phased Stata workflows for DiD, IV, matching and panel methods. |
| r-analyst | 87 | Phased R workflows for publication-ready quantitative analysis. |
| lecture-designer | 80 | Turn textbook chapters into evidence-based lectures with Google Slides; not in the current public tree. |
| text-analyst | 78 | Topic models, sentiment and classification in R or Python with validation. |
| lit-synthesis | 61 | Map theories, themes and debates across a corpus of papers. |
| lit-search | 56 | Build systematic literature databases via OpenAlex. |
| dag-development | 56 | Develop causal DAGs and render figures in Mermaid, R or Python. |
| peer-reviewer | 52 | Simulate peer review from reviewer personas built from your references. |
| interview-writeup | 52 | Draft methods and findings sections for interview research; not in the current public tree. |
| abductive-analyst | 52 | Abductive analysis (Timmermans & Tavory) for theory-generating qualitative research. |
| lit-writeup | 45 | Draft publication-ready Theory sections for sociology research; not in the current public tree. |
| revision-coordinator | 37 | Route manuscript feedback to specialized writing skills; not in the current public tree. |
| methods-writer | 36 | Draft publication-ready Methods sections for interview-based articles; not in the current public tree. |
| case-justification | 36 | Draft case justification sections for interview-based articles; not in the current public tree. |
| genre-skill-builder | 34 | Generate genre-analysis-based writing skills from an article corpus; not in the current public tree. |

The remaining 8 indexed listings range from 8 to 33 installs.

## Why This Matters for Hermes Agents

This is a rigorous, phase-gated research workflow system rather than a loose pile of prompts. Every skill breaks a method into explicit phases with mandatory pauses for user review, so an agent cannot silently run from data to a publication-ready table. For a Hermes agent doing academic or policy research, that structure is the real asset: identification before estimation, pre-specified models, robustness checks and publication checklists.

The quantitative skills (r-analyst, stata-analyst) encode the econometric discipline that generic "run a regression" prompts skip, including multiple imputation, survey weighting and nonlinear model interpretation. The qualitative and literature skills do the same for interview coding and systematic review.

The tradeoff is scope and drift: the README covers analysis, not writing, and eight writing skills are indexed but no longer in the public tree. Treat those as historical and rely on the current plugin set for analysis.

## Usage

| You say | What happens |
|---|---|
| "Code and interpret my interview transcripts" | Loads interview-analyst and walks through coding, interpretation and synthesis. |
| "Run a difference-in-differences in Stata" | Loads stata-analyst and runs the phased quantitative workflow. |
| "Build me a literature database from OpenAlex" | Loads lit-search and drives search, screening and snowballing. |
| "Simulate peer review of my paper" | Loads peer-reviewer and builds reviewer personas from your references. |
| "Draw the causal DAG for my question" | Loads dag-development and renders the figure in Mermaid, R or Python. |
| "Check my quotes against the transcripts" | Loads verifier and confirms claims and quotes are present in the sources. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nealcaren/social-data-analysis/main/plugins/r-analyst/skills/r-analyst/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/nealcaren/social-data-analysis/main/plugins/interview-analyst/skills/interview-analyst/SKILL.md | head -8
```

After installing, confirm the plugin appears in the agent's skill list and read its SKILL.md frontmatter for trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| interview-analyst | Pass | Pass | Pass |
| stata-analyst | Pass | Pass | Pass |
| r-analyst | Pass | Pass | Pass |
| lecture-designer | Fail | Pass | Warn |
| text-analyst | Pass | Pass | Warn |
| lit-synthesis | Pass | Pass | Warn |
| lit-search | Pass | Pass | Warn |
| dag-development | Pass | Pass | Pass |
| peer-reviewer | Pass | Pass | Pass |
| interview-writeup | Pass | Pass | Pass |
| abductive-analyst | Pass | Pass | Pass |
| lit-writeup | Pass | Pass | Pass |
| revision-coordinator | Pass | Pass | Pass |
| methods-writer | Pass | Pass | Pass |
| case-justification | Pass | Pass | Pass |
| genre-skill-builder | Pass | Pass | Warn |
| interview-bookends | Pass | Pass | Pass |
| verifier | Pass | Pass | Pass |
| reading-agent | Pass | Pass | Warn |
| bibliography-builder | Pass | Pass | Pass |

The sample covers 20 of 24 indexed listings, with 53 Pass, 6 Warn and 1 Fail across the three scanners. The single Fail cell lands in lecture-designer (Gen Agent Trust Hub), which is also one of the skills no longer in the public tree. The other 4 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-01: 1,135 combined installs across 24 indexed listings; 106 GitHub stars; MIT; last pushed 2026-10-16. Counts drift over time.
- Eight indexed listings (lecture-designer, interview-writeup, lit-writeup, revision-coordinator, methods-writer, case-justification, genre-skill-builder and interview-bookends) were moved to a `private/` directory on 2026-08-29 and no longer appear in the public tree.
- The README scopes the marketplace to data collection and analysis and excludes manuscript drafting and editing skills, so those eight writing listings are out of scope.
- The quantitative skills need R or Stata installed, and the text-analyst skill needs R and/or Python.
- Each skill pauses between phases for user review, so they are slower than a single-shot prompt but harder to run off the rails.

## Related

- [Neuromechanist Research Skills - Academic Research Setup](/hermes/skills/catalog/neuromechanist-research-skills-setup)
- [Research Units Pipeline Skills - Evidence-First Setup](/hermes/skills/catalog/willoscar-research-units-pipeline-skills-setup)
- [Dangeles Claude Skills - Research Pipeline Setup](/hermes/skills/catalog/dangeles-claude-setup)
- [Yao Open Skills - Decision and Research Skills Setup](/hermes/skills/catalog/yaojingang-yao-open-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugins you need; each plugin is one skill, and the full set is a long list.
- Expect the mandatory phase pauses: each phase ends with a user review checkpoint, so plan a back-and-forth rather than a single call.
- Install R or Stata before the quantitative skills, and have transcripts on hand before interview-analyst.
- Treat the eight writing listings as historical; for drafting, use the current analysis plugins and your own writing step.
- Use verifier as a final gate before submission to confirm quotes and claims match the source material.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
