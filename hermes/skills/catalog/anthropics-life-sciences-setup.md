---
title: "Life Sciences Marketplace - Claude Code Skills"
description: "anthropics/life-sciences: 1.3K combined installs. Claude Code marketplace for life sciences: clinical trials, protein design and research planning."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/anthropics-life-sciences-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "life sciences", "clinical trials", "bioinformatics"]
---

# Life Sciences Marketplace - Setup Guide

**Source:** [anthropics/life-sciences](https://www.skills.sh/anthropics/life-sciences) via skills.sh - 1.3K combined installs across 8 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [anthropics/life-sciences](https://github.com/anthropics/life-sciences) - 660 stars, no license declared at the repository level, branch main, last pushed 2026-11-20; skills live in top-level `<skill>/SKILL.md` directories with a `.claude-plugin/marketplace.json` manifest at the root.

**Category:** Claude Code marketplace - life sciences research skills spanning clinical trials, protein design and scientific problem selection

**Quality Tier:** 🟠 Orange - the sampled verdicts include one Fail (clinical-trial-protocol-skill on the Gen Agent Trust Hub) and Warn cells on clinical-trial-forecast (Socket and Snyk), and the repository declares no top-level license.

The Life Sciences Marketplace is Anthropic's Claude Code marketplace for life sciences research, built for the Claude for Life Sciences launch and hosted in the anthropics/life-sciences repository. It is indexed on skills.sh at 1,271 combined installs across 8 listings and packages four active skills as Claude Code plugins: clinical trial protocol generation, scientific problem selection, clinical trial forecasting, and de novo protein binder validation. Each skill is a self-contained SKILL.md in a top-level directory, with a `.claude-plugin/marketplace.json` manifest that describes the marketplace, its owner and the plugin-to-skill mapping.

The repository has been refocused on skills and no longer carries MCP connector plugins; earlier connectors remain only in git history. Four skills that once shipped here - single-cell-rna-qc, nextflow-development, scvi-tools and instrument-data-to-allotrope - were removed from the marketplace but still carry install counts on skills.sh, so the index outruns the current tree.

## Installation

The README installs the marketplace as a Claude Code plugin marketplace, then installs individual skills by plugin ID:

```bash
# Add the marketplace
/plugin marketplace add anthropics/life-sciences

# Install skills
/plugin install clinical-trial-protocol@life-sciences
/plugin install scientific-problem-selection@life-sciences
/plugin install binder-gauntlet@life-sciences
```

clinical-trial-forecast@life-sciences is the fourth active plugin and runs in Claude Science with Delegation on. The other four indexed listings have no install path because they were removed from the marketplace.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scientific-problem-selection | 277 | Systematic framework for research problem selection, project ideation, risk assessment and strategic scientific decisions. |
| single-cell-rna-qc | 212 | Removed from the current marketplace (the README lists it under removed skills); no SKILL.md in the repo tree. |
| nextflow-development | 208 | Removed from the current marketplace; no SKILL.md in the repo tree. |
| clinical-trial-protocol-skill | 205 | Generate FDA/NIH-compliant clinical trial protocols for medical devices or drugs. |
| scvi-tools | 179 | Removed from the current marketplace; no SKILL.md in the repo tree. |
| instrument-data-to-allotrope | 168 | Removed from the current marketplace; no SKILL.md in the repo tree. |
| clinical-trial-forecast | 11 | Forecast a registered clinical trial's probability of success from registry records with a cited report and Monte Carlo model. |
| binder-gauntlet | 11 | Validate de novo designed protein binders with independent re-prediction, controls and developability checks. |

All 8 indexed listings clear the 11-install threshold and appear in the table above.

## Why This Matters for Hermes Agents

This marketplace is a clean reference for publishing a domain-specific Claude Code marketplace: a single `.claude-plugin/marketplace.json` maps human-readable plugin IDs (clinical-trial-protocol@life-sciences) to skill directories, so a builder can copy the manifest shape for a niche catalog of their own. The clinical-trial-protocol skill shows a reference-heavy workflow worth studying - a numbered references/ directory walks from intervention definition through protocol concatenation, backed by a sample_size_calculator script with its own tests. The binder-gauntlet skill is a good template for a validation gate: it runs independent re-prediction, pose agreement and developability checks and produces a dossier that states what was not checked, the kind of honest-limits artifact worth imitating for any high-stakes agent workflow. The drift between the skills.sh index (8 listings) and the tree (4 active skills) is also a useful calibration that install counts can outlive a marketplace's pruning.

## Usage

| You say | What happens |
|---|---|
| "Create a clinical trial protocol for our device" | Uses clinical-trial-protocol to generate an FDA/NIH-compliant protocol, researching similar trials first. |
| "What should I work on next in my research?" | Uses scientific-problem-selection to walk through problem selection, risk assessment and decision trees. |
| "What are the odds this trial hits its primary endpoint?" | Uses clinical-trial-forecast to build a cited probability-of-success estimate with a Monte Carlo model. |
| "Validate these binder designs before we order them" | Uses binder-gauntlet to run re-prediction, pose agreement and developability checks and write a dossier. |
| "Help me pitch a new research idea" | Uses scientific-problem-selection to refine the idea and assess its risk and feasibility. |

## Verification

The active skills live in top-level `<skill>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/anthropics/life-sciences/main/scientific-problem-selection/SKILL.md
```

After a clone, confirm the manifest and its four plugins:

```bash
git clone --depth 1 https://github.com/anthropics/life-sciences.git /tmp/life-sciences
cat /tmp/life-sciences/.claude-plugin/marketplace.json
```

The manifest lists four plugins (clinical-trial-protocol, scientific-problem-selection, clinical-trial-forecast and binder-gauntlet). The other four indexed listings return 404 on their raw SKILL.md path because they were removed.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scientific-problem-selection | Pass | Pass | Pass |
| single-cell-rna-qc | Pass | Pass | Pass |
| nextflow-development | Pass | Pass | Pass |
| clinical-trial-protocol-skill | Fail | Pass | Warn |
| scvi-tools | Pass | Pass | Pass |
| instrument-data-to-allotrope | Pass | Pass | Pass |
| clinical-trial-forecast | Pass | Warn | Warn |
| binder-gauntlet | Pass | Pass | Pass |

This guide is Orange because one of the 8 sampled listings carries a Fail (clinical-trial-protocol-skill on the Gen Agent Trust Hub) and clinical-trial-forecast carries Warn cells on Socket and Snyk. All 8 indexed listings were sampled.

## Limitations

- Snapshot data, verified 2026-11-28: 1,271 combined installs across 8 indexed listings; 660 GitHub stars; no license declared at the repository level; last pushed 2026-11-20. Counts drift over time.
- Four of the eight indexed listings (single-cell-rna-qc, nextflow-development, scvi-tools and instrument-data-to-allotrope) were removed from the marketplace and have no SKILL.md in the current tree, so their install counts outlive the skills themselves.
- The repository has been refocused on skills and no longer ships MCP connector plugins; earlier connectors remain only in git history and no longer update from this marketplace.
- The repository declares no top-level license in its metadata even though individual skills ship their own LICENSE.txt files; check the per-skill license before reuse.
- clinical-trial-forecast runs in Claude Science with Delegation on, so it is not a drop-in for runtimes that lack that environment.

## Related

- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup)
- [MedSci Skills - Medical Research Agent Skills Setup](/hermes/skills/catalog/medsci-skills-setup)
- [Science Skills - PubMed, arXiv and Lab Data Setup](/hermes/skills/catalog/science-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing: each active skill is a single file whose heavy lifting lives in a references/ directory, so the raw fetch gives you the whole skill to review.
- Install by plugin ID (clinical-trial-protocol@life-sciences) rather than by directory name; the marketplace manifest is the source of truth for addressing.
- Do not rely on the four removed listings (single-cell-rna-qc, nextflow-development, scvi-tools and instrument-data-to-allotrope); their install counts predate removal from the marketplace.
- Check the per-skill LICENSE.txt files, since the repository itself declares no top-level license.
- Wire binder-gauntlet into the pipeline rather than running it once: it is designed to be run at every selection round of a design campaign.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
