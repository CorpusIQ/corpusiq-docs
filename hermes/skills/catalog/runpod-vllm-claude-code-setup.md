---
title: "RunPod vLLM Claude Code Skill - GPU Model Serving Setup"
description: "marks97/runpod-vllm-claude-code: 1.8K combined installs. Deploy any HuggingFace model to RunPod as a vLLM server and bridge it to Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/runpod-vllm-claude-code-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "runpod", "vllm", "gpu inference"]
---

# RunPod vLLM Claude Code Skill - Setup Guide

**Source:** [marks97/runpod-vllm-claude-code](https://www.skills.sh/marks97/runpod-vllm-claude-code) via skills.sh - 1.8K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [marks97/runpod-vllm-claude-code](https://github.com/marks97/runpod-vllm-claude-code) - 0 stars, MIT license, branch master, last pushed 2026-11-04; a .claude-plugin/ folder, LICENSE and README.md, and the skill under runpod-vllm-claude-code/ with SKILL.md, references/transcript-surgery.md and scripts/anthropic-openai-proxy.js.

**Category:** AI Infrastructure - a single skill for running HuggingFace models on RunPod via vLLM and bridging them to Claude Code

**Quality Tier:** 🟡 Yellow - one Warn (Socket) with the other two auditors passing on the single sampled listing.

The skills.sh index lists one skill, runpod-vllm-claude-code, at 1,767 installs across 7 files. It deploys any HuggingFace model to RunPod as a vLLM server, bridges it to Claude Code, smoke-tests that tool-calling actually works end to end, and tears everything down with zero trace, removing the pod, network volumes, local processes and scratch files. It triggers for running a model on RunPod, trying a model with Claude Code, testing whether a HF/GGUF/abliterated checkpoint supports tool use, benchmarking a model for coding-agent use, or spinning up and killing a disposable GPU inference box.

The core mechanic is the API mismatch it solves: Claude Code speaks Anthropic's Messages API, while vLLM serves an OpenAI-compatible endpoint, so the skill ships an anthropic-openai-proxy.js bridge and points Claude Code at it through ANTHROPIC_BASE_URL. A transcript-surgery reference documents the session handoff and repair workflow. The README notes the repo is MIT licensed, credited to Marc Amoros.

## Installation

The README installs the skill through skills.sh:

```bash
npx skills add marks97/runpod-vllm-claude-code
```

Or manually, copy the runpod-vllm-claude-code/ folder into the .claude/skills/ directory. Claude invokes the skill automatically when a request matches its triggers, or on request by name.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| runpod-vllm-claude-code | 1,767 | Deploy any HuggingFace model to RunPod as a vLLM server, bridge it to Claude Code over Anthropic's Messages API, smoke-test tool-calling, and tear down the pod and local processes with zero trace. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill closes a gap that trips up agents hooking Claude Code to a non-Anthropic backend: vLLM speaks OpenAI's API shape, Claude Code expects Anthropic's Messages API, and the skill's proxy script sits in the middle. For a Hermes agent that already manages processes, ports and environment variables, the transferable pieces are concrete: set ANTHROPIC_BASE_URL to the proxy, run the tool-calling smoke test before trusting the backend, and treat teardown as part of the task, removing the pod, network volumes, local processes and scratch files so a GPU box never leaks. The benchmark use case is also genuinely useful, since it turns "does this checkpoint support tool use" into a repeatable check rather than a guess. The skill answers the sizing questions agents fumble most, like which GPU a model needs and what it costs to run.

## Usage

| You say | What happens |
|---|---|
| "Try this HuggingFace model with Claude Code" | Deploys it to RunPod as vLLM, bridges it via ANTHROPIC_BASE_URL, and smoke-tests tool-calling. |
| "Does this checkpoint support tool use?" | Runs the tool-calling smoke test against a HF/GGUF/abliterated checkpoint. |
| "What GPU do I need to run this model?" | Sizes the GPU and estimates cost. |
| "Tear down the GPU box" | Removes the pod, network volumes, local processes and scratch files with zero trace. |

## Verification

Fetch the skill to review its workflow, scripts and options before installing:

```bash
curl -sL https://raw.githubusercontent.com/marks97/runpod-vllm-claude-code/master/runpod-vllm-claude-code/SKILL.md
```

Inspect the API bridge script that sits between Claude Code and vLLM:

```bash
curl -sL https://raw.githubusercontent.com/marks97/runpod-vllm-claude-code/master/runpod-vllm-claude-code/scripts/anthropic-openai-proxy.js
```

To confirm the full layout, list the tree:

```bash
curl -sL "https://api.github.com/repos/marks97/runpod-vllm-claude-code/git/trees/master?recursive=1"
```

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| runpod-vllm-claude-code | Pass | Warn | Pass |

One Warn cell: Socket flags runpod-vllm-claude-code, while Gen Agent Trust Hub and Snyk pass. The verdicts cover only the single sampled listing; the anthropic-openai-proxy.js script runs local processes and forwards requests between Claude Code and vLLM, so review it before trusting the bridge in a sensitive environment.

## Limitations

- Snapshot data, verified 2026-11-29: 1,767 combined installs across 1 indexed listing; 0 GitHub stars; MIT license; last pushed 2026-11-04. Counts drift over time.
- The repo's default branch is master, not main; the raw URLs above reflect that.
- With 0 stars this is an early single-author repo; the install count signals a popular niche more than a mature project.
- anthropic-openai-proxy.js runs a local forwarding process; its behavior is outside the scope of the skills.sh verdicts.
- The skill is narrowly scoped to RunPod plus Claude Code; other GPU backends or agents need adaptation.

## Related

- [Runpod Plugin - GPU Pod and Serverless Skill Setup](/hermes/skills/catalog/runpod-plugins-official-setup)
- [inference.sh/skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/inference-sh-skills-setup)
- [HuggingFace Agent Skills](/hermes/skills/catalog/huggingface-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point ANTHROPIC_BASE_URL at the proxy, not at vLLM directly; the bridge translates the OpenAI shape to Messages.
- Run the tool-calling smoke test before trusting any checkpoint for agent work.
- Treat teardown as part of the task, since the skill's whole design is zero-trace GPU boxes.
- Review anthropic-openai-proxy.js before use; it runs a local forwarding process.
- Use the benchmark path to size GPU and cost before committing to a long-running pod.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
