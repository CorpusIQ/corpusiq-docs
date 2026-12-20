---
title: "bioSkills - Bioinformatics Agent Skills Setup"
description: "gptomics/bioskills: 0.8K combined installs across 96 listings; a set of SKILLS.md files for bioinformatics with AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gptomics-bioskills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "bioinformatics", "single-cell", "genomics"]
---

# bioSkills - Setup Guide

**Source:** [gptomics/bioskills](https://www.skills.sh/gptomics/bioskills) via skills.sh - 0.8K combined installs across 96 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 1,256 stars, MIT license, `main` branch, last pushed 2026-08-15, archived, 562 skills under category directories such as `single-cell/`, `pathway-analysis/` and `workflows/` (2,040 files).
**Category:** Bioinformatics
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 52 Pass, 7 Warn, 1 Fail.

bioSkills is a large collection of SKILLS.md files that guide AI coding agents (Claude Code, OpenAI Codex, Google Gemini, OpenCode, OpenClaw) through common bioinformatics tasks. Each skill carries code patterns, best practices and worked examples so an agent produces correct, idiomatic code for tasks from basic sequence manipulation to single-cell RNA-seq and population genetics.

The repository is archived: the README states the structure is still valid but the maintainers no longer make updates or fixes, and they encourage branching and self-customization. The skills.sh index names listings with a `bio-` prefix that maps onto the repo's category directories, while the ClawHub installer (`clawhub-installer`) installs the full 425-skill set.

## Installation

The repo README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add gptomics/bioskills
```

The README installs by cloning and running a per-agent installer script:

```bash
git clone git@github.com:GPTomics/bioSkills.git
cd bioSkills
./install-claude.sh
./install-claude.sh --categories "single-cell,variant-calling"
./install-claude.sh --validate
```

Equivalent `install-codex.sh`, `install-antigravity.sh`, `install-opencode.sh` and `install-openclaw.sh` scripts cover the other agents, all supporting `--categories` and `--dry-run`. The skills require Python 3.9+ with Biopython, pysam, anndata and friends, plus R/Bioconductor for the differential-expression, single-cell and pathway skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bioskills | 242 | The umbrella bioSkills suite guiding coding agents through common bioinformatics tasks. |
| clawhub-installer | 40 | Installs 425 bioinformatics skills across sequence analysis, RNA-seq, single-cell and more. |
| bio-single-cell-batch-integration | 11 | Integrates scRNA-seq samples with Harmony, scVI, Seurat, fastMNN and Scanorama. |
| bio-data-visualization-multipanel-figures | 10 | Composes multi-panel publication figures with patchwork, cowplot or matplotlib. |
| bio-single-cell-preprocessing | 9 | Quality control, normalization and feature selection for single-cell RNA-seq. |
| bio-pathway-gsea | 9 | Ranked-gene GSEA against GO, KEGG, Reactome and MSigDB with clusterProfiler. |
| bio-pathway-go-enrichment | 9 | Gene Ontology over-representation analysis with clusterProfiler enrichGO. |
| bio-pathway-enrichment-visualization | 9 | Turns enrichResult and gseaResult objects into redundancy-aware figures. |
| bio-workflows-scrnaseq-pipeline | 8 | End-to-end single-cell RNA-seq pipeline from Cell Ranger output to annotation. |
| bio-workflows-rnaseq-to-de | 8 | End-to-end bulk RNA-seq differential-expression pipeline from FASTQ. |
| bio-single-cell-markers-annotation | 8 | Detects cluster marker genes and assigns manual cell type labels. |
| bio-single-cell-doublet-detection | 8 | Detects doublets with scDblFinder, Scrublet and DoubletFinder. |
| bio-single-cell-clustering | 8 | Dimensionality reduction and graph-based clustering with Scanpy and Seurat. |
| bio-single-cell-cell-communication | 8 | Infers ligand-receptor communication with LIANA, CellPhoneDB and CellChat. |
| bio-single-cell-multimodal-integration | 7 | Integrates CITE-seq and Multiome multimodal single-cell data. |
| bio-single-cell-cell-annotation | 7 | Reference-based cell type annotation with CellTypist, SingleR and Azimuth. |
| bio-pathway-reactome | 7 | Tests genes against Reactome pathways with ReactomePA. |
| bio-pathway-kegg-pathways | 7 | Tests genes against KEGG pathways and modules with clusterProfiler. |
| bio-data-visualization-heatmaps-clustering | 7 | Clustered heatmaps with ComplexHeatmap and pheatmap. |

The remaining 77 indexed listings range from 4 to 6 installs.

## Why This Matters for Hermes Agents

Bioinformatics is a trap for language models: the tools are correct only when the biology is right, and a plausible-looking script can silently produce a meaningless result. bioSkills encodes that domain judgment, telling the agent which method fits the dataset size, when batch correction is the wrong move, and why corrected expression must not be used for differential expression.

The category layout is the transferable design. Skills are grouped by workflow stage rather than by tool, and each one pins its primary tool plus a version-compatibility note, so the agent checks installed versions before using a code pattern. That pairing of method choice with environment check is worth copying for any scientific or regulated domain.

The archive status is the honest caveat: the repository is frozen, so the skills are a stable reference rather than a maintained one, and self-customization is the documented path forward.

## Usage

| You say | What happens |
|---|---|
| "Set up bioinformatics skills for my agent" | Runs `clawhub-installer` or a per-agent install script to load the 425-skill set. |
| "Integrate these scRNA-seq batches" | Loads `bio-single-cell-batch-integration` and picks Harmony, scVI or Seurat. |
| "Run differential expression on this FASTQ data" | Loads `bio-workflows-rnaseq-to-de` and chains QC, quantification and DE. |
| "Annotate these clusters" | Loads `bio-single-cell-markers-annotation` and ranks marker genes per cluster. |
| "Which pathway is this gene set enriched in?" | Loads `bio-pathway-gsea` or `bio-pathway-go-enrichment` and runs the test. |
| "Build a publication multi-panel figure" | Loads `bio-data-visualization-multipanel-figures` and assembles the panels. |
| "Make a clustered heatmap of this matrix" | Loads `bio-data-visualization-heatmaps-clustering` with ComplexHeatmap. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/GPTomics/bioSkills/main/single-cell/batch-integration/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/GPTomics/bioSkills/main/pathway-analysis/gsea/SKILL.md | head -12
```

After installing, confirm the skills directory contains the `bio-` prefixed skills and run `./install-claude.sh --validate` (or the equivalent for your agent) to check the install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bioskills | Pass | Warn | Warn |
| clawhub-installer | Pass | Pass | Fail |
| bio-single-cell-batch-integration | Pass | Pass | Pass |
| bio-data-visualization-multipanel-figures | Pass | Pass | Pass |
| bio-single-cell-preprocessing | Pass | Pass | Pass |
| bio-pathway-gsea | Pass | Pass | Pass |
| bio-pathway-go-enrichment | Pass | Pass | Pass |
| bio-pathway-enrichment-visualization | Pass | Pass | Pass |
| bio-workflows-scrnaseq-pipeline | Pass | Pass | Pass |
| bio-workflows-rnaseq-to-de | Pass | Pass | Warn |
| bio-single-cell-markers-annotation | Pass | Pass | Pass |
| bio-single-cell-doublet-detection | Pass | Pass | Warn |
| bio-single-cell-clustering | Pass | Pass | Pass |
| bio-single-cell-cell-communication | Pass | Pass | Warn |
| bio-single-cell-multimodal-integration | Pass | Pass | Pass |
| bio-single-cell-cell-annotation | Pass | Pass | Pass |
| bio-pathway-reactome | Pass | Pass | Pass |
| bio-pathway-kegg-pathways | Pass | Pass | Warn |
| bio-data-visualization-heatmaps-clustering | Pass | Pass | Pass |
| bio-single-cell-trajectory-inference | Pass | Pass | Warn |

The sample covers 20 of 96 listings. Almost every sampled skill carries Pass across the Gen Agent Trust Hub and Socket, with a spread of Snyk Warns; the only Fail is on `clawhub-installer`. That installer downloads and installs the full 425-skill set, so review it before running it against a shared machine.

## Limitations

- Snapshot data, verified 2026-12-19: 777 combined installs across 96 indexed listings; 1,256 GitHub stars; MIT license; last pushed 2026-08-15. Counts drift over time.
- The repository is archived: no further updates or fixes are being made, and branching plus self-customization is the documented path forward.
- The skills.sh `bio-` listing names do not match the repo's category directory layout one-to-one; the mapping is by topic.
- `clawhub-installer` carries a Snyk Fail and pulls in the full skill set from ClawHub.
- The skills depend on a large Python and R/Bioconductor toolchain, so environment setup is a prerequisite before any skill produces output.

## Related

- [Casper Marketplace - Workflow Skills Setup Guide](/hermes/skills/catalog/casper-studios-casper-marketplace-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [MayStudios Claude Skills - UE5, llama.cpp and OpenCode](/hermes/skills/catalog/maystudios-unreal-skills-setup)
- [MedSci Skills - Medical Research Agent Skills Setup](/hermes/skills/catalog/medsci-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install by category with `--categories "single-cell,variant-calling"` instead of the full 425-skill set when you only need one domain.
- Run the installer's `--validate` step after any category install to catch incomplete or broken skills.
- Check each skill's version-compatibility note before running its code patterns; the examples are pinned to specific tool versions.
- Prefer the per-stage category skills over the umbrella listing when you know the exact workflow step you need.
- Since the repo is archived, branch and encode your own lab's conventions rather than depending on upstream fixes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
