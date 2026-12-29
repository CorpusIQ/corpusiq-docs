---
title: "Ascend Agent Skills - NPU Operator Dev Suite Setup"
description: "ascend/agent-skills: 8.3K combined installs across 87 listings; Ascend NPU skills for AscendC, Triton and Catlass operators, CANN env and migration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ascend-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "ascend npu", "ascendc", "triton", "cann"]
---

# Ascend Agent Skills - Setup Guide

**Source:** [ascend/agent-skills](https://www.skills.sh/ascend/agent-skills) via skills.sh - 8.3K combined installs across 87 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 70 stars, MulanPSL-2.0 license, `master` branch, last pushed 2026-05-07, skills in `skills/<name>/SKILL.md` folders with references, templates and scripts, some as nested sub-suites under a parent directory, 473 files.
**Category:** Ascend NPU operator development, migration and inference (AscendC, Triton and Catlass kernels, CANN environment, profiling and testing)
**Quality Tier:** 🟡 Yellow. 20 of 87 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

ascend/agent-skills is the open-source catalog of Agent Skills for the Ascend NPU software stack, packaging expert knowledge into modular skills an agent loads on demand. The 87 indexed listings span AscendC, Triton and Catlass kernel development, CANN tooling, model migration, profiling, and automated testing.

The GitHub README (written in Chinese) counts 61 skills across eight categories, while skills.sh indexes 87 listings; several indexed listings are nested suites or per-skill entries that share a parent directory. The suite is aimed at developers building, reviewing or migrating operators and models onto Huawei Ascend NPUs.

## Installation

Install every skill with the skills CLI, or a subset by name:

```bash
# List every skill in the repository
npx skills add ascend/agent-skills --list

# Install a specific skill or two
npx skills add ascend/agent-skills --skill ascend-inference-repos-copilot --skill ascendc-operator-testcase-gen

# Install all skills, or all skills to specific agents
npx skills add ascend/agent-skills --all
npx skills add ascend/agent-skills --skill '*' -a trae -a opencode
```

Target specific agents with `-a` (for example `-a trae -a opencode`), or install non-interactively for CI with `-g -a opencode -y`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ascendc-operator-design | 223 | Design AscendC operators: architecture, interface definition, tiling strategy and performance planning. |
| ascendc-operator-dev | 216 | End-to-end AscendC operator development, orchestrated from requirements through test. |
| ascendc-operator-project-init | 206 | Initialize an AscendC operator project and create a compilable operator skeleton. |
| ascendc-operator-testcase-gen | 204 | Generate AscendC operator verification test cases. |
| ascendc-operator-doc-gen | 194 | Generate PyTorch-style interface docs (README.md) for AscendC operators. |
| ascendc-operator-precision-eval | 192 | Evaluate AscendC operator precision with a generated test-case set of 30 or more cases. |
| ascendc-operator-performance-optim | 191 | Diagnose and optimize Ascend C operator performance. |
| cann-operator-env-config | 189 | Install and configure the CANN toolkit for Ascend NPUs. |
| ascendc-operator-performance-eval | 185 | Maintain profiler performance cases and output Markdown comparison reports. |
| ascendc-operator-code-review | 180 | Review Ascend C code for safety and specification compliance. |
| ascendc-operator-precision-debug | 177 | Debug and root-cause AscendC operator precision failures. |
| triton-operator-performance-optim | 171 | Optimize Triton operator performance on Ascend NPUs. |
| ascend-profiling-anomaly | 168 | Find hidden performance anomalies in Ascend NPU profiling data and reverse-engineer model architecture. |
| ascend-inference-repos-copilot | 164 | Q&A expert for Ascend inference repos (vLLM, MindIE, msModelSlim) in Chinese and English. |
| python-refactoring | 164 | Refactor Python code: smell detection, design patterns, readability. |
| triton-operator-code-gen | 162 | Generate Triton kernel code from Ascend NPU operator design docs. |

The remaining 71 indexed listings range from 3 to 159 installs.

## Why This Matters for Hermes Agents

Operator development on Ascend NPUs is expert work: tiling, memory planning, precision and profiling all carry hardware-specific rules that a general agent does not know. This suite encodes that knowledge so a Hermes agent can design, generate, review, test and tune AscendC and Triton kernels without re-explaining the Ascend software stack on every prompt.

The skills are arranged as a pipeline, from project init and design through code generation, review, and precision and performance evaluation, so an agent can be pointed at any single stage. Migration and environment skills (CANN setup, GPU-to-NPU vector Triton, Megatron-to-MindSpeed) cover the common bring-up work. For builders the value is repeatable, hardware-aware output instead of plausible-looking kernels that fail silently on the device.

## Usage

| You say | What happens |
|---|---|
| "Design a new AscendC operator" | Loads ascendc-operator-design and produces an architecture and tiling plan. |
| "Set up the CANN environment on this machine" | Loads cann-operator-env-config and walks through the CANN install. |
| "Why is my kernel precision test failing?" | Loads ascendc-operator-precision-debug and isolates the root cause. |
| "Generate Triton code for this operator design" | Loads triton-operator-code-gen and emits the kernel plus a correctness test. |
| "Review this Ascend C code before we ship" | Loads ascendc-operator-code-review and reports safety and spec findings. |
| "Find the performance anomalies in this profiling trace" | Loads ascend-profiling-anomaly and writes an anomaly and architecture report. |
| "Migrate this vector Triton operator from GPU to NPU" | Loads simple-vector-triton-gpu-to-npu and converts the operator. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ascend/agent-skills/master/skills/ascendc-operator-design/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ascend/agent-skills/master/skills/ascend-inference-repos-copilot/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ascendc-operator-design | Pass | Warn | Pass |
| ascendc-operator-dev | Pass | Pass | Pass |
| ascendc-operator-project-init | Pass | Pass | Pass |
| ascendc-operator-testcase-gen | Pass | Pass | Pass |
| ascendc-operator-doc-gen | Pass | Pass | Pass |
| ascendc-operator-precision-eval | Pass | Pass | Pass |
| ascendc-operator-performance-optim | Pass | Pass | Pass |
| cann-operator-env-config | Pass | Pass | Pass |
| ascendc-operator-performance-eval | Pass | Pass | Pass |
| ascendc-operator-code-review | Pass | Pass | Pass |
| ascendc-operator-precision-debug | Pass | Pass | Pass |
| triton-operator-performance-optim | Pass | Pass | Pass |
| ascend-profiling-anomaly | Pass | Pass | Pass |
| ascend-inference-repos-copilot | Pass | Pass | Warn |
| python-refactoring | Pass | Pass | Pass |
| triton-operator-code-gen | Pass | Pass | Pass |
| auto-bug-fixer | Pass | Pass | Pass |
| triton-operator-code-review | Pass | Pass | Pass |
| triton-operator-design | Pass | Pass | Pass |
| triton-operator-performance-eval | Pass | Pass | Pass |

The sample covers 20 of 87 indexed listings with 58 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells land on ascendc-operator-design (Socket) and ascend-inference-repos-copilot (Snyk). The other 67 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-29: 8,328 combined installs across 87 indexed listings; 70 GitHub stars; MulanPSL-2.0; last pushed 2026-05-07. Counts drift over time.
- Only 20 of the 87 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The GitHub README counts 61 skills across eight categories while skills.sh indexes 87 listings, so the exact catalog size differs by source; several listings are nested suites or per-skill entries under a parent directory.
- The repository default branch is `master`, not `main`, so keep `master` in every raw URL.
- The GitHub README and most skill descriptions are written in Chinese; an agent may need to translate them for a non-Chinese workflow.

## Related

- [AMD Skills - ROCm, Ryzen AI and Kernel Authoring](/hermes/skills/catalog/amd-skills-setup)
- [RunPod vLLM Claude Code Skill - GPU Model Serving Setup](/hermes/skills/catalog/runpod-vllm-claude-code-setup)
- [AI Infra Auto-Driven Skills - LLM Serving Setup](/hermes/skills/catalog/bbuf-ai-infra-auto-driven-skills-setup)
- [Runpod Plugin - GPU Pod and Serverless Skill Setup](/hermes/skills/catalog/runpod-plugins-official-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the whole suite is large and a long skill list slows routing.
- Start new operator work with ascendc-operator-project-init or ascendc-operator-design before generating code.
- Pair code generation with the matching review and precision-eval skills so kernels are checked before they hit the device.
- Keep `master` in raw.githubusercontent URLs and Verification commands; the default branch is not `main`.
- The GitHub README is in Chinese; ask the agent to translate a specific skill's SKILL.md before relying on it in an English workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
