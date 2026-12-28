---
title: "Claude Code Academic Workflow - Research Suite Setup"
description: "pedrohcgs/claude-code-my-workflow: 2.2K combined installs across 62 listings; an academic-research template with multi-agent review and quality gates."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pedrohcgs-claude-code-my-workflow-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "academic research", "claude code", "replication"]
---

# Claude Code Academic Workflow - Setup Guide

**Source:** [pedrohcgs/claude-code-my-workflow](https://www.skills.sh/pedrohcgs/claude-code-my-workflow) via skills.sh - 2.2K combined installs across 62 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 1,818 stars, MIT license, `main` branch, last pushed 2026-11-07, skills under `.claude/skills/<skill>/SKILL.md` with `.agents/skills/` wrapper copies for Codex and Antigravity, 372 files.
**Category:** Academic research workflow (papers, lecture slides, R and Stata data analysis, replication packages, teaching)
**Quality Tier:** 🟡 Yellow. 20 of 62 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

pedrohcgs/claude-code-my-workflow is a ready-to-fork Claude Code template for academic work, built by Pedro Sant'Anna (Emory University) and extracted from a PhD course on causal panel data. It covers lecture slides (Beamer and Quarto), research papers, R and Stata data analysis, Monte Carlo simulation studies, replication packages, preregistration, grant proposals and teaching. Codex and Antigravity read the same skills through generated wrappers in `.agents/skills/`.

Every skill is one piece of a goal-first workflow: specialist agents do the work, an eleven-check gate suite (run by `./scripts/backtest.sh`) enforces quality, and a scorer (80 commit, 90 pull request, 95 excellence) decides when work is good enough to ship. Reviews fan out to forked reviewer agents and loop until they stop finding defects.

## Installation

skills.sh lists `npx skills add pedrohcgs/claude-code-my-workflow` as the install command, but the README carries no skills CLI command. The README installs by forking the template instead. Claude Code, git and Python 3 are the minimum; XeLaTeX and Quarto are only needed for the HelloWorld demos.

```bash
# Fork the repository on GitHub, then clone your fork:
git clone https://github.com/YOUR_USERNAME/claude-code-my-workflow.git my-project
cd my-project
./scripts/validate-setup.sh        # reports missing tools with install links
```

Then run `claude` (or open the Claude Code panel in VS Code) and paste the starter prompt from the README; Claude reads the configuration, fills in your project details and enters contractor mode. For Codex or Antigravity, start from `AGENTS.md` instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| validate-bib | 91 | Cross-reference citations in the manuscript against the bibliography. |
| pedagogy-review | 77 | Holistic pedagogical review of a lecture deck: narrative arc, pacing and notation clarity. |
| proofread | 72 | Read-only proofreading pass over lecture .tex or .qmd files for grammar, typos and consistency. |
| create-lecture | 70 | Scaffold a new Beamer lecture deck from source papers with the project preamble wired in. |
| data-analysis | 69 | End-to-end R analysis pipeline from exploration to publication-ready tables and figures. |
| lit-review | 67 | Structured literature search and synthesis with citation extraction and gap identification. |
| compile-latex | 66 | Compile Beamer slides to PDF with XeLaTeX (3 passes plus bibtex). |
| audit-reproducibility | 64 | Cross-check numeric claims in a manuscript against the actual R, Stata or Python outputs. |
| review-r | 61 | Read-only R code review for quality, reproducibility and tidyverse idioms. |
| research-ideation | 59 | Generate research questions, testable hypotheses and empirical strategies from a topic. |
| devils-advocate | 58 | Adversarial 5-7 question challenge to a deck's pedagogical choices, read-only. |
| verify-claims | 57 | Chain-of-Verification fact-check of claims in a draft using a fresh-context verifier. |
| slide-excellence | 57 | Run the slide-review agents in parallel for a combined multi-agent review. |
| visual-audit | 56 | Visual-layout audit of a deck for overflow, fonts, spacing and alignment issues. |
| respond-to-referees | 56 | Generate a structured response-to-referees document from a referee report and revision. |

The remaining 47 indexed listings range from 2 to 55 installs.

## Why This Matters for Hermes Agents

Academic output is easy to ask for and hard to verify: a fabricated citation, a stale figure or a regression that does not reproduce can slip past a single pass. This suite packages the whole loop, from ideation through data analysis, review, fact-checking and packaging, as small task-scoped skills a Hermes agent can chain for a paper, a deck or a replication package.

The verification layers are the draw for builders. `verify-claims` runs Chain-of-Verification in a fresh context so the checker never sees the draft it is checking, and `audit-reproducibility` cross-checks every numeric claim against the script output that produced it. The eleven-gate backtest and the quality scorer turn "good enough" from a feeling into a passing build.

The template is also a worked example of agent orchestration: fanned-out reviewers reduce over a shared finding schema, a judge with a hallucination gate adjudicates, and the loop runs until dry. A Hermes agent can borrow those patterns even outside academia.

## Usage

| You say | What happens |
|---|---|
| "Create a lecture deck on causal inference from these papers" | Loads create-lecture and scaffolds a Beamer deck with the project preamble. |
| "Analyze this CSV and get me summary stats and a regression" | Loads data-analysis and produces a numbered R pipeline with tables and figures. |
| "Verify the citations in my draft" | Loads verify-claims and runs a fresh-context fact-check with severity tiers. |
| "Review this R script before submission" | Loads review-r and returns a read-only code review report. |
| "Build my slides to PDF" | Loads compile-latex and runs XeLaTeX (3 passes plus bibtex). |
| "Write a response to these referee reports" | Loads respond-to-referees and maps each comment to a revision. |

## Verification

Confirm two skill files exist on the `main` branch before forking:

```bash
curl -fsSL https://raw.githubusercontent.com/pedrohcgs/claude-code-my-workflow/main/.claude/skills/data-analysis/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/pedrohcgs/claude-code-my-workflow/main/.claude/skills/audit-reproducibility/SKILL.md | head -8
```

After cloning, run `./scripts/validate-setup.sh` to confirm the toolchain, then read a skill's SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| validate-bib | Pass | Pass | Warn |
| pedagogy-review | Pass | Pass | Pass |
| proofread | Pass | Pass | Pass |
| create-lecture | Pass | Pass | Warn |
| data-analysis | Pass | Pass | Pass |
| lit-review | Pass | Pass | Warn |
| compile-latex | Pass | Pass | Pass |
| audit-reproducibility | Pass | Pass | Pass |
| review-r | Pass | Pass | Pass |
| research-ideation | Pass | Pass | Warn |
| devils-advocate | Pass | Pass | Pass |
| verify-claims | Pass | Pass | Pass |
| slide-excellence | Pass | Pass | Pass |
| visual-audit | Pass | Pass | Pass |
| respond-to-referees | Pass | Pass | Warn |
| interview-me | Pass | Pass | Pass |
| deep-audit | Pass | Pass | Pass |
| context-status | Pass | Pass | Pass |
| qa-quarto | Pass | Pass | Pass |
| extract-tikz | Pass | Pass | Pass |

The sample covers 20 of 62 indexed listings, with 55 Pass, 5 Warn and 0 Fail across the three scanners. The five Warn cells land in validate-bib, create-lecture, lit-review, research-ideation and respond-to-referees (all Snyk). The other 42 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 2,226 combined installs across 62 indexed listings; 1,818 GitHub stars; MIT; last pushed 2026-11-07. Counts drift over time.
- Only 20 of the 62 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The install is fork-the-template, not a single skills CLI command, and running the HelloWorld demos needs XeLaTeX and Quarto on top of the base tools.
- Skills split across `.claude/skills/` and `.agents/skills/`; the `.agents/skills/` copies are wrappers for Codex and Antigravity that do not get Claude Code's deny rules and guard hooks.
- Some skills that manage Claude Code itself stay Claude-only; the list and reasons live in `scripts/sync-agent-skills.py`.

## Related

- [Academic Writing Skills - Evidence-Locked Manuscript Setup](/hermes/skills/catalog/wenyuchiou-academic-writing-skills-setup)
- [Academic Research Skills - Literature to Manuscript Setup](/hermes/skills/catalog/yuanyuanma03-academic-research-skills-setup)
- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)
- [Research Workflow Skills - Academic Research Setup](/hermes/skills/catalog/research-workflow-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Fork the template once and adapt it per project; the skills, rules and gates transfer across papers, decks and analyses.
- Run `./scripts/validate-setup.sh` before your first real task; it reports exactly what is missing.
- Approve the plan, then invoke one skill at a time; the skill runs its own review and verify loop within scope.
- Pair verify-claims and audit-reproducibility before any submission so citations and numbers are checked, not assumed.
- Keep the git history clean: commits still require an explicit /commit, which the pre-commit gate then checks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
