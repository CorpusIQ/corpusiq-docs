---
title: "Academic Skills - Research and Paper Workflow"
description: "crazymsn/academic-skills: 3.7K combined installs across 96 listings; a research and scientific computing suite for papers, analysis and writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crazymsn-academic-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "academic research", "scientific computing", "paper writing"]
---

# Academic Skills - Setup Guide

**Source:** [crazymsn/academic-skills](https://www.skills.sh/crazymsn/academic-skills) via skills.sh - 3.7K combined installs across 96 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [crazymsn/academic-skills](https://github.com/crazymsn/academic-skills), 22 stars, MIT license, branch main, last pushed 2026-05-26, not archived. Each skill is one SKILL.md inside a directory under academic-skills/ (about 139 directories), with optional references/, scripts/, assets/ and tests/.

**Category:** Academic Research and Scientific Computing Skills - paper lookup, citation management, statistical analysis, scientific writing, geospatial science and bioinformatics.

**Quality Tier:** 🟠 Orange. 18 Pass, 4 Warn, 2 Fail across 8 sampled skills; at least one skill fails a scanner.

crazymsn/academic-skills is a neutral fork of an open-source Agent Skills collection, published by Deep Cloud Technology, a team focused on building AI agents and AI applications to assist research, work and study. The fork keeps the reusable skill content and removes upstream organization-specific promotion, install paths and integration tracking. The suite spans bioinformatics and single-cell analysis, cheminformatics and drug discovery, scientific Python packages (RDKit, Scanpy, scikit-learn, PyMC, NetworkX, Matplotlib, SymPy, Dask, Astropy), geospatial and materials science, clinical research and medical imaging, plus literature review, peer review, scientific writing, posters, slides and diagrams.

Each skill is a portable Agent Skills directory with a SKILL.md and optional scripts, references, assets or tests. Agent-specific features such as Claude Code hooks and Codex plugin packaging are deliberately out of scope, so the same directories work across Claude Code, Codex and OpenCode.

## Installation

Preview available skills without installing:

```bash
npx skills add crazymsn/academic-skills --list --full-depth
```

Install every skill for Claude Code into the current project:

```bash
npx skills add crazymsn/academic-skills --skill '*' --agent claude-code --copy -y --full-depth
```

Install a single skill (Codex, project scope):

```bash
npx skills add crazymsn/academic-skills --skill scanpy --agent codex --copy -y --full-depth
```

Validate the repository before installing, or confirm a project install afterward:

```bash
python scripts/validate_compat.py
python scripts/validate_compat.py --agent claude --scope project
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| statistical-analysis | 69 | Guided statistical analysis: test selection, assumption checks, power analysis and APA-formatted results. |
| scientific-schematics | 48 | Publication-quality scientific diagrams with AI generation plus iterative refinement. |
| peer-review | 48 | Structured manuscript and grant review with checklist-based evaluation. |
| paper-lookup | 48 | Search 10 academic paper databases via REST APIs for papers, preprints and citations. |
| research-lookup | 46 | Route research queries across parallel search, deep research and Perplexity academic backends. |
| market-research-reports | 46 | Consulting-style market research reports with LaTeX formatting and strategic frameworks. |
| geomaster | 45 | Geospatial science: remote sensing, GIS, spatial analysis and machine learning for earth observation. |
| citation-management | 42 | Search Google Scholar and PubMed, extract metadata and generate formatted BibTeX. |
| scientific-visualization | 41 | Publication-quality figures with journal color palettes and style presets. |
| infographics | 41 | Generate infographics with design principles, palettes and infographic-type guidance. |
| venue-templates | 40 | Journal, conference and grant templates for specific venues. |
| literature-review | 40 | Database search, citation verification and PDF generation for literature reviews. |
| clinical-reports | 40 | Clinical report templates (case reports, trial CSRs, discharge summaries) with HIPAA checks. |

The remaining 83 indexed listings range from 36 to 39 installs.

## Why This Matters for Hermes Agents

Scientific work is dominated by domain-specific tools and conventions that a general coding agent does not know out of the box: which database to query for a paper, which statistical test fits a data shape, or how a journal expects a figure to be styled. This suite encodes that knowledge as discrete, citable skills, each with its own SKILL.md and supporting references and scripts. An agent can compose them the way a researcher does, looking up a paper, selecting a test, generating a figure and writing it up, without guessing at tooling or conventions. The install path is agent-neutral, so the same skill directories surface for Claude Code, Codex and OpenCode. For teams building research or biotech tooling, the value is a broad, versioned knowledge base whose per-skill references and scripts can be audited before use rather than trusted on faith.

## Usage

| You say | What happens |
|---|---|
| "Find papers on X" | paper-lookup searches PubMed, arXiv, OpenAlex and other databases. |
| "Review this manuscript" | peer-review applies a checklist over methodology, statistics and reporting standards. |
| "Which statistical test should I use?" | statistical-analysis selects a test, checks assumptions and formats results. |
| "Make a figure for publication" | scientific-visualization exports figures with journal style presets. |
| "Draw a system diagram" | scientific-schematics generates a publication-quality diagram with iterative refinement. |
| "Collect citations for my references" | citation-management searches Google Scholar and PubMed and generates BibTeX. |
| "Produce a market research report" | market-research-reports builds a consulting-style LaTeX report. |

## Verification

```bash
# Confirm the skills are installed
ls ~/.claude/skills/ | grep -E 'statistical-analysis|paper-lookup'
# Read a skill contract before installing
curl -fsSL https://raw.githubusercontent.com/crazymsn/academic-skills/main/academic-skills/statistical-analysis/SKILL.md | head -n 12
curl -fsSL https://raw.githubusercontent.com/crazymsn/academic-skills/main/academic-skills/paper-lookup/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| statistical-analysis | Pass | Pass | Pass |
| scientific-schematics | Pass | Pass | Fail |
| peer-review | Pass | Pass | Warn |
| paper-lookup | Pass | Pass | Warn |
| research-lookup | Fail | Pass | Warn |
| market-research-reports | Pass | Pass | Warn |
| geomaster | Pass | Pass | Pass |
| citation-management | Pass | Pass | Pass |

Of the 8 sampled skills, scientific-schematics fails Snyk and research-lookup fails the Gen Agent Trust Hub; peer-review, paper-lookup, research-lookup and market-research-reports carry Warn verdicts.

## Limitations

- Snapshot data, verified December 7, 2026: 3,654 combined installs across 96 indexed listings; 22 GitHub stars; MIT license; last pushed 2026-05-26. Counts drift over time.
- The install index undercounts the tree: 96 indexed listings against about 139 skill directories in the current academic-skills/ tree, so many in-tree skills are not yet listed on skills.sh.
- research-lookup transmits query text to api.parallel.ai and, for academic searches, to openrouter.ai, requiring API keys.
- The skills.sh security scanners sampled 8 of the 96 listings; the remaining listings carry no verdict.
- Several skills bundle executable scripts that run third-party tools; review each skill before installing, as the README's own security notes advise.

## Related

- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)
- [Research Workflow Skills - Academic Research Setup](/hermes/skills/catalog/research-workflow-skills-setup)
- [Qinyan Academic Skills - Research Library Setup](/hermes/skills/catalog/qinyan-academic-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Preview before installing with `npx skills add crazymsn/academic-skills --list --full-depth`.
- Install only what you need with `--skill scanpy anndata scvi-tools` rather than the whole tree.
- Run `python scripts/validate_compat.py` after install to confirm the agent picked the skills up.
- Treat statistical-analysis and statsmodels as complementary: the former selects tests, the latter implements models.
- Review any skill that bundles scripts before use; several make network calls or run third-party tools.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
