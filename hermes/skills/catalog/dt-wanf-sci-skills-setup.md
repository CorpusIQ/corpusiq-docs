---
title: "SCI-Skills - Research Paper Workflow Setup"
description: "dt-wanf/sci-skills: 0.4K combined installs across 15 listings; a stage-gated research paper coordinator with 13 expert skills for academic writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dt-wanf-sci-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "research", "academic writing", "papers"]
---

# SCI-Skills - Setup Guide

**Source:** [dt-wanf/sci-skills](https://www.skills.sh/dt-wanf/sci-skills) via skills.sh - 0.4K combined installs across 15 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 273 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-21, one coordinator plus 13 expert skills under `skills/` (each with SKILL.md, schemas, scripts and references), 484 files.
**Category:** Academic research paper workflow (stage-gated coordination with 13 expert skills across five paper routes)
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 38 Pass, 7 Warn, 0 Fail.

dt-wanf/sci-skills (SCI-Skills 3.0.2) is a Chinese-language, stage-gated research paper collaboration suite. One coordinator skill (`sci-skills`) pairs with 13 independently runnable expert skills to cover five paper routes (empirical, interpretive, method-application, theoretical and review) across 35 stages. Rather than assembling a plausible-looking paper in one pass, the coordinator diagnoses the user's actual stage, completes that stage, checks evidence and quality, then advances.

The suite runs with zero third-party API by default, so it needs no API key and routes anything that requires a database, webpage, software or submission system into copyable side-chat prompts. Evidence and academic integrity are explicit constraints: no fabricated data, statistics, figures, journal metrics or submission status. Two Chinese nickname trigger words start a project; users can also just describe their current situation.

## Installation

The README documents a zip-based install and carries no `npx skills add` line; the skills.sh listing command is `npx skills add dt-wanf/sci-skills`:

1. Download the release zip and hand it to the agent (Codex, Claude, WorkBuddy or similar).
2. Ask it to install the skill into the current project without affecting other projects.

After installing, start a new conversation and send either of the two Chinese nickname trigger words, or describe the current state of the paper (for example, a research direction with no topic yet, or a finished draft that needs a pre-submission review).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sci-skills | 33 | The stage-gated coordinator that diagnoses the paper's stage and dispatches expert skills across five routes. |
| sci-skills-journal-recommendation | 31 | Assess a paper's quality, then recommend stretch, target and safe journal tiers from verified scope fit. |
| sci-skills-paper-deep-reading | 30 | Deep-read one paper or a bounded set, reconstruct methods and trace experiment-to-claim evidence chains. |
| sci-skills-literature-search | 30 | Design reproducible literature searches, verify citations, screen and deduplicate, and export bibliographies. |
| sci-skills-scientific-figures | 29 | Plan, create, adapt and audit manuscript figures from real data with a readiness gate. |
| sci-skills-reviewer-response | 29 | Break down reviewer comments and draft point-by-point response letters and change maps. |
| sci-skills-presubmission-review | 29 | Run a mock peer review and submission-readiness check before submitting. |
| sci-skills-paper-presentation | 29 | Build slide plans, speaker notes and decks for journal clubs, defenses and conference talks. |
| sci-skills-manuscript-writing | 29 | Plan and draft manuscript sections from verified evidence, marking missing evidence. |
| sci-skills-data-availability | 29 | Draft data and code availability statements, inventories and reproducibility packages. |
| sci-skills-academic-polishing | 29 | Polish Chinese or English academic prose, translate and keep terminology consistent. |
| sci-skills-web-data-acquisition | 28 | Plan lawful data collection when existing evidence is verified as absent or insufficient. |
| sci-skills-statistical-reporting | 28 | Check study design and run local Python or R statistics with real data, code and verified output. |
| sci-skills-aigc-authorial-rewriting | 28 | Audit formulaic prose and rewrite around the author's real decisions, evidence and reasoning. |
| sci-skill | 4 | A listing name with no counterpart in the repository tree; the suite documents sci-skills and its experts. |

No indexed listings fall below the table cutoff; all 15 appear above.

## Why This Matters for Hermes Agents

Long research workflows are where a generic agent drifts: it starts writing before the evidence is in, invents a citation to fill a gap, or renders a figure from imagined data. This suite is built to prevent exactly that, by staging the work so each step is completed and evidence-checked before the next one starts. A Hermes agent gets a router that asks where the paper actually is and a set of experts that each own one bounded job.

The zero-API design lowers the barrier for builders who want an on-premise, no-credential research assistant, and the evidence-first rules map cleanly onto agent guardrails: never invent results, citations, statistics or novelty, and never render a figure without real data, declared transforms, executable source and verified execution. The manual side-chat prompts also give the agent a clean handoff path for steps that need a human at a database or submission system.

## Usage

| You say | What happens |
|---|---|
| "I have a research direction but no topic yet" | The coordinator routes you to topic selection and starts the empirical or review route. |
| "I have data, code and partial results; what stage am I in?" | The coordinator diagnoses the current stage and dispatches the matching experts. |
| "Search and verify literature on my topic" | Loads sci-skills-literature-search and designs a reproducible search with citation checks. |
| "Review my draft before submission" | Loads sci-skills-presubmission-review, then sci-skills-journal-recommendation for journal tiers. |
| "Make the figures for my results" | Loads sci-skills-scientific-figures and plans figures from real data before any render. |
| "Polish my abstract to English" | Loads sci-skills-academic-polishing and rewrites with terminology consistency. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dt-wanf/sci-skills/main/skills/sci-skills/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dt-wanf/sci-skills/main/skills/sci-skills-academic-polishing/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording. The repository also ships `skills/sci-skills/scripts/validate_skill.py` for checking the suite.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sci-skills | Pass | Pass | Warn |
| sci-skills-journal-recommendation | Pass | Pass | Warn |
| sci-skills-paper-deep-reading | Pass | Pass | Warn |
| sci-skills-literature-search | Pass | Pass | Warn |
| sci-skills-scientific-figures | Pass | Pass | Pass |
| sci-skills-reviewer-response | Pass | Pass | Pass |
| sci-skills-presubmission-review | Pass | Pass | Pass |
| sci-skills-paper-presentation | Pass | Pass | Pass |
| sci-skills-manuscript-writing | Pass | Pass | Pass |
| sci-skills-data-availability | Pass | Pass | Warn |
| sci-skills-academic-polishing | Pass | Pass | Pass |
| sci-skills-web-data-acquisition | Pass | Pass | Warn |
| sci-skills-statistical-reporting | Pass | Pass | Pass |
| sci-skills-aigc-authorial-rewriting | Pass | Pass | Warn |
| sci-skill | Pass | Pass | Pass |

The sample covers all 15 indexed listings, with 38 Pass, 7 Warn and 0 Fail across the three scanners. Every Warn cell is in Snyk; Gen Agent Trust Hub and Socket return Pass for the whole suite.

## Limitations

- Snapshot data, verified 2026-12-30: 415 combined installs across 15 indexed listings; 273 GitHub stars; Apache-2.0; last pushed 2026-11-21. Counts drift over time.
- The README and skill descriptions are written in Chinese; this guide summarizes them in English.
- The sci-skill listing (4 installs) has no counterpart in the repository tree, which documents only sci-skills and its 13 experts.
- Install instructions are zip-based (download and hand to the agent); the README carries no npx skills add line.
- Zero third-party API by default, so tasks needing databases or submission systems route to manual side-chat prompts.

## Related

- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)
- [Nature Paper Skills - Manuscript Workflow Setup](/hermes/skills/catalog/boom5426-nature-paper-skills-setup)
- [CCFA Skills - Academic Paper and Research Suite](/hermes/skills/catalog/ccfa-skills-setup)
- [Claude Scientific Skills - AI Research Suite Setup](/hermes/skills/catalog/thegovind-claude-scientific-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Describe your current stage in plain words and let the coordinator route you; do not pick an expert skill yourself.
- Approve a figure plan before any render, since the figures skill never renders result pixels without real data.
- Keep database, webpage and submission steps in the copyable side-chat prompts the suite provides.
- Treat every journal metric as a fact to verify against official pages before using it in the paper.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
