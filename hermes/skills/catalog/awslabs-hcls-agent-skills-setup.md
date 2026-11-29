---
title: "HCLS Agent Skills - Healthcare and Life Sciences Suite"
description: "awslabs/hcls-agent-skills: 3.7K combined installs. 43 healthcare and life sciences skills for coding, imaging, genomics and drug discovery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/awslabs-hcls-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "healthcare", "life sciences", "genomics"]
---

# HCLS Agent Skills - Setup Guide

**Source:** [awslabs/hcls-agent-skills](https://www.skills.sh/awslabs/hcls-agent-skills) via skills.sh - 3.7K combined installs across 43 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [awslabs/hcls-agent-skills](https://github.com/awslabs/hcls-agent-skills) - 79 stars, MIT-0 license, branch main, last pushed 2026-11-23; 43 skills under `skills/<name>/SKILL.md`, plus an `agents/` config directory, an `eval/` benchmark harness and an `install.sh` launcher.

**Category:** Open-source healthcare and life sciences agent skills - medical coding, risk adjustment, claims analytics, quality measures, genomics, imaging and drug discovery across 13 HCLS domains

**Quality Tier:** 🟡 Yellow - MIT-0 and 79 stars, but three of the 20 sampled listings carry a Warn cell on Snyk (ehr-data-parsing, digital-pathology and claims-analytics); no Fails across the sample.

The HCLS Agent Skills suite is an AWS Labs collection of 43 healthcare and life sciences agent skills published under the Agent Skills open standard and indexed on skills.sh. Each skill is a standalone SKILL.md file that encodes either reasoning methodology (decision frameworks and domain expertise such as ACMG variant classification or HEDIS measure specification) or pipeline instructions (tool-specific commands and code patterns such as GATK4 variant calling or HL7v2 parsing). The README reports a 410-prompt pairwise evaluation in which the skills won 70 to 86 percent of head-to-head comparisons depending on harness.

The suite spans genomics, single-cell analysis, medical imaging, protein structure, pharmacoepidemiology, clinical data, drug discovery, proteomics, multi-omics integration, healthcare operations, regulatory and AWS architecture, and installs across 20+ platforms including Kiro, Amazon Quick, Amazon Bedrock AgentCore, AWS Strands SDK, Claude Code and Codex. The skills.sh index lists 43 skills at 3,654 combined installs.

## Installation

The fastest path installs the whole suite via the vercel-labs skills CLI:

```bash
npx skills add awslabs/hcls-agent-skills
```

For full control, clone the repository and run the bundled installer with a platform target:

```bash
git clone https://github.com/awslabs/hcls-agent-skills.git
cd ./hcls-agent-skills
./install.sh --target <platform>
```

Supported targets include kiro (IDE and CLI), claude-code and quick-desktop; GitHub Copilot, Cursor, Codex and Gemini CLI use the universal `npx skills add .` path, and the AWS Strands SDK loads skills through its AgentSkills plugin. Claude Code users can also install per-project:

```bash
npx skills add awslabs/hcls-agent-skills -a claude-code
```

Skills auto-activate when the agent detects relevant topics in your prompt. In Kiro you can also load a single skill on the fly with `/context add ./hcls-agent-skills/skills/variant-calling/SKILL.md`, or switch to the coordinator agent with `/agent hcls`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| clinical-data-standards | 95 | Reason about clinical terminology standards: MedDRA hierarchy, ICD-10 structure, SNOMED CT and LOINC mapping decisions. |
| ml-researcher | 94 | Design ML experiments for HCLS data: model selection, cross-validation, fairness audits and reporting standards. |
| medical-device-software-compliance | 94 | Reason about SaMD regulatory compliance: IEC 62304 safety classes, FDA 510(k)/De Novo/PMA pathways and SOUP assessment. |
| radiology-preprocessing | 92 | Preprocess MRI and CT volumes: skull stripping, bias field correction, registration and intensity normalization. |
| dicom-processing | 92 | Process DICOM and NIfTI images: conversion, de-identification, anonymization and BIDS organization. |
| ehr-data-parsing | 91 | Parse HL7v2 messages and FHIR R4 resources to extract clinical data in Python. |
| claims-billing-rules | 91 | Reason about CMS billing rules, NCCI edits, modifier usage and fraud-waste-abuse patterns. |
| pharmacoepidemiology | 89 | Design causal drug studies: new-user cohorts, target trial emulation and propensity score methods. |
| pa-clinical-policy | 89 | Evaluate prior authorization policy: step therapy, medical necessity and LCD/NCD coverage rules. |
| imaging-study-design | 89 | Plan imaging studies: preprocessing strategy, biomarker selection and DICOM de-identification risk. |
| edc-data-validation | 89 | Validate clinical trial exports: range checks, SDTM structure and define.xml generation. |
| digital-pathology | 88 | Analyze whole-slide images with TIAToolbox and foundation models such as H-optimus-0. |
| claims-analytics | 88 | Parse X12 837/835 claims, profile providers and detect billing anomalies and duplicates. |
| structure-based-drug-design | 87 | Reason about druggability, docking strategy, scoring functions and virtual screening cascades. |
| rwd-cohort-analysis | 87 | Build real-world data cohorts from claims and EHR data with adherence and survival analysis. |
| risk-adjustment | 87 | Calculate CMS-HCC RAF scores and identify coding gaps with the ICD-10-to-HCC crosswalk. |
| quantitative-proteomics | 87 | Choose LFQ/TMT/DIA strategies, imputation and normalization for proteomics experiments. |
| provider-denial-workup | 87 | Classify claim denials by CARC/RARC code and draft payer-ready appeal letters. |
| multi-omics-integration | 87 | Select an integration strategy for multi-omics data: fusion method, batch correction and partial overlap. |
| molecular-docking | 87 | Run AutoDock Vina docking: receptor and ligand prep, grid box and virtual screening. |

The remaining 23 indexed listings range from 4 to 86 installs.

## Why This Matters for Hermes Agents

HCLS Agent Skills is a reference for how a domain-specific catalog encodes expert methodology rather than tool commands alone: reasoning skills capture multi-step decision chains (ACMG variant classification, target trial emulation, HEDIS specification) while pipeline skills carry reproducible commands and parameter tables (GATK4, RDKit, HL7v2). That two-category split is a useful design pattern for a Hermes builder assembling skills for any regulated or high-stakes domain. The distribution story spans the open Agent Skills standard across 20+ platforms, with an install.sh that symlinks into .claude/skills or copies into ~/.kiro/skills, so one repository reaches many runtimes. The multi-agent mode routes queries to eight domain specialists to keep context bounded, a pattern worth studying for large catalogs. The bundled eval harness is also notable: it measures skill value with pairwise, human-judge comparisons, giving a template for evaluating whether skills actually improve an agent's answers.

## Usage

| You say | What happens |
|---|---|
| "Calculate RAF scores for our Medicare members" | Loads risk-adjustment to apply the ICD-10-to-HCC crosswalk and resolve hierarchies. |
| "Parse this X12 837 claims file and profile the providers" | Loads claims-analytics to parse the file, validate NCCI edits and flag billing outliers. |
| "Convert these DICOM studies to NIfTI and strip burned-in PHI" | Loads dicom-processing to convert, de-identify and organize the images into BIDS. |
| "Is this medical device software a Class II SaMD?" | Loads medical-device-software-compliance to reason through IEC 62304 and the 510(k) pathway. |
| "Design a causal study of this drug from our claims data" | Loads pharmacoepidemiology to set up a new-user active-comparator design and target trial. |
| "Appeal this CO-50 claim denial" | Loads provider-denial-workup to classify the CARC code and draft a payer-ready appeal letter. |

## Verification

Skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/awslabs/hcls-agent-skills/main/skills/clinical-data-standards/SKILL.md
```

After a clone, confirm the catalog and the installer:

```bash
git clone --depth 1 https://github.com/awslabs/hcls-agent-skills.git /tmp/hcls-agent-skills
ls /tmp/hcls-agent-skills/skills/ | wc -l
cat /tmp/hcls-agent-skills/install.sh
```

The skills directory holds 43 skill folders. A few skills ship helper scripts beside their SKILL.md: bioinformatics-on-healthomics and ngs-quality-control add setup and reporting scripts, while variant-calling and rna-seq-analysis add pipeline scripts.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| clinical-data-standards | Pass | Pass | Pass |
| ml-researcher | Pass | Pass | Pass |
| medical-device-software-compliance | Pass | Pass | Pass |
| radiology-preprocessing | Pass | Pass | Pass |
| dicom-processing | Pass | Pass | Pass |
| ehr-data-parsing | Pass | Pass | Warn |
| claims-billing-rules | Pass | Pass | Pass |
| pharmacoepidemiology | Pass | Pass | Pass |
| pa-clinical-policy | Pass | Pass | Pass |
| imaging-study-design | Pass | Pass | Pass |
| edc-data-validation | Pass | Pass | Pass |
| digital-pathology | Pass | Pass | Warn |
| claims-analytics | Pass | Pass | Warn |
| structure-based-drug-design | Pass | Pass | Pass |
| rwd-cohort-analysis | Pass | Pass | Pass |
| risk-adjustment | Pass | Pass | Pass |
| quantitative-proteomics | Pass | Pass | Pass |
| provider-denial-workup | Pass | Pass | Pass |
| multi-omics-integration | Pass | Pass | Pass |
| molecular-docking | Pass | Pass | Pass |

Three of the 20 sampled listings carry a Snyk Warn cell (ehr-data-parsing, digital-pathology and claims-analytics); the other 17 pass all three auditors, and 23 of the 43 indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-11-28: 3,654 combined installs across 43 indexed listings; 79 GitHub stars; MIT-0 license; last pushed 2026-11-23. Counts drift over time.
- Install counts sit in a narrow band (4 to 95) across all 43 listings, so no single skill has broken out; treat this as an early-adoption catalog rather than a widely deployed one.
- The README's domain count is internally inconsistent: the badge says 13 domains while the skill catalog header says 14, so treat the breakdown as approximate.
- Only 20 of the 43 indexed listings carry security verdicts; the other 23 were not sampled.
- The repository disclaimer marks the suite as demonstrative: not for clinical use, not a substitute for professional medical advice, and HIPAA compliance (including a BAA before processing protected health information on AWS) is the customer's responsibility.

## Related

- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup)
- [SciAgent Skills - Bioinformatics & Life Science Suite Setup](/hermes/skills/catalog/jaechang-hits-sciagent-skills-setup)
- [Science Skills - PubMed, arXiv and Lab Data Setup](/hermes/skills/catalog/science-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing: it is a single file with frontmatter plus instructions, so the curl approach gives you the whole skill to review.
- Use `./install.sh --target claude-code` for a symlinked install that picks up updates, and `npx skills add awslabs/hcls-agent-skills` for the universal multi-runtime path.
- Start with one domain (for example genomics or healthcare operations) rather than loading all 43 skills at once, since the multi-agent mode exists to keep context bounded.
- The eval harness under `eval/` is reusable: run `python -m eval.run` to benchmark whether a skill improves your agent's answers before adopting it broadly.
- Because skills auto-activate on trigger phrases, describe the task in natural language and let the agent match the skill rather than invoking names manually.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
