---
title: "Open Medical Skills - Physician-Reviewed Medical AI Skills"
description: "open-medica/open-medical-skills: 2.0K combined installs. Physician-reviewed medical AI skills and plugins for clinical decision support."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/open-medical-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "healthcare", "medical", "clinical"]
---

# Open Medical Skills - Setup Guide

**Source:** [open-medica/open-medical-skills](https://www.skills.sh/open-medica/open-medical-skills) via skills.sh - 2.0K combined installs across 49 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [Open-Medica/open-medical-skills](https://github.com/Open-Medica/open-medical-skills) - 37 stars, MIT license, branch main, last pushed 2026-09-15; skills live under `skills/<name>/SKILL.md` with a matching `content/skills/<name>.yaml` definition, five plugins under `plugins/`, and a `cli/` tool.

**Category:** Healthcare - physician-reviewed medical AI skills and plugins for clinical decision support

**Quality Tier:** 🟡 Yellow - MIT license and physician review, but four of the 20 sampled listings carry a Warn cell on Snyk (pubmed-literature-search, clinical-trials-search, evidence-synthesis-ai, medical-paper-humanizer); no Fails across the sample.

Open Medical Skills (OMS) is a curated marketplace of physician-reviewed medical AI skills and plugins, compiled and maintained by physicians for the healthcare industry. Every skill is a standalone SKILL.md that works with Claude Code, Cursor, Codex, Windsurf and GitHub Copilot, and the catalog is organized across 14 clinical categories, from Diagnosis and Treatment through Pharmacy, Nursing, Pediatrics, Mental Health, Public Health, Surgery, Research, Education and Administrative work. Each listing carries a safety classification (Safe, Caution or Restricted) and an evidence-level rating, and the README positions the suite as educational and clinical decision support rather than a replacement for professional judgment.

The skills.sh index lists 49 of these skills at 1,970 combined installs. The install counts sit in a narrow, flat band between 30 and 95, so no single skill dominates; the spread reflects the breadth of the catalog rather than a few breakout titles. Alongside the skills, the repository ships five plugins (full-featured integrations such as a Healthcare MCP server and an OpenEMR integration) and an OMS command-line tool for browsing and installing skills from the terminal.

## Installation

Install any skill with a single command, replacing `<skill-name>` with the skill you want:

```bash
npx skills add Open-Medica/open-medical-skills --skill <skill-name>
```

Agent-specific installs target the matching directory with the `-a` flag:

```bash
# Claude Code
npx skills add Open-Medica/open-medical-skills --skill <skill-name> -a claude-code

# Cursor
npx skills add Open-Medica/open-medical-skills --skill <skill-name> -a cursor

# Codex
npx skills add Open-Medica/open-medical-skills --skill <skill-name> -a codex

# Windsurf
npx skills add Open-Medica/open-medical-skills --skill <skill-name> -a windsurf

# GitHub Copilot
npx skills add Open-Medica/open-medical-skills --skill <skill-name> -a github-copilot

# All agents at once
npx skills add Open-Medica/open-medical-skills --skill <skill-name> -a '*'
```

The OMS CLI offers terminal-side browsing and installs:

```bash
oms search "emergency"
oms info acls-protocol-assistant
oms categories
oms install acls-protocol-assistant
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pubmed-literature-search | 95 | Search 36M+ PubMed and PubMed Central citations with boolean operators, MeSH terms and filters. |
| lab-result-interpreter | 73 | Extract and interpret biochemical lab data with reference-range comparisons and critical-value flags. |
| clinical-differential-diagnosis | 71 | Generate evidence-based differential diagnoses from symptoms, labs and history. |
| cognitive-behavioral-therapy-tools | 68 | CBT worksheets and tools: thought records, behavioral activation and cognitive restructuring. |
| clinical-guideline-navigator | 55 | Search and navigate clinical practice guidelines with evidence-graded recommendations. |
| medical-anatomy-tutor | 52 | Interactive anatomy education with 3D references, clinical correlations and self-assessment. |
| supplement-drug-interactions | 52 | Supplement-drug interaction safety with FAERS adverse-event signals and CYP450 pathway analysis. |
| drug-interaction-checker | 51 | Detect drug-drug interactions with five-level severity classification. |
| systematic-review-assistant | 49 | Systematic review support: PICO formulation, search strategy and PRISMA quality assessment. |
| biostatistics-analyzer | 46 | Medical research biostatistics: survival analysis, logistic regression, ROC curves and sample size. |
| clinical-trials-search | 42 | Search 400,000+ trials via the ClinicalTrials.gov API v2 by condition, sponsor or location. |
| evidence-synthesis-ai | 41 | Synthesize clinical evidence from PubMed, Cochrane and guidelines with quality grading. |
| board-exam-prep | 41 | USMLE/COMLEX board prep with practice questions, spaced repetition and topic reviews. |
| medical-case-generator | 40 | Generate realistic clinical case scenarios for education and assessment. |
| clinical-treatment-plan-generator | 40 | Generate clinical treatment plans with SMART goals and evidence-based interventions. |
| medical-imaging-analysis | 39 | Query DICOM/PACS studies and process imaging reports for clinical decision support. |
| patient-assessment-tool | 39 | Nursing assessment: vital signs, pain, fall risk and activities of daily living. |
| phq9-depression-screening | 38 | PHQ-9 depression screening with automatic scoring and suicide-risk flagging. |

The remaining 31 indexed listings range from 30 to 37 installs.

## Why This Matters for Hermes Agents

OMS is worth studying as a domain-specific application of the Agent Skills standard: every skill is a self-contained SKILL.md with a parallel YAML definition, a safety classification and an evidence-level rating, all gated behind physician review before listing. For a Hermes builder shipping agent skills into a regulated or safety-sensitive domain, the Safe/Caution/Restricted classification scheme and the High/Moderate/Low evidence levels are a concrete template for communicating risk on a per-skill basis. The install path is the standard one, so the skills drop into Claude Code, Cursor, Codex, Windsurf or GitHub Copilot directories without a bespoke runtime. The distribution is broad and shallow, with every listing between 30 and 95 installs, a useful reminder that a catalog's value is not always concentrated in one hero skill. The disclaimer pattern matters too: each skill ships as educational and clinical decision support, which is a model for keeping an agent-skill library honest about its limits in high-stakes use.

## Usage

| You say | What happens |
|---|---|
| "Search the literature for recent trials on this drug" | Uses pubmed-literature-search to query PubMed with MeSH terms and filters. |
| "Interpret these lab results" | Uses lab-result-interpreter to compare values against reference ranges and flag critical results. |
| "Give me a differential for these symptoms" | Uses clinical-differential-diagnosis to generate an evidence-based differential. |
| "Check this drug combination for interactions" | Uses drug-interaction-checker for five-level severity classification. |
| "Run a survival analysis on this cohort" | Uses biostatistics-analyzer for survival analysis and regression. |
| "Find clinical trials for this condition" | Uses clinical-trials-search against the ClinicalTrials.gov API. |
| "Help me study for the boards" | Uses board-exam-prep for practice questions and spaced repetition. |

## Verification

Skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/Open-Medica/open-medical-skills/main/skills/pubmed-literature-search/SKILL.md
```

After a clone, confirm the catalog and its first-class skill directories:

```bash
git clone --depth 1 https://github.com/Open-Medica/open-medical-skills.git /tmp/oms
ls /tmp/oms/skills/ | wc -l
```

The skills directory holds 49 first-class skill folders, matching the 49 indexed listings.

## Security

skills.sh verdicts for sampled skills (verified Nov 28 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pubmed-literature-search | Pass | Pass | Warn |
| lab-result-interpreter | Pass | Pass | Pass |
| clinical-differential-diagnosis | Pass | Pass | Pass |
| cognitive-behavioral-therapy-tools | Pass | Pass | Pass |
| clinical-guideline-navigator | Pass | Pass | Pass |
| medical-anatomy-tutor | Pass | Pass | Pass |
| supplement-drug-interactions | Pass | Pass | Pass |
| drug-interaction-checker | Pass | Pass | Pass |
| systematic-review-assistant | Pass | Pass | Pass |
| biostatistics-analyzer | Pass | Pass | Pass |
| clinical-trials-search | Pass | Pass | Warn |
| evidence-synthesis-ai | Pass | Pass | Warn |
| board-exam-prep | Pass | Pass | Pass |
| medical-case-generator | Pass | Pass | Pass |
| clinical-treatment-plan-generator | Pass | Pass | Pass |
| medical-imaging-analysis | Pass | Pass | Pass |
| patient-assessment-tool | Pass | Pass | Pass |
| phq9-depression-screening | Pass | Pass | Pass |
| medication-administration-safety | Pass | Pass | Pass |
| medical-paper-humanizer | Pass | Pass | Warn |

This guide is Yellow because four of the 20 sampled listings carry a Warn cell and none carries a Fail: pubmed-literature-search, clinical-trials-search, evidence-synthesis-ai and medical-paper-humanizer are each flagged Warn by Snyk. 16 of the 20 sampled listings pass all three auditors, and 29 of the 49 indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-11-28: 1,970 combined installs across 49 indexed listings; 37 GitHub stars; MIT license; last pushed 2026-09-15. Counts drift over time.
- Install counts are tightly packed between 30 and 95 across all 49 listings, a flat distribution with no dominant skill; overall adoption remains modest next to general-purpose catalogs.
- Only 20 of the 49 indexed listings carry security verdicts; the other 29 were not sampled.
- The README's own logo image references a `dev` branch while the repository's default branch is main; use main in raw install paths.
- These skills are educational and clinical decision support only; the project's disclaimer states they do not replace professional medical judgment.
- The repository ships far more than the 49 indexed skills: content/skills/ also holds several hundred `tu-` prefixed ToolUniverse tool definitions (the README cites 698 clinical tools from Harvard MIMS ToolUniverse) plus five plugins, none of which are reflected in the install counts above.

## Related

- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup)
- [MedSci Skills - Medical Research Agent Skills Setup](/hermes/skills/catalog/medsci-skills-setup)
- [ToolUniverse](/hermes/skills/catalog/tooluniverse-science-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md and its matching content/skills/<name>.yaml definition before installing; the YAML carries the clinical purpose and safety classification.
- Prefer npx skills add with an explicit -a flag so skills land in the intended agent directory; -a '*' installs everywhere at once.
- Mind the safety classifications: treat Caution and Restricted skills as requiring clinical validation before acting on outputs.
- Use the OMS CLI (oms search, oms info, oms categories) to browse the catalog without parsing the repo tree.
- Because every listing sits between 30 and 95 installs, judge this catalog by its clinical coverage rather than any single skill's install count.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
