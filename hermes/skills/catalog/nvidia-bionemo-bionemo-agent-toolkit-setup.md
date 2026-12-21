---
title: "NVIDIA BioNeMo Agent Toolkit - Life Science Skills Setup"
description: "nvidia-bionemo/bionemo-agent-toolkit: 8.5K combined installs across 54 listings; protein folding, docking, generative chemistry and genomics skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nvidia-bionemo-bionemo-agent-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "life sciences", "protein", "drug discovery", "genomics"]
---

# NVIDIA BioNeMo Agent Toolkit - Setup Guide

**Source:** [nvidia-bionemo/bionemo-agent-toolkit](https://www.skills.sh/nvidia-bionemo/bionemo-agent-toolkit) via skills.sh - 8.5K combined installs across 54 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 549 stars, NOASSERTION license, `main` branch, last pushed 2026-12-09, skills under `nim-skills/`, `library-skills/`, `open-models-skills/` and the generated `skills/bionemo-agent-toolkit/skills/` aggregate (1,885 files).
**Category:** Life sciences / drug discovery and genomics agent skills
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 56 Pass, 3 Warn, 1 Fail.

NVIDIA BioNeMo Agent Toolkit turns any coding or scientific agent into a life science specialist. It packages a decade of NVIDIA life science models, libraries and tools as callable agent skills covering protein folding, molecular docking, generative chemistry, genomics analysis and protein design.

Each skill ships a SKILL.md with structured instructions plus references and scripts to select a tool, prepare inputs, run it, inspect outputs and explain results. The 54 indexed listings span three layers: NVIDIA NIM microservices (Boltz2, DiffDock, Evo 2, GenMol, MolMIM, MSA-Search, OpenFold2/3, ProteinMPNN, RFDiffusion), open-model workflows (Proteina-Complexa, KERMT, CodonFM, RFD4-Proteina) and library skills (Parabricks, nvMolKit, cuEquivariance, cuPotential).

## Installation

The README installs skills with the skills CLI. The interactive command is:

```bash
npx skills add NVIDIA-BioNeMo/bionemo-agent-toolkit
```

Non-interactive variants select one skill or a target agent:

```bash
npx skills add NVIDIA-BioNeMo/bionemo-agent-toolkit --skill boltz2-nim --yes
npx skills add NVIDIA-BioNeMo/bionemo-agent-toolkit --skill boltz2-nim --agent claude-code
npx skills add NVIDIA-BioNeMo/bionemo-agent-toolkit --skill boltz2-nim --agent codex
```

`--list` browses the catalog without installing. The repo also ships self-hosted plugin marketplaces for Codex (`.agents/plugins/marketplace.json`) and Claude Code (`.claude-plugin/marketplace.json`), so the `bionemo-agent-toolkit` plugin installs through each agent's native plugin flow. Hosted NIM skills need an `NGC_API_KEY` in the invoking shell.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| boltz2-nim | 371 | Biomolecular structure prediction and binding affinity via the Boltz2 NIM. |
| diffdock-nim | 291 | Molecular docking: predict small-molecule binding poses against protein targets. |
| drug-discovery-pipeline | 287 | End-to-end virtual screening: GenMol generation, DiffDock docking, Boltz2 affinity. |
| genmol-nim | 282 | De novo molecule generation, scaffold decoration and lead optimization. |
| msa-search-nim | 278 | Multiple sequence alignments via the ColabFold MSA-Search NIM. |
| openfold3-nim | 273 | Biomolecular complex structure prediction via the OpenFold3 NIM. |
| rfdiffusion-nim | 267 | De novo protein backbone and binder design via the RFDiffusion NIM. |
| molmim-nim | 266 | Latent-space small-molecule generation and optimization via MolMIM. |
| evo2-nim | 266 | DNA sequence generation and analysis via the Evo 2 NIM. |
| proteinmpnn-nim | 265 | Inverse folding: design sequences for a target backbone via ProteinMPNN. |
| msa-structure-prediction-pipeline | 260 | MSA-Search to OpenFold3 structure prediction pipeline. |
| nvmolkit-usage | 255 | GPU-accelerated RDKit fingerprints, similarity, conformers and clustering. |
| genomics-workflow-acceleration | 254 | Accelerate genomics workflows with NVIDIA Parabricks on GPUs. |
| openfold2-nim | 249 | Monomer protein structure prediction via the OpenFold2 NIM. |
| complexa-design | 249 | Proteina-Complexa end-to-end de novo binder design pipeline. |
| complexa-evaluate-pdbs | 247 | Evaluate a folder of PDB designs with refolding and metrics. |

The remaining 38 indexed listings range from 14 to 246 installs.

## Why This Matters for Hermes Agents

Life science agents fail when they pick the wrong model or hand-roll a fragile pipeline. BioNeMo wraps each NVIDIA service behind a skill that knows its endpoints, parameters and output artifacts, so a Hermes agent can run a hosted NIM call or a local Docker container without memorizing the API.

The two meta-skills matter most for builders. drug-discovery-pipeline chains GenMol to DiffDock to Boltz2 into one screening run, and msa-structure-prediction-pipeline chains MSA-Search to OpenFold3, so a single request can drive a multi-step scientific workflow with per-stage artifacts.

The skills are explicit about data boundaries: hosted NIM calls transmit molecules, sequences and alignments to NVIDIA endpoints, and each skill documents the local Docker route for confidential or proprietary inputs. For a publisher building scientific agents, that distinction between hosted and local inference is the difference between a demo and a production tool.

## Usage

| You say | What happens |
|---|---|
| "Dock this SMILES string against my protein target" | diffdock-nim runs DiffDock and returns ranked poses with confidence scores. |
| "Generate drug candidates and screen them against this target" | drug-discovery-pipeline chains GenMol, DiffDock and Boltz2 into one screening run. |
| "Fold this protein sequence using an MSA" | msa-structure-prediction-pipeline runs MSA-Search then OpenFold3. |
| "Design a binder for PDL1" | complexa-design drives the Proteina-Complexa de novo binder pipeline. |
| "Accelerate my GATK workflow on GPU" | genomics-workflow-acceleration maps pipeline steps to Parabricks. |
| "Set up Proteina-Complexa on this machine" | complexa-setup runs init, downloads weights and validates the environment. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nvidia-bionemo/bionemo-agent-toolkit/main/skills/bionemo-agent-toolkit/skills/boltz2-nim/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/nvidia-bionemo/bionemo-agent-toolkit/main/nim-skills/boltz2-nim/SKILL.md | head -12
```

After installing, confirm the skill is reachable in the agent skills directory, and set `NGC_API_KEY` in the shell (read the variable name only, never echo the value) before any hosted NIM call.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| boltz2-nim | Pass | Pass | Pass |
| diffdock-nim | Pass | Pass | Pass |
| drug-discovery-pipeline | Pass | Pass | Pass |
| genmol-nim | Pass | Pass | Pass |
| msa-search-nim | Pass | Pass | Pass |
| openfold3-nim | Pass | Pass | Pass |
| rfdiffusion-nim | Pass | Pass | Pass |
| molmim-nim | Pass | Pass | Pass |
| evo2-nim | Pass | Pass | Pass |
| proteinmpnn-nim | Pass | Pass | Fail |
| msa-structure-prediction-pipeline | Pass | Pass | Warn |
| nvmolkit-usage | Pass | Pass | Pass |
| genomics-workflow-acceleration | Pass | Pass | Pass |
| openfold2-nim | Pass | Pass | Pass |
| complexa-design | Pass | Pass | Pass |
| complexa-evaluate-pdbs | Pass | Pass | Pass |
| parabricks | Pass | Pass | Pass |
| kermt-infer | Pass | Pass | Pass |
| kermt-embed | Warn | Pass | Warn |
| complexa-setup | Pass | Pass | Pass |

The sample covers 20 of 54 indexed listings: 56 Pass, 3 Warn and 1 Fail across three scanners. The single Fail is proteinmpnn-nim on Snyk, and kermt-embed carries the only Gen Agent Trust Hub Warn plus a Snyk Warn. The hosted NIM skills send inputs and the API key to NVIDIA endpoints, so review the request scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 8,530 combined installs across 54 indexed listings; 549 GitHub stars; NOASSERTION license; last pushed 2026-12-09. Counts drift over time.
- The GitHub license field reads NOASSERTION; the README instead lays out Apache-2.0 for source code, CC-BY-4.0 for skills and docs, and BSD-3-Clause for the imported RFD4-Proteina Rosetta helpers. Consult each skill's references and NOTICE.
- Hosted NIM calls transmit molecules, sequences and MSA alignments plus your NGC_API_KEY to NVIDIA-hosted endpoints on every call; use the local Docker NIM route for confidential or proprietary data.
- Several skills need a GPU and a local NIM deployment; the RFD4-Proteina open-model skills require a separate RFProteina model checkout.
- The install index carries 54 listings while the generated aggregate lives under `skills/bionemo-agent-toolkit/skills/`; individual skills also appear under `nim-skills/`, `library-skills/` and `open-models-skills/`.

## Related

- [Bailian CLI - Alibaba Model Studio Agent Skills Setup](/hermes/skills/catalog/modelstudio-cli-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)
- [AgentMail Skills - Agent Email Inbox Setup](/hermes/skills/catalog/agentmail-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read each NIM skill's `references/` files (api.md, examples.md, parameters.md) before calling; the skill treats them as the source of truth.
- For confidential data, prefer the local Docker NIM route over the hosted API; every skill documents both.
- Use `npx skills add NVIDIA-BioNeMo/bionemo-agent-toolkit --list` to browse all 54 skills before installing.
- Reach for a single NIM skill for one-service requests and the meta-skills (drug-discovery-pipeline, msa-structure-prediction-pipeline) for multi-step workflows.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
