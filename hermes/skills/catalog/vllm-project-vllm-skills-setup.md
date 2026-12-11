---
title: "vLLM Skills - Deployment and Benchmarking Setup"
description: "vllm-project/vllm-skills: 1.3K combined installs across 6 indexed listings; deploy and benchmark vLLM serving endpoints."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vllm-project-vllm-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "vllm", "llm serving", "benchmarking"]
---

# vLLM Skills - Setup Guide

**Source:** [vllm-project/vllm-skills](https://www.skills.sh/vllm-project/vllm-skills) via skills.sh - 1.3K combined installs across 6 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [vllm-project/vllm-skills](https://github.com/vllm-project/vllm-skills), 107 stars, Apache-2.0 license, branch main, last pushed 2026-04-03, not archived. Skills live under plugins/vllm-skills/skills/ as six SKILL.md files with a Claude Code plugin marketplace manifest.

**Category:** LLM serving: deploy and benchmark vLLM inference endpoints with Docker, Kubernetes, or the OpenAI-compatible API.

**Quality Tier:** 🟡 Beta. All 6 listings sampled with no Fail cells; vllm-deploy-docker carries a Snyk Warn and vllm-deploy-k8s a Gen Agent Trust Hub Warn; Apache-2.0 licensed.

vLLM is a high-throughput LLM inference server, and this repository packages the operational skills for standing it up and measuring it. Six skills split cleanly into two jobs: three deployment skills (vllm-deploy-docker, vllm-deploy-k8s, vllm-deploy-simple) and three benchmarking skills (vllm-bench-serve, vllm-prefix-cache-bench, vllm-bench-random-synthetic). Each skill is a self-contained directory following the Anthropic SKILL.md specification, and the repository is installable as a Claude Code plugin marketplace.

The deployment skills cover the range from a one-command quickstart to production-shaped targets: vllm-deploy-simple gets a model serving with the OpenAI API fast, vllm-deploy-docker handles NVIDIA GPU images from pre-built or source, and vllm-deploy-k8s adds health probes and a service manifest for Kubernetes. The benchmarking skills measure throughput, TTFT, and TPOT against your own or synthetic workloads, including a dedicated skill for automatic prefix caching efficiency.

## Installation

The README documents a Claude Code plugin marketplace install and a manual copy; the skills.sh index adds the generic installer:

```shell
/plugin marketplace add vllm-project/vllm-skills
/plugin install vllm-skills@vllm-skills
```

Manual copy into Claude Code:

```bash
git clone https://github.com/vllm-project/vllm-skills.git
cd vllm-skills
cp -r plugins/vllm-skills/skills/vllm-deploy-simple ~/.claude/skills/
```

Or install through skills.sh:

```bash
npx skills add vllm-project/vllm-skills
```

Once installed, invoke a skill with a slash command such as /vllm-deploy-simple, or ask in natural language.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vllm-deploy-docker | 267 | Deploy vLLM with Docker (pre-built or build-from-source) with NVIDIA GPU support. |
| vllm-bench-serve | 258 | Benchmark vLLM or OpenAI-compatible endpoints with vllm bench serve. |
| vllm-deploy-simple | 243 | Quick install and deploy vLLM, serve a simple LLM, and test the OpenAI API. |
| vllm-prefix-cache-bench | 201 | Benchmark automatic prefix caching hit rate and repeated-prompt efficiency. |
| vllm-bench-random-synthetic | 186 | Run synthetic performance benchmarks for throughput, TTFT, and TPOT. |

The remaining indexed listing (vllm-deploy-k8s) holds 179 installs.

## Why This Matters for Hermes Agents

Serving and benchmarking an LLM is full of hidden knobs (GPU flags, request-rate controls, tokenizer and pooling backends) that an agent will get wrong without a reference. These skills give the agent the vLLM-specific commands and templates instead, so a deploy request lands on a working server with the OpenAI-compatible API rather than a broken pod. The benchmarking side is the less obvious asset: measuring TTFT, TPOT, and prefix-cache hit rate turns "is this model fast enough" into numbers the agent can report and compare, which is the step most agents skip. The Kubernetes skill ships a ready deployment and service manifest with health probes, so the agent applies a template that already handles GPU scheduling and liveness instead of authoring YAML from scratch. For a Hermes builder, this is a compact, single-purpose suite with an Apache-2.0 license and clean verdicts, held back only by a stale last push (April 2026) and two Warn cells worth a glance before production.

## Usage

| You say | What happens |
|---|---|
| Deploy vLLM with Qwen2.5-1.5B-Instruct on port 8000 | vllm-deploy-simple installs vLLM, serves the model, and tests the OpenAI API. |
| Deploy vLLM on my Kubernetes cluster | vllm-deploy-k8s applies a GPU deployment with health probes and the OpenAI-compatible endpoint. |
| Build vLLM from source in Docker | vllm-deploy-docker builds an NVIDIA GPU image and runs the server. |
| Benchmark my serving endpoint | vllm-bench-serve runs throughput and latency tests against the endpoint. |
| Measure prefix caching hit rate | vllm-prefix-cache-bench benchmarks repeated-prompt caching efficiency. |
| Quick benchmark without downloading data | vllm-bench-random-synthetic runs synthetic workloads for TTFT and TPOT. |

## Verification

```bash
npx skills add vllm-project/vllm-skills
npx skills list | grep vllm
curl -sL https://raw.githubusercontent.com/vllm-project/vllm-skills/main/plugins/vllm-skills/skills/vllm-deploy-simple/SKILL.md | head -12
```

The vllm-deploy-simple SKILL.md path resolves (HTTP 200), and the skills.sh source page resolves (HTTP 200).

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vllm-deploy-docker | Pass | Pass | Warn |
| vllm-bench-serve | Pass | Pass | Pass |
| vllm-deploy-simple | Pass | Pass | Pass |
| vllm-prefix-cache-bench | Pass | Pass | Pass |
| vllm-bench-random-synthetic | Pass | Pass | Pass |
| vllm-deploy-k8s | Warn | Pass | Pass |

All 6 indexed listings sampled carry real verdicts. The two Warns are vllm-deploy-docker on Snyk and vllm-deploy-k8s on the Gen Agent Trust Hub; no Fail cells.

## Limitations

- Snapshot data, verified December 11, 2026: 1,334 combined installs across 6 indexed listings; 107 GitHub stars; Apache-2.0 license; last pushed 2026-04-03. Counts drift over time.
- The README does not document a skills.sh installer; the plugin marketplace and manual copy are the documented paths, and the skills.sh index resolves to npx skills add vllm-project/vllm-skills.
- The repository last pushed in April 2026, so the deployment templates may lag newer vLLM releases; confirm against the vLLM changelog.
- The two Warn cells (vllm-deploy-docker on Snyk, vllm-deploy-k8s on the Gen Agent Trust Hub) are unverified beyond the headline; review them before production use.
- Deployment skills assume an NVIDIA GPU host, so CPU-only setups cannot exercise the Docker and Kubernetes paths.

## Related

- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup)
- [Chalk AI Plugins - Claude Code & Codex Marketplace Setup](/hermes/skills/catalog/chalk-ai-chalk-ai-plugins-setup)
- [Kubernetes Skill - KubeShark K8s Best Practices Setup](/hermes/skills/catalog/kubernetes-skill-setup)
- [OpenRouter Agent Skills - Agent Builder](/hermes/skills/catalog/openrouter-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with vllm-deploy-simple to validate serving, then move to the Docker or Kubernetes skill for a production shape.
- Run vllm-bench-serve against a known dataset (sharegpt or sonnet) when comparing models, and use synthetic only for a first pass.
- Pin the vLLM image version in vllm-deploy-docker so reproductions do not drift with the latest tag.
- Use vllm-prefix-cache-bench when your workload repeats prompts; it is the fastest way to quantify caching wins.
- Confirm the GPU node requirements before applying the Kubernetes manifest, since the deployment template assumes NVIDIA device support.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
