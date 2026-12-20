---
title: "Lightning AI Skills - Cloud Platform Setup Guide"
description: "lightning-ai/skills: 0.7K combined installs across 11 listings; skills teaching agents to run Studios, jobs and billing on the Lightning AI platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lightning-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "gpu", "mlops", "cloud", "lightning ai"]
---

# Lightning AI Skills - Setup Guide

**Source:** [lightning-ai/skills](https://www.skills.sh/lightning-ai/skills) via skills.sh - 0.7K combined installs across 11 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 9 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-09, skills at the repo root (lightning-studios/SKILL.md, lightning-jobs/SKILL.md and so on) plus a `.claude-plugin/` and a `hooks/` directory (71 files).
**Category:** Cloud GPU platform / MLOps
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 30 Pass, 3 Warn, 0 Fail.

Lightning AI Skills teaches AI coding agents how to use the Lightning AI platform: GPU Studios, batch jobs, pipelines, LitData dataset workflows, model deployments, code-execution sandboxes, the LLM gateway, durable shareable artifact links, up-front cost estimates, and billing. The skills target Claude Code, Codex, Cursor and any agent that reads the SKILL.md format.

The suite is a thin but well-organized layer over the `lightning` CLI and the `lightning-sdk` Python package. Platform skills use the CLI (with a `lightning api` escape hatch for raw REST), while the LitData skill uses `litdata` and PyTorch. Local dataset processing needs no Lightning account; everything cloud-side does.

## Installation

The README installs through the skills.sh CLI:

```bash
npx skills add Lightning-AI/skills
```

Install every skill for one agent without prompts (swap codex for your agent):

```bash
npx skills add Lightning-AI/skills --agent codex --skill '*' --global --yes
```

Or a single skill:

```bash
npx skills add Lightning-AI/skills -s lightning-sandboxes
```

The repo is also a Claude Code plugin marketplace:

```bash
claude plugin marketplace add Lightning-AI/skills
claude plugin install lightning@lightning-ai
```

The README warns against `--all`, which selects every skill and every agent on the machine. Prerequisites are Python 3.11 or newer and a Lightning AI account for cloud operations: run `lightning login` on your machine, set `LIGHTNING_API_KEY` for headless or CI use, or do nothing inside a Studio.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lightning-studios | 90 | Creating, starting, stopping and managing cloud GPU Studios; SSH and file transfer. |
| lightning-artifacts | 90 | Publishing a file to a durable, public lightning.ai/artifacts/ link; listing and revoking shares. |
| lightning-jobs | 88 | Launching and monitoring batch jobs with a live progress bar, logs and multi-machine training. |
| lightning-sandboxes | 87 | Running code in isolated ephemeral VMs with Docker and public port URLs. |
| lightning-deployments | 87 | Deploying containers and vLLM models behind autoscaled HTTPS endpoints. |
| lightning-cost-estimation | 86 | Quoting GPU/CPU costs across clouds before a training, fine-tune or serving run. |
| lightning-llm-gateway | 85 | Calling hosted LLMs (OpenAI, Anthropic, open weights) through the models API. |
| lightning-litdata | 32 | Preprocessing and streaming training datasets with LitData. |
| lightning-billing | 32 | Reading credit balances, spend reports and plan limits; transferring credits. |
| lightning-pipelines | 31 | Building and scheduling dependent CPU/GPU jobs and recurring training. |
| lightning-blog | 31 | Publishing blog content (indexed listing; see Limitations). |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

GPU work is where agents are most likely to burn money by accident. These skills encode the guardrails a naive agent lacks: ask before anything that spends money or makes something public, prefer the documented SDK surface, and never guess the organization or teamspace when more than one is available.

The platform coverage is genuinely one-stop. An agent can quote a training run's cost before starting it, launch the job with a live progress bar, publish the result as a durable link, and then read the spend report, all through one CLI. That closes the loop from estimate to artifact to bill in a way most cloud SDKs leave scattered across consoles.

The scan record is clean, with no Fails across the sampled skills, and the repo ships its own conventions and a CONTRIBUTING guide for adding skills, which signals a maintained project rather than a one-off dump.

## Usage

| You say | What happens |
|---|---|
| "What would it cost to train this on 32 H100 nodes for 2 weeks?" | lightning-cost-estimation sizes the hardware and quotes the run with spot rates. |
| "Launch this training job and show me progress" | lightning-jobs starts the job and renders a live progress bar with ETA and setback tracking. |
| "Share this report as a link" | lightning-artifacts publishes the file and returns a permanent public URL. |
| "Deploy this vLLM model behind an API" | lightning-deployments runs the model behind an autoscaled HTTPS endpoint. |
| "Run this untrusted script safely" | lightning-sandboxes executes it in an isolated ephemeral VM. |
| "Where did our credits go last month?" | lightning-billing breaks down spend by resource type, user and teamspace. |

## Verification

Confirm two representative skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Lightning-AI/skills/main/lightning-studios/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Lightning-AI/skills/main/lightning-jobs/SKILL.md | head -12
```

After installing, run `lightning login` (or set `LIGHTNING_API_KEY`) and confirm the `lightning` CLI is on your `PATH`; the skills use it from the current environment and install or upgrade `lightning-sdk` if it is missing or too old.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lightning-studios | Pass | Pass | Pass |
| lightning-artifacts | Pass | Pass | Pass |
| lightning-jobs | Pass | Pass | Warn |
| lightning-sandboxes | Pass | Pass | Pass |
| lightning-deployments | Pass | Pass | Pass |
| lightning-cost-estimation | Pass | Pass | Pass |
| lightning-llm-gateway | Pass | Pass | Pass |
| lightning-litdata | Pass | Pass | Pass |
| lightning-billing | Pass | Pass | Warn |
| lightning-pipelines | Pass | Pass | Pass |
| lightning-blog | Pass | Pass | Warn |

The sample covers 11 of 11 indexed listings. Gen Agent Trust Hub and Socket pass all 11, and the only flags are three Snyk Warns on lightning-jobs, lightning-billing and lightning-blog. The skills create real billed resources on your Lightning AI account, so the account-level responsibility stays with you.

## Limitations

- Snapshot data, verified 2026-12-19: 739 combined installs across 11 indexed listings; 9 GitHub stars; Apache-2.0 license; last pushed 2026-12-09. Counts drift over time.
- The lightning-blog listing appears in the install index and security sample but has no SKILL.md in the current tree; treat it as index-only until a release restores it.
- Every cloud operation spends money or creates public resources; the skills ask before doing so, but you remain responsible for what runs under your account.
- The install base is small (every listing is under 100 installs), so the skills have little community validation beyond the Lightning AI team itself.
- Local LitData processing needs no account, but everything else requires a Lightning AI account and a signed-in CLI.

## Related

- [AWS Agent Plugins - Official AWS Plugin Suite Setup](/hermes/skills/catalog/aws-agent-plugins-setup)
- [DDC Construction Skills - BIM and Cost Takeoff Setup](/hermes/skills/catalog/ddc-construction-skills-setup)
- [Microsoft Fabric Skills - Power BI Agent Suite](/hermes/skills/catalog/microsoft-fabric-skills-setup)
- [ModelStudio Skills - Alibaba Video and Data Tools](/hermes/skills/catalog/modelstudio-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install per skill with `-s lightning-sandboxes` rather than `--all`, which grabs every skill and every agent on the machine.
- Set `LIGHTNING_API_KEY` (and optionally `LIGHTNING_USER_ID`) in headless and CI environments where browser login is impossible.
- Quote the run first with lightning-cost-estimation before committing to a job or deployment.
- Inside a Studio, no login is needed; the agent is already signed in.
- Use `lightning api <endpoint>` when the CLI does not wrap what you need, rather than hand-rolling REST calls.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
