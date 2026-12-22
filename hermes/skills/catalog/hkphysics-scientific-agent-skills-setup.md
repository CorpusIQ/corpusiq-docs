---
title: "Scientific Agent Skills - Research Toolkit Setup"
description: "hkphysics/scientific-agent-skills: 0.7K combined installs across 34 listings; research and scientific computing skills for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hkphysics-scientific-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "scientific computing", "research", "python"]
---

# Scientific Agent Skills - Setup Guide

**Source:** [hkphysics/scientific-agent-skills](https://www.skills.sh/hkphysics/scientific-agent-skills) via skills.sh - 0.7K combined installs across 34 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-06-16, skills under `skills/<name>/SKILL.md` with a `references/` folder per skill (1,469 files).
**Category:** Scientific computing / research
**Quality Tier:** 🟠 Orange. 20 of 34 sampled skills, 3 scanners each: 52 Pass, 6 Warn, 2 Fail.

Scientific Agent Skills is a collection of ready-to-use research skills covering scientific Python libraries, databases and analysis workflows. The repo bills itself at 147 skills across bioinformatics, cheminformatics, proteomics, clinical research, machine learning and scientific writing, though only 34 listings are indexed on skills.sh.

The repository is published under hkphysics/scientific-agent-skills, a fork of the K-Dense-AI scientific-agent-skills project (formerly Claude Scientific Skills, renamed when it broadened beyond Claude to the open Agent Skills standard). The README's own install command points at the K-Dense-AI upstream.

## Installation

The README's install command points at the upstream repo:

```bash
npx skills add K-Dense-AI/scientific-agent-skills
```

The skills.sh page for this guide is indexed under hkphysics/scientific-agent-skills, so the equivalent skills.sh listing command is `npx skills add hkphysics/scientific-agent-skills`.

The README also documents GitHub CLI and direct clone options:

```bash
gh skill install K-Dense-AI/scientific-agent-skills
git clone https://github.com/K-Dense-AI/scientific-agent-skills.git ~/.agents/skills/scientific-agent-skills
```

For Hermes specifically, add the repo as a tap:

```bash
hermes skills tap add K-Dense-AI/scientific-agent-skills
```

Because the collection is large, the README recommends installing a topical subset rather than all 147 skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| citation-management | 47 | Search Google Scholar and PubMed, validate citations, generate BibTeX entries. |
| astropy | 46 | Astronomy workflows with Astropy: units, coordinates, FITS I/O, WCS, cosmology. |
| sympy | 45 | Exact symbolic math: algebra, calculus, equation solving and code generation. |
| hugging-science | 45 | Discover and use scientific datasets, models and Spaces on Hugging Face. |
| aeon | 45 | Time series machine learning: classification, regression, forecasting, anomaly detection. |
| scientific-critical-thinking | 44 | Evaluate scientific claims and evidence quality with GRADE and risk-of-bias frameworks. |
| pyzotero | 44 | Interact with Zotero libraries via the pyzotero client and the Zotero Web API. |
| scientific-visualization | 43 | Meta-skill for publication-ready figures with multi-panel layouts and journal styling. |
| scientific-brainstorming | 43 | Creative research ideation: open-ended brainstorming and gap identification. |
| simpy | 43 | Discrete-event simulation of processes, queues, resources and time-based events. |
| matplotlib | 43 | Low-level plotting for full customization and publication export. |
| markitdown | 43 | Convert files and office documents to Markdown (PDF, DOCX, PPTX, XLSX, images). |
| fluidsim | 43 | Computational fluid dynamics simulations with pseudospectral methods and HPC support. |
| statsmodels | 42 | Statistical models (OLS, GLM, mixed models, ARIMA) with diagnostics and inference. |
| seaborn | 42 | Statistical visualization with pandas integration: distributions, relationships, heatmaps. |
| scholar-evaluation | 2 | Evaluate scholarly work with the ScholarEval framework across methodology and writing. |
| generate-image | 2 | Generate or edit images with AI models (FLUX, Nano Banana 2). |

The remaining 17 indexed listings range from 1 to 1 installs.

## Why This Matters for Hermes Agents

This collection demonstrates the "curated library" model of agent skills: instead of letting an agent wing it with any Python package, each skill provides curated documentation, examples and best practices that make a specific library or workflow more reliable. The README is explicit that the agent can use any package; these are the pre-documented, higher-performing paths.

The unified database-lookup skill (78 public databases, plus dedicated skills for DepMap, PrimeKG and Hugging Science) is a strong pattern for giving an agent provenance-rich access to many data sources through one deterministic interface. The multi-step workflow framing, from literature review through analysis to publication-ready figures, maps cleanly onto how a research agent actually operates.

Two facts matter for adoption: the indexed source (hkphysics) is a zero-star fork of the K-Dense-AI upstream, and the repo's credentialed skills declare a top-level required_environment_variables field so Hermes prompts for keys.

## Usage

| You say | What happens |
|---|---|
| "Find and validate citations for this paper" | Uses citation-management to search Scholar and PubMed and emit BibTeX. |
| "Compute this symbolically rather than numerically" | Uses sympy for exact algebra and calculus. |
| "Forecast this time series" | Uses aeon for time-series ML with a scikit-learn compatible API. |
| "Make a publication-quality figure with error bars" | Uses scientific-visualization to orchestrate matplotlib or seaborn with journal styling. |
| "Convert this PDF to Markdown" | Uses markitdown to extract text from the document. |
| "Run a discrete-event simulation of this queue" | Uses simpy to model processes and shared resources. |
| "Find a scientific dataset on Hugging Face" | Uses hugging-science to browse the curated catalog. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hkphysics/scientific-agent-skills/main/skills/citation-management/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/hkphysics/scientific-agent-skills/main/skills/matplotlib/SKILL.md | head -12
```

After installing, confirm the skills are discovered by your agent, and note that credentialed skills prompt for the environment variables they need (required_environment_variables) rather than hardcoding keys.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| citation-management | Pass | Pass | Warn |
| astropy | Pass | Pass | Pass |
| sympy | Pass | Pass | Pass |
| hugging-science | Warn | Pass | Warn |
| aeon | Pass | Pass | Pass |
| scientific-critical-thinking | Pass | Pass | Warn |
| pyzotero | Pass | Pass | Pass |
| scientific-visualization | Pass | Pass | Pass |
| scientific-brainstorming | Pass | Pass | Pass |
| simpy | Pass | Pass | Pass |
| matplotlib | Pass | Pass | Pass |
| markitdown | Pass | Pass | Warn |
| fluidsim | Pass | Pass | Pass |
| statsmodels | Pass | Pass | Pass |
| seaborn | Pass | Pass | Pass |
| scholar-evaluation | Pass | Pass | Warn |
| generate-image | Pass | Pass | Pass |
| scientific-writing | Pass | Pass | Pass |
| scientific-slides | Pass | Pass | Fail |
| scientific-schematics | Pass | Pass | Fail |

The sample covers 20 of 34 indexed listings. Two skills carry a Snyk Fail (scientific-slides and scientific-schematics), six carry a Warn, and hugging-science carries a Gen Agent Trust Hub Warn alongside a Snyk Warn. The repo ships its own security-scan workflow on top of the skills.sh verdicts.

## Limitations

- Snapshot data, verified 2026-12-21: 679 combined installs across 34 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-06-16. Counts drift over time.
- The indexed source, hkphysics/scientific-agent-skills, is a zero-star fork of the K-Dense-AI upstream; the README's install commands point at K-Dense-AI, so the two sources disagree on the canonical repo.
- The repo advertises 147 skills but only 34 are indexed on skills.sh; the 34 indexed listings are the ones with recorded installs, and 17 of them sit at a single install.
- The fork's last push (2026-06-16) predates the December sweep by months, so the fork may lag the upstream's newer skills.
- scientific-slides and scientific-schematics carry a Snyk Fail, and hugging-science carries a Trust Hub Warn; read the security pages before production use.

## Related

- [Academic Skills - Research and Paper Workflow](/hermes/skills/catalog/crazymsn-academic-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a topical subset rather than all 147 skills; the collection is large and adds standing context.
- Prefer the K-Dense-AI upstream if you want the maintained version, and treat hkphysics as the skills.sh-indexed mirror.
- Use database-lookup for provenance-rich access to 78 public databases before reaching for a one-off API call.
- Note that credentialed skills declare required_environment_variables, so Hermes will prompt for keys rather than expecting them in the skill.
- For publication figures, route through scientific-visualization instead of raw matplotlib to get journal formatting for free.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
