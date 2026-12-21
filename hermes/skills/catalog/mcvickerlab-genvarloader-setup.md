---
title: "GenVarLoader - Genomics Dataloader Skill Setup"
description: "mcvickerlab/genvarloader: 0.2K combined installs across 1 listing; a dataloader for applying sequence models to personalized genomics."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mcvickerlab-genvarloader-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "genomics", "bioinformatics", "dataloader", "machine learning"]
---

# GenVarLoader - Setup Guide

**Source:** [mcvickerlab/genvarloader](https://www.skills.sh/mcvickerlab/genvarloader) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 32 stars, MIT license, `main` branch, last pushed 2026-12-18, one skill at `skills/genvarloader/SKILL.md` alongside a Rust core and Python package (860 files).
**Category:** Bioinformatics and genomics dataloader for sequence models
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

GenVarLoader (gvl) is a fast, memory-efficient data structure for training sequence models on genetic variation. It prepares VCF, PGEN and genoray .svar variant sources, writes them with gvl.write, and configures gvl.Dataset for haplotypes, reference, annotated or variants output modes, with BigWig and Table track support. The repo ships one skill that wraps the library's own workflow.

The library is built for scale: it avoids writing sequences to disk (saving over 2,000x storage versus bcftools consensus), generates haplotypes up to 1,000 times faster than reading FASTA, and supports indels with track realignment. A Rust core parallelizes the hot paths with rayon, and an optional GPU path builds variant windows, flank tokens and haplotypes from a 2-bit packed reference.

## Installation

The library installs via pip; the README carries no `npx skills` line, so the skills.sh listing command is `npx skills add mcvickerlab/genvarloader`:

```bash
pip install genvarloader
```

For GPU variant windows and haplotypes, add the optional extra (`pip install genvarloader[gpu]`), which pulls torch and triton. To write tracks from figwig files, use `pip install 'genvarloader[figwig]'`. Prebuilt wheels cover Linux and macOS; other platforms build from source, which needs a Rust toolchain, a C compiler and libclang. No separate htslib install is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| genvarloader | 169 | Prepare VCF/PGEN/SVAR variant sources with bcftools/plink2, call gvl.write and configure gvl.Dataset for haplotype, reference, annotated or variants output modes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Training a sequence model on human genetic variation fails at the data layer: personalized genomes are huge, and naive materialization (writing each individual's genome to FASTA) explodes storage. GenVarLoader solves that with a dataloader that materializes sequences only on demand, which is why the library advertises a 2,000x storage saving and sub-FASTA read times.

The skill wraps the library's exact workflow, so an agent does not improvise the pipeline. It knows the bcftools normalization and plink2 conversion steps, the gvl.write call, and which output mode to configure. Multiallelic PGEN is rejected at construction, so the agent must normalize inputs first, and the skill encodes that constraint rather than letting the agent discover it the hard way.

For a builder integrating scientific tooling, the useful pattern is the library-plus-skill pairing: the Rust core does the heavy lifting, the Python API exposes the modes, and a thin skill encodes the correct invocation order and the gotchas. It is a clean division between "what the code does" and "how to use it correctly".

## Usage

| You say | What happens |
|---|---|
| "Build a dataset from these VCFs" | The skill prepares sources with bcftools/plink2 and calls gvl.write. |
| "Train a DNA language model on variation" | It configures gvl.Dataset with haplotypes for training sequence models. |
| "Attach BigWig tracks to my dataset" | It attaches BigWig or Table tracks and picks insertion-fill strategies for indels. |
| "Stream haplotypes without writing to disk" | gvl.StreamingDataset reads straight from VCF/BCF, PGEN or .svar stores. |
| "Build variant windows on the GPU" | The gpu extra builds variant windows, flank tokens and haplotypes from a 2-bit packed reference. |

## Verification

Confirm the skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mcvickerlab/genvarloader/main/skills/genvarloader/SKILL.md | head -12
```

The library's own documentation lives at genvarloader.readthedocs.io, and the skill's SKILL.md points at the write, dataset and streaming APIs it wraps.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| genvarloader | Pass | Pass | Pass |

The single sampled skill passes all three scanners. The code executes a Rust extension and reads VCF/BCF directly, so pin the wheel version and review the source if your data is sensitive; the skill itself is an instruction file with no runtime of its own.

## Limitations

- Snapshot data, verified 2026-12-21: 169 combined installs across 1 indexed listing; 32 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The skill is a thin wrapper around the pip package; it documents the library workflow rather than adding new capability.
- GPU paths need the optional extra, which pulls torch and triton, and a compatible CUDA setup.
- Streaming PGEN requires plink2-produced file sets built from bcftools-normalized input; multiallelic PGEN is rejected.

## Related

- [NVIDIA BioNeMo Agent Toolkit - Life Science Skills Setup](/hermes/skills/catalog/nvidia-bionemo-bionemo-agent-toolkit-setup)
- [bioSkills - Bioinformatics Agent Skills Setup](/hermes/skills/catalog/gptomics-bioskills-setup)
- [Science Skills - PubMed, arXiv and Lab Data Setup](/hermes/skills/catalog/science-skills-setup)
- [LabClaw Skills - Biomedical Research Operating Layer](/hermes/skills/catalog/wu-yc-labclaw-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer gvl.StreamingDataset when iterating VCF/BCF to skip the write step and the on-disk dataset.
- Normalize VCFs with bcftools before converting with plink2; multiallelic PGEN is rejected at construction.
- Tune the Rust worker count with GVL_NUM_THREADS instead of adding Python threads.
- Install the gpu extra only when you need GPU variant windows; it pulls heavy torch and triton dependencies.
- Keep docs/source/api.md in sync with `__all__` if you extend the library; CI enforces the API reference.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
