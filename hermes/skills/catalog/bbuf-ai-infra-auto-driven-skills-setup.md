---
title: "AI Infra Auto-Driven Skills - LLM Serving Setup"
description: "bbuf/ai-infra-auto-driven-skills: 0.9K combined installs across 28 listings; benchmark LLM serving, read GPU traces and plan new-model support."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bbuf-ai-infra-auto-driven-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "llm serving", "sglang", "gpu", "profiling"]
---

# AI Infra Auto-Driven Skills - Setup Guide

**Source:** [bbuf/ai-infra-auto-driven-skills](https://www.skills.sh/bbuf/ai-infra-auto-driven-skills) via skills.sh - 0.9K combined installs across 28 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 1,316 stars, no LICENSE file, `main` branch, last pushed 2026-12-17, skills spread across `skills/<name>/`, `skills/model-optimization/` and a top-level `model-pr-optimization-history/` (installed as model-pr-history-knowledge), 705 files.
**Category:** LLM serving / GPU profiling / AI infrastructure
**Quality Tier:** 🟠 Orange. 20 of 28 sampled skills, 3 scanners each: 48 Pass, 10 Warn, 2 Fail.

AI Infra Auto-Driven Skills is a collection of agent skills for benchmarking LLM serving, reading GPU traces, and validating support for new models, built around SGLang, vLLM, TensorRT-LLM and TokenSpeed. The README's three verbs are the scope: benchmark a serving setup, replay a trace, or plan support for a new model. A second large asset, `model-pr-optimization-history/`, is a queryable knowledge base installed as `model-pr-history-knowledge` with 171 bilingual dossiers across the four frameworks.

The repo is more than skills: it ships a Claude Code plugin manifest, a `tools/link_skills.py` helper that symlinks skills into a checkout, per-model diffusion optimization flows, and a catalog of cookbook benchmark configs. The README stresses evidence rules: benchmark rows record model, framework commit, GPUs, workload, SLA status, both commands and raw artifacts, and profiler reports keep prefill and decode separate.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add bbuf/ai-infra-auto-driven-skills
```

In Claude Code, install the plugin with two commands:

```text
/plugin marketplace add BBuf/AI-Infra-Auto-Driven-SKILLS
/plugin install ai-infra-auto-driven-skills@ai-infra-auto-driven-skills
```

For a local checkout that previews links first, set `SKILL_DIR` to the directory your client reads (the example uses Codex; for a manual Claude Code install use `$HOME/.claude/skills`):

```bash
git clone https://github.com/BBuf/AI-Infra-Auto-Driven-SKILLS.git
cd AI-Infra-Auto-Driven-SKILLS
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills"
python3 tools/link_skills.py --dest "$SKILL_DIR"
python3 tools/link_skills.py --dest "$SKILL_DIR" --apply
```

Keep the checkout in place; a fast-forward update changes linked skills immediately, and you run the helper again for new skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| llm-serving-auto-benchmark | 106 | Find the best deployment command for one model across SGLang, vLLM, TensorRT-LLM and TokenSpeed. |
| sglang-prod-incident-triage | 102 | Replay-first debug flow for SGLang serving problems like timeouts and queue growth. |
| llm-serving-capacity-planner | 70 | Parse SGLang/vLLM startup logs to explain GPU memory and request capacity. |
| llm-torch-profiler-analysis | 66 | Analyze Torch Profiler traces for kernel attribution, overlap and fusion patterns. |
| llm-pipeline-analysis | 64 | Inspect traces at forward-pass, layer and kernel level with anchor boundaries. |
| model-pr-history-knowledge | 62 | Look up a checkpoint's implementation history and reviewed upstream changes. |
| model-compute-simulation | 59 | Build an operator-level compute template and estimate FLOPs/MFU. |
| model-architecture-diagram | 59 | Return public architecture diagrams for LLM, VLM, MoE and diffusion models. |
| sglang-sota-humanize-loop | 55 | No counterpart in the current tree (see Limitations). |
| vllm-sota-humanize-loop | 48 | No counterpart in the current tree (see Limitations). |
| sglang-humanize-review | 48 | No counterpart in the current tree (see Limitations). |
| h100 | 36 | No counterpart in the current tree (see Limitations). |
| h100-sglang-diffusion | 36 | No counterpart in the current tree (see Limitations). |
| model-pr-diff-dossier | 22 | No counterpart in the current tree (see Limitations). |
| sglang-sota-performance | 17 | No counterpart in the current tree (see Limitations). |
| sglang-torch-profiler-analysis | 15 | No counterpart in the current tree (see Limitations). |
| sglang-kimi-k2-k25-optimization | 15 | No counterpart in the current tree (see Limitations). |
| sglang-minimax-m2-series-optimization | 15 | No counterpart in the current tree (see Limitations). |

The remaining 10 indexed listings range from 1 to 13 installs.

## Why This Matters for Hermes Agents

This is infrastructure work most coding agents cannot do. Benchmarking an LLM server, reading a torch profiler trace down to kernel level, and mapping a new model architecture into a serving framework all require scripts and a reference catalog, and this repo packages both. A Hermes agent handed a GPU trace or a serving regression gets a real toolkit instead of a prompt.

The evidence discipline is the transferable lesson. Every benchmark row records model, framework commit, GPUs, workload, SLA status and both commands, and profiler reports never reuse an older trace for a new capture. For a builder wiring an agent into performance or release work, those rules are directly copyable.

The model PR history is also worth noting: 171 dossiers across four frameworks, each naming its checked commit and matched implementation paths, so an agent can read the reviewed upstream changes before patching a model path.

## Usage

| You say | What happens |
|---|---|
| "Find the fastest deployment command for this model" | `llm-serving-auto-benchmark` compares frameworks under one workload and GPU budget. |
| "This SGLang server is stalling" | `sglang-prod-incident-triage` turns the problem into a replay plus the next debug tool. |
| "Explain this GPU trace" | `llm-pipeline-analysis` breaks it into passes, layers and kernels with anchor boundaries. |
| "How much will this model fit in memory?" | `llm-serving-capacity-planner` explains startup memory, KV cache and capacity. |
| "Show me the architecture diagram for this model" | `model-architecture-diagram` returns the public diagram. |
| "What changed upstream for this checkpoint?" | `model-pr-history-knowledge` reads the reviewed implementation history. |
| "Estimate FLOPs for this serving shape" | `model-compute-simulation` builds an operator-level compute template. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/BBuf/AI-Infra-Auto-Driven-SKILLS/main/skills/llm-serving-auto-benchmark/SKILL.md | head -12
```

After a local checkout, run `python3 tools/link_skills.py --dest "$SKILL_DIR"` without `--apply` to preview the links before writing them, then confirm the skills appear in your client's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| llm-serving-auto-benchmark | Pass | Pass | Warn |
| sglang-prod-incident-triage | Warn | Warn | Fail |
| llm-serving-capacity-planner | Pass | Pass | Pass |
| llm-torch-profiler-analysis | Pass | Pass | Warn |
| llm-pipeline-analysis | Pass | Pass | Pass |
| model-pr-history-knowledge | Pass | Pass | Pass |
| model-compute-simulation | Pass | Pass | Warn |
| model-architecture-diagram | Pass | Pass | Pass |
| sglang-sota-humanize-loop | Pass | Warn | Pass |
| vllm-sota-humanize-loop | Pass | Warn | Pass |
| sglang-humanize-review | Pass | Pass | Pass |
| h100 | Pass | Pass | Pass |
| h100-sglang-diffusion | Pass | Pass | Fail |
| model-pr-diff-dossier | Pass | Pass | Warn |
| sglang-sota-performance | Pass | Pass | Pass |
| sglang-torch-profiler-analysis | Pass | Pass | Pass |
| sglang-kimi-k2-k25-optimization | Pass | Pass | Pass |
| sglang-minimax-m2-series-optimization | Pass | Pass | Warn |
| sglang-model-day0-support | Pass | Pass | Warn |
| torch-profiler-layer-track | Pass | Pass | Pass |

The sample covers 20 of 28 indexed listings. Two Snyk Fail verdicts sit on `sglang-prod-incident-triage` (which also carries Gen Agent Trust Hub and Socket Warns) and `h100-sglang-diffusion`; ten Warn verdicts sit across nine skills. The eight unlisted skills remain unverified.

## Limitations

- Snapshot data, verified 2026-12-21: 950 combined installs across 28 indexed listings; 1,316 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- The install index outruns the tree: 14 of 28 indexed listings have no matching directory in the current repo (sglang-sota-humanize-loop, vllm-sota-humanize-loop, sglang-humanize-review, h100, h100-sglang-diffusion, model-pr-diff-dossier, sglang-sota-performance, sglang-torch-profiler-analysis, the three sglang-deepseek-* optimizations, sglang-kimi-k2-k25-optimization, sglang-minimax-m2-series-optimization and gpu-kernel-ako4all).
- The repo has no top-level LICENSE file; treat the code and skills as unlicensed until you confirm terms with the publisher.
- Security verdicts are sampled for 20 of 28 listings, and two sampled skills carry a Snyk Fail; the rest are unverified.
- Several skills require a GPU and a working serving or profiler environment; most work is aimed at SGLang/vLLM operators rather than general app builders.
- The local install uses symlinks via `tools/link_skills.py`; keep the checkout in place or the linked skills break.

## Related

- [5dive Skills - Knowledge Compile and Dev Loop Setup](/hermes/skills/catalog/5dive-skills-setup)
- [DeepSeek Stack - Agent Skills Collection Setup](/hermes/skills/catalog/aicodeking-deepseek-stack-setup)
- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `tools/link_skills.py` without `--apply` first to preview links and conflicts before writing into your skills directory.
- Replay the bundled Qwen4 prefill trace before anything else; it needs no model download or server and proves the profiler scripts work.
- Keep prefill and decode separate in every profiler report; the repo's evidence rules forbid reusing an older trace for a new capture.
- Query the model PR history before patching a model path: `python3 scripts/query.py --framework vllm "qwen3 fused qk norm"`.
- On drift-flagged listings, confirm the skill exists in the current tree before assuming an `npx skills add` will materialize it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
