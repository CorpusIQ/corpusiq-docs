---
title: "LabClaw Skills - Biomedical Research Operating Layer"
description: "wu-yc/labclaw: 2.5K combined installs across 96 listings; a 240-skill operating layer for biomedical research, from literature to drug discovery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wu-yc-labclaw-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "biomedical", "drug discovery", "research", "lab automation"]
---

# LabClaw Skills - Setup Guide

**Source:** [wu-yc/labclaw](https://www.skills.sh/wu-yc/labclaw) via skills.sh - 2.5K combined installs across 96 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 1,096 stars, no LICENSE file, `main` branch, last pushed 2026-03-19, skills at `skills/<domain>/<name>/SKILL.md` across bio, general, literature, med, pharma, vision and visualization (247 files).
**Category:** Biomedical research / lab automation skills
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 40 Pass, 10 Warn, 4 Fail.

LabClaw is a skill library, not a monolithic package. It packages 240 production-ready `SKILL.md` files for biomedical AI workflows across biology, lab automation, vision/XR, drug discovery, medicine, data science, literature research and scientific visualization. Each skill teaches an OpenClaw-compatible agent when to use a tool, how to call it, and what output to produce.

The collection is built by researchers at the Le Cong Lab (Stanford) and Mengdi Wang Lab (Princeton) as an operating layer for LabOS, closing the loop between dry-lab reasoning and wet-lab execution. Skills are organized by domain (bio, pharma, med, literature, general, vision, visualization), so a lab can cherry-pick the subfolders that match its workflows instead of installing everything. The skills.sh index lists 96 of the 240 in-repo skills.

## Installation

The README's quick start targets OpenClaw: send the agent a single message to install from GitHub. There is no `npx skills` line in the README; the skills.sh listing command is:

```bash
npx skills add wu-yc/labclaw
```

The OpenClaw quick start from the README is:

```bash
install https://github.com/wu-yc/LabClaw
```

Because it is a folder-based library, you can also copy only the `skills/<domain>/<name>/` directories that match your research, dropping them into any SKILL.md-capable agent's skills path.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gaussian_splatting_scene_description | 38 | Generate natural-language scene descriptions from 3D Gaussian Splatting reconstructions of lab photos or videos. |
| tooluniverse-chemical-safety | 37 | Chemical safety and toxicology assessment via ADMET-AI, CTD and FDA/DrugBank safety data. |
| tooluniverse-drug-research | 32 | Comprehensive drug research reports covering chemistry, pharmacology, targets, trials and safety. |
| citation-management | 32 | Find papers, validate citations and generate BibTeX from Google Scholar and PubMed. |
| tooluniverse-spatial-transcriptomics | 31 | Map gene expression in tissue architecture across 10x Visium, MERFISH and seqFISH platforms. |
| tooluniverse-drug-repurposing | 30 | Find new indications for approved drugs via target, compound and disease strategies. |
| tooluniverse-protein-therapeutic-design | 29 | Design protein binders and enzymes with RFdiffusion, ProteinMPNN and ESMFold. |
| tooluniverse-pharmacovigilance | 29 | Analyze drug safety signals from FDA adverse-event reports with PRR and ROR. |
| tooluniverse-clinical-guidelines | 29 | Search clinical practice guidelines across 12+ sources including NICE, WHO and NCCN. |
| rowan | 29 | Cloud quantum chemistry: pKa prediction, geometry optimization, docking and AI cofolding. |
| biomedical-search | 29 | Combined biomedical search over PubMed, preprints, trials and FDA labels via Valyu. |
| tooluniverse-systems-biology | 28 | Pathway enrichment and systems analysis across Reactome, KEGG and BioModels. |
| tooluniverse-precision-medicine-stratification | 28 | Multi-phase patient stratification with a Precision Medicine Risk Score and treatment algorithm. |
| tooluniverse-gwas-drug-discovery | 28 | Turn GWAS signals into drug targets and repurposing opportunities. |
| scientific-visualization | 28 | Publication-ready multi-panel figures for Nature, Science and Cell formatting. |
| rdkit | 28 | Cheminformatics toolkit for SMILES/SDF, descriptors, fingerprints and substructure search. |
| medchem | 28 | Medicinal chemistry filters: Lipinski, Veber, PAINS and structural alerts. |
| markitdown | 28 | Convert PDF, DOCX, PPTX, XLSX, images, audio and more to Markdown. |
| literature_to_hypothesis | 28 | Extract falsifiable hypotheses from PubMed articles with supporting evidence. |
| drug-labels-search | 28 | Search FDA drug labels with natural-language queries via Valyu. |

The remaining 76 indexed listings range from 24 to 27 installs.

## Why This Matters for Hermes Agents

Biomedical research agents hit the same wall over and over: the tooling (RDKit, scanpy, DrugBank, clinical-trials APIs) is powerful but the "when to use which tool" knowledge is buried in docs. LabClaw externalizes that judgment into per-tool SKILL.md files, each answering when to use the tool, how to call it and what output to produce.

The domain split is what makes it reusable beyond one lab. A drug-discovery agent can load only `skills/pharma/`, a clinical agent only `skills/med/`, and a general data-science agent only `skills/general/`. The skills are self-contained enough to cherry-pick, which matters when the full library is 240 files.

The ToolUniverse-derived skills are the standout layer: they wrap a large AI-scientist tool ecosystem into task-shaped skills like drug-repurposing, pharmacovigilance and precision-medicine stratification, each with a clear trigger and a structured deliverable rather than a bare tool reference. That is the pattern worth copying for any agent that fronts a big internal tool catalog.

## Usage

| You say | What happens |
|---|---|
| "Find drug repurposing candidates for this target" | Loads tooluniverse-drug-repurposing and searches approved drugs for new indications. |
| "Clean up my citations for this manuscript" | Loads citation-management to validate and regenerate BibTeX entries. |
| "Map gene expression in this spatial transcriptomics dataset" | Loads tooluniverse-spatial-transcriptomics for clustering and tissue-architecture mapping. |
| "Run a medicinal-chemistry filter on these compounds" | Loads medchem to apply Lipinski, Veber and PAINS rules. |
| "Make a publication-ready figure for my paper" | Loads scientific-visualization and orchestrates matplotlib/seaborn/plotly with journal styles. |
| "Convert this PDF and DOCX to Markdown" | Loads markitdown to convert office documents, images and audio. |
| "Stratify this patient for precision medicine" | Loads tooluniverse-precision-medicine-stratification and produces a risk score and treatment algorithm. |

## Verification

Confirm a representative skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wu-yc/LabClaw/main/skills/bio/tooluniverse-gwas-drug-discovery/SKILL.md | head -20
```

After installing, list the skills directories and confirm the domain subfolders you need are present, then open one SKILL.md to check its When to Use and Key Capabilities sections.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gaussian_splatting_scene_description | not parsed | not parsed | not parsed |
| tooluniverse-chemical-safety | Pass | Pass | Warn |
| tooluniverse-drug-research | Pass | Pass | Warn |
| citation-management | Pass | Pass | Warn |
| tooluniverse-spatial-transcriptomics | Pass | Pass | Pass |
| tooluniverse-drug-repurposing | Pass | Pass | Warn |
| tooluniverse-protein-therapeutic-design | Pass | Pass | Pass |
| tooluniverse-pharmacovigilance | Pass | Pass | Warn |
| tooluniverse-clinical-guidelines | Pass | Pass | Warn |
| rowan | Pass | Pass | Fail |
| biomedical-search | Pass | Pass | Fail |
| tooluniverse-systems-biology | Pass | Pass | Warn |
| tooluniverse-precision-medicine-stratification | Pass | Pass | Fail |
| tooluniverse-gwas-drug-discovery | Pass | Pass | Pass |
| scientific-visualization | Pass | Pass | Pass |
| rdkit | Warn | Pass | Pass |
| medchem | Pass | Pass | Pass |
| markitdown | Warn | Pass | Warn |
| literature_to_hypothesis | not parsed | not parsed | not parsed |
| drug-labels-search | Pass | Pass | Fail |

The sample covers 20 of 96 indexed listings: 40 Pass, 10 Warn and 4 Fail verdicts, plus two skills (gaussian_splatting_scene_description and literature_to_hypothesis) carrying `not parsed` across all three scanners. The four Fails sit on Snyk (rowan, biomedical-search, tooluniverse-precision-medicine-stratification and drug-labels-search); most remaining skills pass or warn only. The collection is large and heterogeneous, so review any individual SKILL.md and its tool dependencies before use.

## Limitations

- Snapshot data, verified 2026-12-19: 2,532 combined installs across 96 indexed listings; 1,096 GitHub stars; no LICENSE file; last pushed 2026-03-19. Counts drift over time.
- The README and a license badge cite MIT, but GitHub metadata reports no LICENSE file in the tree; confirm the license before redistributing.
- The skills.sh index lists 96 listings while the repo ships 240 SKILL.md files, so install counts only reflect the most-installed subset.
- Some skills duplicate across domains (scientific-visualization appears under both general and visualization), and the index names do not always match tree paths exactly.
- The quick-start `install` command is OpenClaw-specific; other agents use the skills.sh listing or copy skill folders manually.

## Related

- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)
- [ToolUniverse Science Skills - 242 Tools for Agents](/hermes/skills/catalog/tooluniverse-science-skills-setup)
- [Scientific Skills - Literature Search Suite Setup](/hermes/skills/catalog/yorkeccak-scientific-skills-setup)
- [Qinyan Academic Skills - Research Library Setup](/hermes/skills/catalog/qinyan-academic-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Cherry-pick domain subfolders (pharma, med, literature) instead of installing all 240 skills at once.
- Use scientific-visualization as the meta-skill for journal figures; reach for seaborn or plotly directly for quick exploration.
- Prefer datamol for standard RDKit workflows and rdkit only when you need advanced control or custom sanitization.
- Read the When to Use section of each SKILL.md before invoking it; the triggers are specific and prevent tool misuse.
- The README is bilingual (English and Simplified Chinese); either version documents the same library.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
