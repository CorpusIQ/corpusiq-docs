---
title: "AI Research Skills - Research Engineering Library Setup"
description: "firecrawl/ai-research-skills: 2,771 combined installs across 83 indexed listings - an open-source AI research engineering library for any model."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/firecrawl-ai-research-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "ai research", "machine learning", "research engineering"]
---

# AI Research Skills - Setup Guide

**Source:** [firecrawl/ai-research-skills](https://www.skills.sh/firecrawl/ai-research-skills) via skills.sh - 2,771 combined installs across 83 indexed listings; first seen 2026-12-04 (Dec 4, 2026 evening sweep)

**GitHub:** [firecrawl/ai-research-skills](https://github.com/firecrawl/ai-research-skills), 25 stars, MIT license, branch main, last pushed 2026-02-06, not archived. Maintained by Orchestra Research. 83 skills organized in 20 numbered category folders (`01-model-architecture/` through `20-ml-paper-writing/`), each with a `SKILL.md` plus a `references/` directory.

**Category:** AI research and machine-learning engineering skills

**Quality Tier:** 🟡 Yellow. 12 of 83 skills sampled: 31 Pass, 5 Warn, 0 Fail verdicts across the three scanners. Socket returned a Warn on ml-paper-writing, Gen Agent Trust Hub and Snyk on speculative-decoding, and Snyk on sglang and llamaindex.

firecrawl/ai-research-skills is an open-source library of 83 AI research engineering skills maintained by Orchestra Research, meant to turn a coding agent into an AI research agent. Each skill is a Markdown SKILL.md with references covering one framework or technique, grouped into 20 categories from model architecture and tokenization through fine-tuning, distributed training, inference, evaluation, agents, RAG, multimodal, and ML paper writing.

This is the ai-research-skills collection specifically, distinct from Firecrawl's web-scraping CLI ecosystem (firecrawl/cli) documented elsewhere on this site. The skills target training, serving, and evaluating models rather than crawling the web.

## Installation

```bash
# Add all skills from this repository (skills.sh form)
npx skills add firecrawl/ai-research-skills

# The repository's interactive installer (recommended by the README)
npx @orchestra-research/ai-research-skills

# Direct commands
npx @orchestra-research/ai-research-skills list      # View installed skills
npx @orchestra-research/ai-research-skills update    # Update installed skills
```

Claude Code can install categories from the marketplace instead:

```text
/plugin marketplace add orchestra-research/AI-research-SKILLs
/plugin install fine-tuning@ai-research-skills       # Axolotl, LLaMA-Factory, PEFT, Unsloth
/plugin install post-training@ai-research-skills     # TRL, GRPO, OpenRLHF, SimPO, verl, slime, miles, torchforge
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unsloth | 50 | Fast fine-tuning with 2-5x faster training, 50-80% less memory, and LoRA/QLoRA optimization. |
| whisper | 49 | Speech recognition across 99 languages with transcription and language identification. |
| llama-cpp | 49 | LLM inference on CPU, Apple Silicon, and consumer GPUs with GGUF quantization. |
| knowledge-distillation | 40 | Compress a large model into a smaller one via temperature scaling, soft targets, and MiniLLM. |
| audiocraft-audio-generation | 39 | Meta's MusicGen/AudioGen for text-to-music and text-to-sound generation. |
| stable-diffusion-image-generation | 38 | Text-to-image generation via Diffusers with SDXL and ControlNet. |
| ml-paper-writing | 38 | Write publication-ready papers with LaTeX templates and citation verification. |
| speculative-decoding | 37 | Accelerate inference with speculative decoding, Medusa heads, and lookahead techniques. |
| sglang | 37 | Fast structured generation and serving with RadixAttention prefix caching. |
| serving-llms-vllm | 36 | High-throughput LLM serving with PagedAttention. |
| llamaindex | 36 | Data framework for RAG with 300+ connectors and query engines. |
| evaluating-llms-harness | 36 | Benchmark LLMs across 60+ tasks with EleutherAI's evaluation harness. |

This table lists the 12 skills skills.sh sampled for security, which are also the highest-installed. The remaining 71 indexed listings range from 31 to 35 installs and span distributed training, optimization, safety, MLOps, agents, RAG, prompt engineering, and multimodal work.

## Why This Matters for Hermes Agents

A Hermes agent asked to run an ML experiment or serve a model gets a per-framework playbook instead of ad-hoc guesses. Each SKILL.md distills one framework's install, API, and troubleshooting into a focused document with a references directory for deep dives, so the agent pays context only for the framework the task names. The 20-category layout maps cleanly to research stages (fine-tuning, post-training, evaluation, serving), which means an agent can pull a single category folder and get a coherent pipeline. Installation is a single npx command, and verification is a curl of a raw SKILL.md at the pinned branch.

## Usage

| You say | What happens |
|---|---|
| "Fine-tune Llama 3 on my dataset" | unsloth or axolotl loads YAML configs and training recipes for parameter-efficient fine-tuning. |
| "Serve this model with high throughput" | serving-llms-vllm or sglang loads serving and quantization guidance. |
| "Reproduce a LoRA ablation experiment" | GRPO and TRL post-training skills drive the RL training loop. |
| "Write this work up for NeurIPS" | ml-paper-writing supplies LaTeX templates and citation verification. |
| "Benchmark this model" | evaluating-llms-harness loads the EleutherAI harness across 60+ tasks. |

## Verification

```bash
npx skills add firecrawl/ai-research-skills

curl -s https://raw.githubusercontent.com/firecrawl/ai-research-skills/main/03-fine-tuning/unsloth/SKILL.md | head -n 5
curl -s -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/firecrawl/ai-research-skills/main/01-model-architecture/litgpt/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-04) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unsloth | Pass | Pass | Pass |
| whisper | Pass | Pass | Pass |
| llama-cpp | Pass | Pass | Pass |
| knowledge-distillation | Pass | Pass | Pass |
| audiocraft-audio-generation | Pass | Pass | Pass |
| stable-diffusion-image-generation | Pass | Pass | Pass |
| ml-paper-writing | Pass | Warn | Pass |
| speculative-decoding | Warn | Pass | Warn |
| sglang | Pass | Pass | Warn |
| serving-llms-vllm | Pass | Pass | Pass |
| llamaindex | Pass | Pass | Warn |
| evaluating-llms-harness | Pass | Pass | Pass |

Of the 36 sampled cells, 31 are Pass and 5 are Warn, so review ml-paper-writing, speculative-decoding, sglang, and llamaindex before relying on them in production.

## Limitations

- Snapshot data, verified 2026-12-04: 2,771 combined installs across 83 indexed listings; 25 GitHub stars; MIT license; last pushed 2026-02-06. Counts drift over time.
- The install counts sit within a tight 19-install spread (31 to 50); the collection installs as one unit, so flat counts are expected rather than a quality signal.
- Only 12 of 83 skills are sampled for security on skills.sh; the other 71 have no published verdicts here.
- Five Warn verdicts sit across ml-paper-writing, speculative-decoding, sglang, and llamaindex, so vet those before production use.
- Skills are guidance, not executables: each ships framework-specific documentation an agent must still apply correctly, and many reference libraries carry their own licenses.

## Related

- [Firecrawl Skills - Setup Guide](/hermes/skills/catalog/firecrawl-skills-setup) - Firecrawl's web-scraping CLI ecosystem, a separate collection.
- [Firecrawl Workflows - Growth and Research Automation](/hermes/skills/catalog/firecrawl-workflows-setup) - Firecrawl's research and growth workflows.
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup) - a research co-scientist skill library.
- [Agent Research Skills - Academic Paper Suite Setup](/hermes/skills/catalog/lingzhi227-agent-research-skills-setup) - an academic paper pipeline.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the quickstart bundle or by category with the interactive installer instead of pulling all 83 skills at once.
- The `list` command shows installed skills and `update` refreshes them, so check versions before a big job.
- Pull only the category folders that match the task (for example `03-fine-tuning/` for tuning work) to bound context.
- Verify a skill with a raw `curl` of its SKILL.md before relying on its API claims.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
