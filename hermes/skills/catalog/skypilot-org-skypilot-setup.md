---
title: "SkyPilot - AI Compute Platform Skill Setup"
description: "skypilot-org/skypilot: 0.2K combined installs across 1 listing; run, manage and scale AI workloads on clouds, Kubernetes and Slurm."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skypilot-org-skypilot-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "gpu compute", "kubernetes", "ai infrastructure"]
---

# SkyPilot - Setup Guide

**Source:** [skypilot-org/skypilot](https://www.skills.sh/skypilot-org/skypilot) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 11,008 stars, Apache-2.0 license, `master` branch, last pushed 2026-12-24, `agent/skills/skypilot/SKILL.md` with reference docs under `agent/skills/skypilot/references/`, 3,081 files.
**Category:** AI compute orchestration across clouds, Kubernetes and Slurm
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

SkyPilot is the AI compute platform that turns fragmented GPU, TPU and CPU capacity across 25+ clouds, Kubernetes and Slurm into one interface. The agent skill lives under `agent/skills/skypilot/` and teaches an agent to launch cloud VMs, Kubernetes pods and Slurm jobs, train or fine-tune models, deploy inference servers with autoscaling, use spot instances, and compare GPU prices across clouds.

The skill is one part of a large platform: SkyPilot itself installs with uv or pip, and the skill is added separately by following the agent install guide. The repo's `master` branch is the source of truth for both.

## Installation

SkyPilot installs with uv (pip and source installs are also supported):

```bash
uv pip install "skypilot[kubernetes,aws,gcp,azure,oci,nebius,lambda,runpod,fluidstack,paperspace,cudo,ibm,scp,seeweb,shadeform,verda]"
```

In Claude Code, install the skill through the plugin marketplace:

```bash
claude plugin marketplace add skypilot-org/skypilot
claude plugin install skypilot@skypilot
```

For other agents, clone the repo and symlink the skills directory:

```bash
mkdir -p ~/.agents
git clone https://github.com/skypilot-org/skypilot.git ~/.agents/.skypilot
mkdir -p ~/.agents/.skills
ln -s ~/.agents/.skypilot/agent/skills ~/.agents/.skills/skypilot
```

Restart the agent if the skill is not available after install, then ask it to bootstrap skypilot. Update with `git pull origin master` inside the clone.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| skypilot | 174 | Launch cloud VMs, Kubernetes pods and Slurm jobs for GPU, TPU and CPU workloads, train or fine-tune models, deploy inference servers, use spot instances and compare GPU prices across clouds. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Compute is the other half of an agent's job, and SkyPilot gives it one declarative interface for it. A task YAML states resource requirements, data to sync, setup commands and run commands, and SkyPilot finds the cheapest available infrastructure and provisions it with auto-failover. That lets a Hermes agent launch training or serving jobs without hardcoding a cloud provider.

For builders running their own clusters, the skill covers Kubernetes and Slurm alongside public clouds, including migrating existing Slurm workloads by converting sbatch scripts and salloc sessions into SkyPilot task YAMLs. The skill's reference docs walk through YAML spec, CLI, Python SDK, REST API and troubleshooting.

Cost control is built in: spot and preemptible instances, autostop for idle resources, and the ability to compare GPU prices across providers before launching. That matters when a job is long or expensive.

## Usage

| You say | What happens |
|---|---|
| "Launch an 8xA100 job on the cheapest cloud" | Writes a task YAML and runs sky launch with auto-failover. |
| "Fine-tune Llama on cloud GPUs" | Launches a training task with the right accelerators and syncs the workdir. |
| "Deploy vLLM with autoscaling" | Writes a serve spec and runs sky serve with autoscaling. |
| "Migrate this sbatch script to SkyPilot" | Converts the Slurm script into a task YAML and maps directives. |
| "Compare GPU prices across clouds" | Uses sky show-gpus and optimizer to compare providers. |
| "Debug a failed task" | Reads job logs and investigates the failure through the skill references. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/skypilot-org/skypilot/master/agent/skills/skypilot/SKILL.md | head -8
```

After the plugin or symlink install, confirm the agent can see the skypilot skill and ask it to bootstrap skypilot.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| skypilot | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass and 1 Warn across the three scanners. The Warn cell lands in Snyk. SkyPilot launches resources inside your own cloud accounts and VPCs, so review cloud permissions before granting the agent access.

## Limitations

- Snapshot data, verified 2026-12-24: 174 combined installs across 1 indexed listing; 11,008 GitHub stars; Apache-2.0; last pushed 2026-12-24. Counts drift over time.
- The indexed listing counts only the agent skill; SkyPilot the platform installs separately and carries its own much larger footprint (3,081 files).
- The repo targets the `master` branch, not `main`, so keep `master` in any raw URL.
- Launching GPU instances needs cloud access and quotas; the README notes GPU access is required for the examples.
- The skill sends no data to a third party, but jobs run in your own cloud accounts, so credentials and quotas are your responsibility.

## Related

- [Base44 Skills - AI App Builder Platform Suite Setup](/hermes/skills/catalog/base44-skills-setup)
- [Beagle Skills - Agent Skill Marketplace Setup](/hermes/skills/catalog/beagle-setup)
- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup)
- [Factorial Code Skills - Setup Guide](/hermes/skills/catalog/factorial-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install SkyPilot with the cloud extras you actually use; the full extras list is large.
- Run `sky launch` on a small task first to confirm cloud access and quotas before a big job.
- Use `sky show-gpus` and the optimizer to compare prices before committing to a provider.
- Keep the repo on `master` and update the skill with `git pull origin master`.
- Ask the agent to bootstrap skypilot after install so it loads the skill references.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
