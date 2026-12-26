---
title: "Academic Figure Generator - Paper Figure Skill Setup"
description: "ligphidonk/academic-figure-generator: 1.1K combined installs across 2 listings; skills that turn papers into prompts for conference-grade figures."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ligphidonk-academic-figure-generator-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "academic figures", "research", "ai images"]
---

# Academic Figure Generator - Setup Guide

**Source:** [ligphidonk/academic-figure-generator](https://www.skills.sh/ligphidonk/academic-figure-generator) via skills.sh - 1.1K combined installs across 2 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 3,253 stars, MIT license, `main` branch, last pushed 2026-03-27, two skill folders at the repo root (`academic-figure-prompt` and `academic-figure-prompt-pastel`), 118 files.
**Category:** Academic figure generation (paper-to-prompt for AI image tools)
**Quality Tier:** 🟡 Yellow. No parsed skills.sh verdicts for the sampled skill; treat as community code pending your own review.

The ligphidonk/academic-figure-generator repository is a personal, local-first platform that turns an uploaded paper into AI figure prompts and then into rendered figures. Two skills ship alongside the FastAPI and React app: `academic-figure-prompt` generates detailed English prompts for AI image tools, and its Modern ML Airy Style variant targets the pastel aesthetic of recent ICLR, NeurIPS and ICML papers.

Both skills are self-contained prompt generators that work in Claude Code, Gemini CLI and Cursor without deploying the full platform. skills.sh indexes 2 listings; neither has a parsed security verdict, so they are treated as community code.

## Installation

Install the skills with the skills CLI, or copy a folder manually:

```bash
npx skills add LigphiDonk/academic-figure-generator
```

Manual install copies the skill folder into the agent's skills directory:

```bash
git clone https://github.com/LigphiDonk/academic-figure-generator.git
cp -r academic-figure-generator/academic-figure-prompt .gemini/skills/
cp -r academic-figure-generator/academic-figure-prompt .claude/skills/
```

The full platform needs Python 3.12+, Node.js 18+, a logged-in Claude Code CLI and a NanoBanana/Gemini image API key; the two skills themselves need none of that.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| academic-figure-prompt | 650 | Detailed English prompts for NanoBanana, Gemini, DALL-E and Midjourney to render framework, architecture, pipeline, module, comparison and data-grid figures. |
| academic-figure-prompt-pastel | 480 | Modern ML airy-style prompts: white canvas, soft shadows, rounded fonts and pastel tokens matching ICLR/NeurIPS/ICML 2024-2025. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Academic figures are a known bottleneck: a paper needs framework diagrams, architecture figures and ablation charts that are precise about every box and arrow, and generic image prompts miss that. These skills encode that precision as a repeatable workflow, so a Hermes agent reads the paper, extracts the model and data flow, and emits a dense English prompt per figure instead of a vague one-liner.

The airy-style variant matters because a lot of ML output targets a specific look: the white-canvas, soft-shadow, rounded-font aesthetic of recent ICLR, NeurIPS and ICML papers. Encoding that style as rules (pure white canvas, no gray fills, Nunito/Poppins fonts, pastel tokens) lets an agent match conference expectations without a designer in the loop.

For builders who pay per image, the workflow also enforces a cheap-before-expensive step: present the 8 preset color schemes, including color-blind-safe options, before generating anything, so credits are not spent on the wrong palette.

## Usage

| You say | What happens |
|---|---|
| "Generate figure prompts for my paper" | Loads academic-figure-prompt, reads the LaTeX/PDF/Word source and returns detailed English prompts per figure. |
| "Use the Modern ML Airy Style" | Loads academic-figure-prompt-pastel and applies the white-canvas, pastel ICLR/NeurIPS style rules. |
| "Make an architecture diagram prompt" | Analyzes the paper's model and emits a dense prompt for a network architecture figure. |
| "Pick a color scheme for my figures" | Presents the 8 preset palettes, including color-blind-safe options, before generating. |
| "Render these prompts to images" | Hands the prompts to the platform's NanoBanana/Gemini backend for 1K/2K/4K output. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ligphidonk/academic-figure-generator/main/academic-figure-prompt/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ligphidonk/academic-figure-generator/main/academic-figure-prompt-pastel/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read the frontmatter `name` and trigger phrases.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| Academic Figure Prompt | not parsed | not parsed | not parsed |
| Academic Figure Prompt - Modern ML Airy Style | not parsed | not parsed | not parsed |

skills.sh returned no parsed verdicts for either listing, so there is no Pass/Warn/Fail data to summarize. Treat both skills as community code and read the SKILL.md files before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 1,130 combined installs across 2 indexed listings; 3,253 GitHub stars; MIT; last pushed 2026-03-27. Counts drift over time.
- Neither listing has a parsed skills.sh security verdict; both are unreviewed community code.
- The skills generate prompts, not final images; rendering needs the platform backend or a separate AI image tool.
- The repo is Chinese-language first: SKILL.md bodies and the README are written in Chinese, with English trigger phrases in the frontmatter.
- The last push predates this sweep by months, so recent tool and model quirks may not be reflected.

## Related

- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [Context Engineering Kit - Prompt and MCP Setup](/hermes/skills/catalog/context-engineering-kit-setup)
- [Nature Skills - Academic Writing Setup](/hermes/skills/catalog/nature-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the exact `LigphiDonk` casing in install commands; the skills.sh source URL uses lowercase `ligphidonk`.
- Ask for the color scheme up front: the skill presents 8 presets, including color-blind-safe options, before generating.
- Use the pastel variant for ICLR/NeurIPS/ICML-style aesthetics and the base skill for general figures.
- Generate prompts first and review them before spending image-API credits on renders.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
