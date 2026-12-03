---
title: "MiniMax Music 3 - Music Caption Rewriter Skill Setup"
description: "minimax-ai/minimax-music3: 1.5K combined installs across 1 indexed listing, a music caption rewriter for MiniMax Music 3."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/minimax-music3-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "music", "audio", "music generation", "prompt"]
---

# MiniMax Music 3 - Setup Guide

**Source:** [minimax-ai/minimax-music3](https://www.skills.sh/minimax-ai/minimax-music3) via skills.sh - 1.5K combined installs across 1 indexed listing; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [MiniMax-AI/MiniMax-Music3](https://github.com/MiniMax-AI/MiniMax-Music3), 1,057 stars, no LICENSE file in the repository, branch main, last pushed 2026-10-26, not archived. The single skill ships as skills/music-caption-rewriter/SKILL.md.

**Category:** Music generation - a caption-rewriting skill for the MiniMax Music 3 model

**Quality Tier:** 🟢 Green. 1 of 1 skill sampled: 3 Pass, 0 Warn, 0 Fail verdicts across the three scanners.

MiniMax Music 3 is a music generation model that produces complete songs up to five minutes long, conditioned on lyrics and a music description. It combines an 8B global LLM for long-range structure with a 0.6B local LLM for frame-level acoustic detail, synthesizing 32 kHz stereo audio through a Flow Matching and Flow-VAE pipeline.

The music-caption-rewriter skill sits in front of that model: it takes a brief description and optional tagged lyrics and expands them into a Structured Caption with Global Metadata, Vocal Details, and an Arrangement section, using a bundled genre template library with no external APIs or runtime dependencies.

## Installation

Install the skill from skills.sh:

```bash
npx skills add MiniMax-AI/MiniMax-Music3 --skill music-caption-rewriter
```

This is the README's own install command. The skill has no runtime dependencies and works offline against a bundled genre template library.

To actually generate audio you also need the model. The README documents downloading it and serving it with SGLang-Omni (two CUDA GPUs):

```bash
hf download MiniMaxAI/MiniMax-Music3 --local-dir /path/to/minimax_ttm
sgl-omni serve --model-path MiniMaxAI/MiniMax-Music3 --port 8000
```

The service exposes a shared speech endpoint: put lyrics in `input` and the music description or caption in `instructions`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| music-caption-rewriter | 1,469 | Turn a brief music description and optional tagged lyrics into a MiniMax Music 3 structured caption |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The music-caption-rewriter skill is a clean example of a prompt-engineering skill: it turns a loose natural-language request into a Structured Caption the model can follow, with separate Global Metadata, Vocal Details, and Arrangement sections. That contract gives an agent a predictable output schema to generate against, so a music request becomes a reviewable, editable caption instead of a free-form paragraph. The skill keeps lyric text out of the caption and preserves section tags like [Verse] and [Chorus], which is exactly the separation a generation model needs. Its genre routing is fully offline, using a bundled template library rather than external APIs, so the skill is deterministic and free to run anywhere. For Hermes builders this is a useful pattern for wrapping any generative model behind a small, schema-driven skill.

## Usage

| You say | What happens |
|---|---|
| "Enhance my music prompt" | music-caption-rewriter expands the description into Global Metadata, Vocal Details, and Arrangement |
| "Rewrite this with tagged lyrics" | The skill preserves lyric section tags like [Verse] and [Chorus] and keeps lyrics out of the caption |
| "Match a cinematic orchestral style" | The skill picks a compatible style template from the bundled genre library |
| "Fuse two styles" | The skill combines the requested influences into one coherent section-by-section arrangement |
| "Output it as JSON" | The skill produces JSON or JSONL structured caption output |
| "Generate the actual song" | Serve the model with SGLang-Omni and POST lyrics plus the caption to the speech endpoint |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/MiniMax-AI/MiniMax-Music3/main/skills/music-caption-rewriter/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| music-caption-rewriter | Pass | Pass | Pass |

Across the 1 sampled skill there are 3 Pass cells and no Warn or Fail.

## Limitations

- Snapshot data, verified 2026-12-03: 1,469 combined installs across 1 indexed listing; 1,057 GitHub stars; no LICENSE file in the repository; last pushed 2026-10-26. Counts drift over time.
- The repository ships no LICENSE file and GitHub reports no licence; the README links to a Hugging Face LICENSE, so treat reuse terms as source-available and confirm them before production use.
- The skill only rewrites captions; it does not generate audio. Rendering music requires downloading the model and serving it with SGLang-Omni on two CUDA GPUs.
- Model inference supports only non-streaming generation, caps the text prompt at 5,000 tokens and audio at 9,000 acoustic frames.
- Section tags and descriptions provide generative control rather than strict guarantees; tempo, key, instrumentation, lyrics and structure may not match every request exactly.

## Related

- [Songwriting & AI Music Generation - Hermes Skill Setup Guide](/hermes/skills/catalog/songwriting-and-ai-music-setup)
- [Music Production Skills - Songwriting, Lyrics and Release](/hermes/skills/catalog/claude-ai-music-skills-setup)
- [Recoup Skills - Music Label Agent Suite Setup](/hermes/skills/catalog/recoupable-skills-setup)
- [Sonilo Skills - Music, SFX and Dubbing for Video](/hermes/skills/catalog/sonilo-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- The skill only produces captions; pair it with SGLang-Omni on two CUDA GPUs to actually render audio.
- Keep lyrics in the lyrics input and out of the caption; the skill enforces this separation automatically.
- Treat section tags as strong hints, not guarantees, and pin a seed and max_new_tokens when generating to keep outputs reproducible.
- Use the bundled genre-router references instead of external APIs; the skill is fully offline.
- A concise description works without the skill; reach for the skill when you need richer control over metadata and arrangement.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
