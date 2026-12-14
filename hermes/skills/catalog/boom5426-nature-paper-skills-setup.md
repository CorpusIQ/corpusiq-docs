---
title: "Nature Paper Skills - Manuscript Workflow Setup"
description: "Setup guide for boom5426/nature-paper-skills: 2.5K combined installs across 28 indexed listings; journal manuscript, figure and rebuttal workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/boom5426-nature-paper-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "academic writing", "scientific manuscript", "journal submission"]
---

# Nature Paper Skills - Setup Guide

**Source:** [boom5426/nature-paper-skills](https://www.skills.sh/boom5426/nature-paper-skills) via skills.sh - 2.5K combined installs across 28 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 728 stars, MIT license, `main` branch, last pushed 2026-11-22. Skills live under `skills/` in `core/`, `research/`, `optional/`, `figure/`, `review/` and `venue/` subdirectories, each with its own `SKILL.md`.

**Category:** Academic publishing (journal manuscripts, figures, rebuttals)

**Quality Tier:** 🟡 Yellow. 20 of 28 sampled skills, 3 scanners each: 52 Pass, 8 Warn, 0 Fail.

boom5426/nature-paper-skills is an AI-powered scientific writing workflow: agent skills for drafting, revising, auditing and resubmitting Nature-style journal manuscripts. The 28 indexed listings cover the full pipeline, from paper bootstrap and figure planning through scientific writing, citation verification, submission audit and reviewer rebuttal, plus venue routing for the Nature Portfolio journals.

Each skill declares when to trigger, so an agent applies the right check at the right stage instead of a one-size-fits-all rewrite. The workflow keeps argument and evidence ahead of sentence polish, and it ships for Codex and Claude Code with an installer that also supports ChatGPT Work distribution.

## Installation

Copy this instruction into Codex or Claude Code to install the full 27-skill profile:

```text
Read and follow https://github.com/Boom5426/Nature-Paper-Skills/blob/main/INSTALL.md to install all 27 Nature Paper Skills for this environment, using the all profile, and verify the result.
If the page cannot be read, use an available GitHub tool or git clone to retrieve the main branch and read INSTALL.md from the repository root; do not substitute search snippets for the file.
```

The installer defaults to the 19-skill recommended stack (structure, prose, references, submission and rebuttal). Select `--set all` for the full 27-skill profile, or add `--set recommended --figure` for figure production on top of the recommended stack. Local installation needs Bash and Python 3.9+; remote source retrieval also needs curl and tar.

After installing, refresh or reopen the agent and invoke `paper-workflow` (or `/paper-workflow` in Claude Code).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| academic-presentations | 144 | Create academic slide decks and optional demo videos from research papers. |
| paper-workflow | 140 | Route general manuscript requests and choose the writing or checking steps. |
| figure-planner | 140 | Design or audit manuscript figures; one main claim per figure and panel roles. |
| submission-audit | 135 | Preflight a near-submission manuscript for claim support and venue-facing risks. |
| manuscript-optimizer | 128 | Audit or restructure a manuscript for claim hierarchy and section logic. |
| scientific-writing | 127 | Write or revise manuscripts, abstracts, figures and references for submission. |
| citation-verifier | 123 | Check citations, bibliography hygiene, DOI completeness and BibTeX consistency. |
| nature-portfolio-playbook | 120 | Choose among Nature journals and check venue fit for a life-science manuscript. |
| reference-audit-guide | 117 | Verify cited references exist and match metadata via CrossRef and PubMed. |
| rebuttal-response | 117 | Draft or audit peer-review response letters and point-by-point rebuttals. |
| academic-researcher | 116 | Conduct literature reviews, summarize papers and identify research gaps. |
| paper-bootstrap | 106 | Start a new manuscript project with a standard structure and venue defaults. |
| paper-reviewer | 105 | Write a referee report and inventory every ask in reviewer comments. |
| results-section-revision | 102 | Revise a Results section whose flow and paragraph openings feel abrupt. |
| results-analysis | 101 | Analyze experimental results and generate paper-ready text, figures and tables. |
| paper-analyzer | 96 | Analyze a single paper into structured notes on claims, methods and figures. |

The remaining 12 indexed listings range from 1 to 91 installs.

## Why This Matters for Hermes Agents

This suite turns manuscript drafting into a claim-driven workflow a Hermes agent can execute stage by stage. Instead of polishing sentences against a blank check, paper-workflow routes a request to the right specialist, figure-planner binds each figure to one main claim, and citation-verifier plus reference-audit-guide keep the bibliography honest against live sources. That matters most for agents, which otherwise draft fluent but unsupported prose: the workflow's evidence-bound edits preserve measured values, confidence intervals and figure references, and claim-source-verification checks that a cited source actually supports the sentence citing it. The venue playbook scopes the work to Nature Portfolio expectations, and the rebuttal skills map every reviewer sub-question to an explicit answer. Together they give an agent a defensible end-to-end path from first draft to resubmission.

## Usage

| You say | What happens |
|---|---|
| "Improve my whole manuscript" | paper-workflow routes the request and applies the right revision steps for the article type and scope. |
| "Check my citations before I submit" | citation-verifier audits DOI and PMID completeness and BibTeX consistency. |
| "Plan the figures for my paper" | figure-planner assigns one main claim per figure and aligns panels and legends with the text. |
| "Draft a response to reviewer 2" | rebuttal-response builds a point-by-point reply that reuses the reviewer's terms and maps every sub-question. |
| "Audit the manuscript before submission" | submission-audit runs a preflight check on claim support, figure-panel coverage and legend sync. |
| "Turn my paper into a talk" | academic-presentations generates a slide deck and an optional demo video. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls skills/core/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/boom5426/nature-paper-skills/main/skills/core/anti-defensive-writing/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| academic-presentations | Pass | Pass | Warn |
| paper-workflow | Pass | Pass | Warn |
| figure-planner | Pass | Pass | Pass |
| submission-audit | Pass | Pass | Pass |
| manuscript-optimizer | Pass | Pass | Pass |
| scientific-writing | Pass | Warn | Pass |
| citation-verifier | Pass | Pass | Pass |
| nature-portfolio-playbook | Pass | Pass | Warn |
| reference-audit-guide | Pass | Pass | Warn |
| rebuttal-response | Pass | Pass | Pass |
| academic-researcher | Pass | Pass | Pass |
| paper-bootstrap | Pass | Pass | Pass |
| paper-reviewer | Pass | Pass | Pass |
| results-section-revision | Pass | Pass | Pass |
| results-analysis | Warn | Pass | Pass |
| paper-analyzer | Pass | Pass | Warn |
| conference-paper-writing | Pass | Pass | Warn |
| data-availability | Pass | Pass | Pass |
| claim-source-verification | Pass | Pass | Pass |
| scientific-prose-style | Pass | Pass | Pass |

The sample covers 20 of the 28 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 2,544 combined installs across 28 indexed listings; 728 GitHub stars; MIT; last pushed 2026-11-22. Counts drift over time.
- Installs are concentrated in the top skills; the remaining 12 indexed listings range from 1 to 91 installs.
- The skills ship instructions and helper scripts, not the external editors, runtimes, source access or experiments a full submission needs; a Word editor, PDF renderer, LaTeX install and browsing access stay out of scope.
- The workflow is written for Nature-style journal articles in life sciences, computational biology and methods; for a named ML conference, conference-paper-writing applies instead.
- Eight sampled skills carry a single Warn verdict from Socket or Snyk; the other eight indexed listings are not covered by the security sample.

## Related

- [Academic Writing Skills - Paper Workflow](/hermes/skills/catalog/academic-writing-skills-setup)
- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)
- [HKUSTDial Supervisor Skills - Setup Guide](/hermes/skills/catalog/hkustdial-supervisor-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with paper-workflow for whole-manuscript requests; it routes to the right specialist and names only the sections in scope.
- Run citation-verifier offline before reference-audit-guide's live-source checks; use claim-source-verification when a cited source must support a specific sentence.
- For reviewer replies, reuse the reviewer's exact terms and map every sub-question to an explicit answer with rebuttal-response.
- Try the self-contained first-run example before working with a private manuscript.
- For an ML conference target, prefer conference-paper-writing over the Nature-style workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
