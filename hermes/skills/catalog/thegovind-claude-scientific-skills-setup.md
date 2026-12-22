---
title: "Claude Scientific Skills - AI Research Suite Setup"
description: "thegovind/claude-scientific-skills: 2.3K combined installs across 96 listings; 123+ scientific skills for Claude in biology, chemistry and medicine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thegovind-claude-scientific-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "science", "bioinformatics", "machine learning"]
---

# Claude Scientific Skills - Setup Guide

**Source:** [thegovind/claude-scientific-skills](https://www.skills.sh/thegovind/claude-scientific-skills) via skills.sh - 2.3K combined installs across 96 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2025-11-27, skills at `scientific-skills/<name>/SKILL.md` with per-skill references and scripts (828 files).
**Category:** Scientific computing / research skills
**Quality Tier:** 🟡 Yellow. 20 of 96 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

Claude Scientific Skills is a collection of 123+ ready-to-use scientific skills created by the K-Dense team, listed on skills.sh under the thegovind mirror. It turns Claude into a research assistant that can run multi-step scientific workflows across biology, chemistry, medicine, physics, and machine learning.

The catalog is organized into four broad groups: 26+ scientific databases (OpenAlex, PubMed, ChEMBL, UniProt, COSMIC, and more), 52+ Python packages (RDKit, Scanpy, PyTorch Lightning, scikit-learn, BioPython, GeoPandas), 15+ scientific integrations (Benchling, DNAnexus, LatchBio, OMERO, Protocols.io), and 20+ analysis and communication tools (literature review, scientific writing, peer review, document processing).

Each skill bundles a SKILL.md with reference materials, code examples, use cases, and best practices, so an agent can reach for a domain workflow without re-researching an API from scratch. The README ships worked multi-step prompts, for example a drug discovery pipeline that chains ChEMBL, RDKit, datamol, DiffDock, AlphaFold, PubMed, and COSMIC in one flow.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add thegovind/claude-scientific-skills
```

The README's own install path is the Claude Code plugin marketplace (it references the upstream K-Dense-AI repo name):

```bash
/plugin marketplace add K-Dense-AI/claude-scientific-skills
```

Then browse and install the `scientific-skills` plugin. A hosted MCP server at `mcp.k-dense.ai/claude-scientific-skills/mcp` and a self-hosted `claude-skills-mcp` server are also documented for Cursor and other MCP clients.

Prerequisites are Python 3.9+ (3.12+ recommended) and `uv` for installing per-skill dependencies:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Only install the packages a given skill needs; each SKILL.md lists its own requirements.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| statistical-analysis | 30 | Statistical analysis toolkit: hypothesis tests, regression, correlation, Bayesian stats, power analysis, and APA reporting. |
| scientific-critical-thinking | 27 | Evaluate research rigor: methodology, design, statistical validity, biases, and evidence quality. |
| scikit-learn | 27 | Machine learning in Python: classification, regression, clustering, model evaluation, and pipelines. |
| pymoo | 27 | Multi-objective optimization: NSGA-II, NSGA-III, MOEA/D, Pareto fronts, and constraint handling. |
| matplotlib | 27 | Foundational plotting: line, scatter, bar, heatmaps, 3D, and export to PNG, PDF, and SVG. |
| fluidsim | 27 | Computational fluid dynamics simulations with pseudospectral methods and HPC support. |
| scientific-visualization | 26 | Publication figures with matplotlib, seaborn, and plotly; multi-panel, colorblind-safe, journal-ready. |
| transformers | 26 | Pre-trained transformer models for NLP, vision, audio, and multimodal tasks. |
| sympy | 26 | Symbolic mathematics: solving equations, calculus, matrix algebra, and code generation. |
| peer-review | 26 | Systematic peer review: methodology, statistics, design, reproducibility, and figure integrity. |
| markitdown | 26 | Convert PDF, Office, images, audio, and web content to LLM-ready Markdown across 20+ formats. |
| literature-review | 26 | Systematic literature reviews across PubMed, arXiv, bioRxiv, and Semantic Scholar with verified citations. |
| scientific-writing | 25 | Manuscript writing with IMRAD structure, citations, and reporting guidelines. |
| scientific-brainstorming | 25 | Research ideation: generate hypotheses, explore connections, and challenge assumptions. |
| zinc-database | 25 | Access ZINC's 230M+ purchasable compounds for virtual screening and drug discovery. |
| umap-learn | 25 | Dimensionality reduction for 2D and 3D visualization and clustering preprocessing. |
| torch-geometric | 25 | Graph neural networks with PyG: node and graph classification, link prediction, GCN, GAT, GraphSAGE. |
| string-database | 25 | Query STRING for protein-protein interactions, network analysis, and enrichment. |
| statsmodels | 25 | Statistical modeling: OLS, GLM, logistic, ARIMA, time series, and diagnostics. |
| stable-baselines3 | 25 | Reinforcement learning: train PPO, SAC, DQN, TD3, and other agents with vectorized environments. |
| seaborn | 25 | Statistical visualization: scatter, box, violin, heatmaps, pair plots, and regression plots. |
| pymc-bayesian-modeling | 25 | Bayesian modeling with PyMC: hierarchical models, MCMC (NUTS), and model comparison. |
| pubmed-database | 25 | Direct REST access to PubMed with Boolean and MeSH queries and E-utilities. |
| polars | 25 | Fast DataFrame library on Apache Arrow: select, filter, group_by, joins, and lazy evaluation. |
| pdb-database | 25 | Access RCSB PDB for 3D protein and nucleic acid structures for structural biology. |
| opentargets-database | 25 | Query Open Targets for target-disease associations and drug target discovery. |
| openalex-database | 25 | Query and analyze scholarly literature, citations, and research trends with OpenAlex. |
| omero-integration | 25 | Microscopy data management: access images, ROIs, and annotations for screening workflows. |
| neurokit2 | 25 | Biosignal processing for ECG, EEG, EDA, RSP, PPG, EMG, and EOG signals. |
| networkx | 25 | Create, analyze, and visualize complex networks and graphs in Python. |
| gget | 25 | Rapid bioinformatics queries across 20+ databases including BLAST, Ensembl, and AlphaFold. |
| geo-database | 25 | Access NCBI GEO for gene expression and genomics datasets and downloads. |
| gene-database | 25 | Query NCBI Gene for gene info, RefSeqs, GO terms, and phenotypes. |
| exploratory-data-analysis | 25 | Exploratory analysis of scientific data files across 200+ formats. |
| diffdock | 25 | Diffusion-based molecular docking for protein-ligand binding poses and virtual screening. |
| cellxgene-census | 25 | Query the 61M+ cell CELLxGENE Census for population-scale single-cell analysis. |
| aeon | 25 | Time series machine learning: classification, regression, clustering, forecasting, and anomaly detection. |

The remaining 59 indexed listings range from 23 to 24 installs.

## Why This Matters for Hermes Agents

Domain skill suites solve the highest-cost part of agentic scientific work: the agent already knows how to code, but it does not know the idiosyncratic endpoints, schemas, and best practices of every scientific database and package. These skills compress that knowledge into SKILL.md files the agent reads off disk, so a request like "query ChEMBL for EGFR inhibitors" lands on working API calls instead of documentation archaeology.

The composition is the real payoff. The README's worked pipelines show skills chaining across domains, which is exactly how a Hermes-style agent should treat them: not as isolated commands but as reusable stages in a multi-step workflow.

The per-skill layout matters too. Each skill carries references, examples, and use cases alongside the main instructions, and each SKILL.md states its own dependencies, so the agent can install only what a given workflow needs rather than the whole Python ecosystem.

For a builder, the collection is a shortcut to an "AI scientist" capability on the desktop, with the option to scale to the K-Dense enterprise offering if the workload outgrows a single agent.

## Usage

| You say | What happens |
|---|---|
| "Find novel EGFR inhibitors for lung cancer" | Chains ChEMBL, RDKit, datamol, DiffDock, AlphaFold, PubMed, and COSMIC into a drug discovery pipeline with a report. |
| "Run a systematic literature review on X" | Uses literature-review across PubMed, arXiv, and Semantic Scholar and writes a cited Markdown or PDF document. |
| "Analyze this 10X single-cell dataset" | Loads data with Scanpy, integrates with Cellxgene Census, annotates with NCBI Gene, and runs differential expression. |
| "Parse this VCF and interpret the variants" | Uses pysam, Ensembl VEP, ClinVar, COSMIC, UniProt, and PubMed for clinical variant interpretation. |
| "Create publication-quality figures" | Uses matplotlib and seaborn with colorblind-safe palettes and journal-ready export. |
| "Review this manuscript before submission" | Runs peer-review across methodology, statistics, design, reproducibility, and figure integrity. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/thegovind/claude-scientific-skills/main/scientific-skills/statistical-analysis/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/thegovind/claude-scientific-skills/main/scientific-skills/scikit-learn/SKILL.md | head -12
```

Then confirm `uv --version` prints a version and that Python is 3.9+ before installing any per-skill dependencies. Database skills require internet access; package skills run offline once their dependencies are installed.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| statistical-analysis | Pass | Pass | Pass |
| scientific-critical-thinking | Pass | Pass | Pass |
| scikit-learn | Pass | Pass | Pass |
| pymoo | Pass | Pass | Pass |
| matplotlib | Pass | Pass | Pass |
| fluidsim | Pass | Pass | Pass |
| scientific-visualization | Pass | Pass | Pass |
| transformers | Pass | Pass | Pass |
| sympy | Pass | Pass | Pass |
| peer-review | Pass | Pass | Pass |
| markitdown | Pass | Pass | Pass |
| literature-review | Pass | Pass | Warn |
| scientific-writing | Pass | Pass | Pass |
| scientific-brainstorming | Pass | Pass | Pass |
| zinc-database | Pass | Pass | Warn |
| umap-learn | Pass | Pass | Pass |
| torch-geometric | Pass | Pass | Pass |
| string-database | Pass | Pass | Warn |
| statsmodels | Pass | Pass | Pass |
| stable-baselines3 | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. Every sampled skill carries a Pass on the Gen Agent Trust Hub and Socket; three (literature-review, zinc-database, string-database) carry Warn on Snyk. No sampled skill carries a Fail.

## Limitations

- Snapshot data, verified 2026-12-22: 2,337 combined installs across 96 indexed listings; 2 GitHub stars; MIT license; last pushed 2025-11-27. Counts drift over time.
- Only 37 of 96 indexed listings carry 25 or more installs; the other 59 sit at 23 to 24 installs and are summarized in the tail line above.
- The README is a copy of the upstream K-Dense-AI repository and references that name in install commands, while the skills.sh listing and working repo live under thegovind.
- Two listing names drift from their directory names: torch-geometric lives in `scientific-skills/torch_geometric/` and pymc-bayesian-modeling in `scientific-skills/pymc/`.
- Database skills require internet access and some services need API keys; package skills work offline only after dependencies are installed.

## Related

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Claude Scholar - Research Pipeline for Agents](/hermes/skills/catalog/claude-scholar-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install through the Claude Code plugin marketplace for one-click setup, or the MCP server for Cursor and other clients.
- Only install the Python packages a skill names; each SKILL.md lists its own requirements and you do not need the whole catalog's dependencies.
- Use `uv` for dependency installs, as the skills expect it.
- Compose skills for multi-step pipelines rather than treating them as one-off commands; the README's drug discovery and single-cell workflows are the pattern.
- For Python workflows against databases, the skills often point to BioPython and other packages; check the SKILL.md for the preferred path before scripting raw HTTP.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
