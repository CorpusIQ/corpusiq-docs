---
title: "Auto-Empirical Research Skills - Social Science Setup"
description: "brycewang-stanford/auto-empirical-research-skills: 2.0K combined installs across 96 listings; 1,100+ empirical social-science research skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/brycewang-stanford-auto-empirical-research-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "econometrics", "causal inference", "academic research", "stats"]
---

# Auto-Empirical Research Skills - Setup Guide

**Source:** [brycewang-stanford/auto-empirical-research-skills](https://www.skills.sh/brycewang-stanford/auto-empirical-research-skills) via skills.sh - 2.0K combined installs across 96 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 5,660 stars, NOASSERTION license, `main` branch, last pushed 2026-12-17, skills under numbered collection directories `skills/<NN>-.../` plus `plugins/` for the Python, R and Stata pipeline bundles (4,856 files).
**Category:** Empirical social science / econometrics agent skills
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 44 Pass, 6 Warn, 1 Fail.

Auto-Empirical Research Skills (AERS) is a Stanford REAP x StatsPAI library of agent skills for reproducible empirical social-science research. It packages 1,151 skills across 78 audited collections that cover the full paper pipeline from topic selection through literature review, identification strategy, estimation, robustness checks, tables and figures, writing, peer review and submission. The skills.sh index lists 96 of these listings.

The flagship workflows are backed by numerical benchmarks that recompute answers from raw data and behavioral evals, and the repo's baseline security audit cleared 52 of 52 collections at intake. Installation is agent-native: a Claude Code plugin marketplace for the bundle, or a plain copy of a single skill folder into an agent skills directory.

## Installation

The README's recommended path is the Claude Code plugin marketplace (v2.1 or later):

```bash
claude plugin marketplace add brycewang-stanford/Auto-Empirical-Research-Skills
claude plugin install aer-skills@auto-empirical-research-skills
claude plugin install empirical-analysis-python@auto-empirical-research-skills
claude plugin install empirical-analysis-stata@auto-empirical-research-skills
claude plugin install empirical-analysis-r@auto-empirical-research-skills
```

Or copy a single skill folder into an agent skills directory:

```bash
git clone --recurse-submodules https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills.git
cd Auto-Empirical-Research-Skills
cp -R skills/00.1-Full-empirical-analysis-skill_Python  .claude/skills/
```

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add brycewang-stanford/auto-empirical-research-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| auto-empirical-research-skills | 281 | The AERS flagship plugin: a full top-journal submission workflow (9 skills). |
| causal-inference-mixtape | 77 | DID, IV, RDD and SCM templates from Cunningham's Mixtape (collection 10). |
| Full-empirical-analysis-skill-Stata | 76 | Explicit Stata stack: reghdfe, ivreg2, csdid, sdid, rdrobust (collection 00.2). |
| stata-accounting-research | 74 | Stata code patterns for empirical accounting and finance research. |
| chinese-de-aigc | 73 | Chinese academic de-AIGC rewriting; the bilingual de-AIGC family is collection 48. |
| Full-empirical-analysis-skill | 70 | Explicit Python stack: pandas, statsmodels, linearmodels, pyfixest (collection 00.1). |
| literature-review | 62 | Systematic literature reviews with verified citations across databases. |
| latex-document | 60 | Create and compile LaTeX documents to PDF (collection 08). |
| marginaleffects | 60 | Predictions, slopes and comparisons in R and Python (collection 39). |
| python-econ-computing | 60 | Python quantitative economics computing, DSGE and HANK (collection 20 family). |
| avoid-ai-writing | 57 | Audit, rewrite and re-audit AI writing traces, keeping records (collection 47). |
| Full-empirical-analysis-skill-R | 57 | Explicit R stack: tidyverse, fixest, did, HonestDiD with Quarto (collection 00.3). |
| humanize-chinese | 56 | Detect and rewrite AI-generated Chinese text (collection 49). |
| humanizer_academic | 56 | Remove AI writing traces from medical and academic manuscripts (collection 44). |
| stop-slop | 53 | Three-layer AI-trace detection and rewriting (collection 46). |
| deslop | 53 | Remove AI writing traces with a five-dimension score (collection 45). |

The remaining 80 indexed listings range from 2 to 51 installs.

## Why This Matters for Hermes Agents

Empirical research is a long pipeline where a single weak step, a bad instrument or a fragile robustness check, sinks the whole paper. AERS gives a Hermes agent a staged, composable toolset for that pipeline, and its flagship workflows write every stage's output to disk so a researcher can intervene and resume without losing work.

The causal-inference coverage is the standout. Did, RD, IV, SCM and matching are all represented, with three explicit language stacks (Python, Stata, R) so an agent can run in whichever runtime a lab already uses. The StatsPAI engine behind the flagship workflow exposes a Python DSL where a single call runs the estimator, records a research protocol and leaves an auditable trail.

The de-AIGC and humanizer listings address a practical gap: an agent that writes an academic draft also needs to strip AI writing patterns and verify citations and figures before submission. AERS bundles that stage with the analysis stages rather than leaving it as a separate tool.

## Usage

| You say | What happens |
|---|---|
| "Run a Callaway-Sant'Anna event study on this panel" | The StatsPAI flagship workflow estimates the CS-DID and produces journal-level tables. |
| "Write a systematic literature review on this topic" | literature-review searches PubMed, arXiv, bioRxiv and Semantic Scholar and emits a formatted review with citations. |
| "Check my Stata panel regression for robustness" | The Stata pipeline runs reghdfe and csdid with robustness checks. |
| "Strip the AI writing traces from my Chinese draft" | The de-AIGC family flags 28 Chinese AI writing patterns and rewrites the text. |
| "Compile my paper into a PDF" | latex-document builds the LaTeX document to a PDF. |
| "Give me a reviewer-style critique of this manuscript" | The peer-review and proofreading listings surface likely reviewer objections. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/brycewang-stanford/auto-empirical-research-skills/main/skills/10-Jill0099-causal-inference-mixtape/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/brycewang-stanford/auto-empirical-research-skills/main/skills/00-Full-empirical-analysis-skill_StatsPAI/SKILL.md | head -12
```

After a plugin install, confirm the plugin is registered in Claude Code with `claude plugin list`, or confirm the copied folder sits directly in `.claude/skills/` and contains its SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| auto-empirical-research-skills | not parsed | not parsed | not parsed |
| causal-inference-mixtape | Pass | Pass | Pass |
| Full-empirical-analysis-skill-Stata | Pass | Pass | Pass |
| stata-accounting-research | Pass | Pass | Pass |
| chinese-de-aigc | Pass | Pass | Warn |
| Full-empirical-analysis-skill | Pass | Pass | Pass |
| literature-review | Pass | Pass | Warn |
| latex-document | Warn | Pass | Warn |
| marginaleffects | Pass | Pass | Pass |
| python-econ-computing | Pass | Pass | Pass |
| avoid-ai-writing | Pass | Pass | Pass |
| Full-empirical-analysis-skill-R | Pass | Pass | Warn |
| humanize-chinese | Pass | Pass | Pass |
| humanizer_academic | not parsed | not parsed | not parsed |
| stop-slop | Pass | Pass | Pass |
| deslop | Pass | Pass | Pass |
| StatsPAI_skill | not parsed | not parsed | not parsed |
| anti-hallucination | Pass | Pass | Pass |
| ml-paper-writing | Pass | Pass | Warn |
| causal-inference | Fail | Pass | Pass |

The sample covers 20 of 96 indexed listings: 44 Pass, 6 Warn and 1 Fail across three scanners. Three listings (auto-empirical-research-skills, humanizer_academic, StatsPAI_skill) return not parsed on all three scanners, and causal-inference carries the single Fail on the Gen Agent Trust Hub. Re-check the skills.sh pages for the not-parsed listings before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,953 combined installs across 96 indexed listings; 5,660 GitHub stars; NOASSERTION license; last pushed 2026-12-17. Counts drift over time.
- The GitHub license field reads NOASSERTION while the README states CC BY-SA 4.0 for the project, with each community collection retaining its own license; consult docs/LICENSE_AUDIT.md for the per-collection audit.
- Several indexed listings (for example chinese-de-aigc and python-econ-computing) carry install counts but have no matching SKILL.md in the current numbered collection tree; their Use For cells draw on the README collection table.
- The README is written primarily in Chinese with English, Traditional Chinese, Japanese and Korean translations; install instructions are bilingual but the collection catalog is densest in Chinese.
- Three of 20 sampled listings return not parsed on every skills.sh scanner, so the security picture is incomplete for the bundle itself.

## Related

- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [Research-Claw Research Plugins - Academic Skills Setup Guide](/hermes/skills/catalog/wentorai-research-plugins-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the agent choose the scope: directory, project or global install maps to `.claude/skills/` in different locations, and the README's INSTALL.md spells out each.
- Prefer the plugin marketplace path for the flagship bundle so upgrades arrive without re-cloning.
- For a single method, copy just that skill folder into `.claude/skills/` instead of installing all 78 collections.
- Run `make check` in the repo before contributing so catalog, link and benchmark checks pass locally.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
