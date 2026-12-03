---
title: "Xiaohei Illustrations - Chinese Article Image Skill Setup"
description: "helloianneo/ian-xiaohei-illustrations: 1.5K combined installs across 1 indexed listing, a Codex skill for hand-drawn Chinese article illustrations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xiaohei-illustrations-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "illustration", "image generation", "chinese content", "codex"]
---

# Xiaohei Illustrations - Setup Guide

**Source:** [helloianneo/ian-xiaohei-illustrations](https://www.skills.sh/helloianneo/ian-xiaohei-illustrations) via skills.sh - 1.5K combined installs across 1 indexed listing; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [helloianneo/ian-xiaohei-illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations), 13,421 stars, MIT license, branch main, last pushed 2026-10-27, not archived. The single skill ships as a directory named ian-xiaohei-illustrations/ with SKILL.md, an agents/ config, and five references/.

**Category:** Content illustration - a Codex skill that turns the judgments, flows, and metaphors in Chinese articles into hand-drawn 16:9 images

**Quality Tier:** 🟢 Green. 1 of 1 skills sampled: 3 Pass, 0 Warn, 0 Fail across the three scanners.

Ian Xiaohei Illustrations by Ian (helloianneo) is a Codex skill that turns the judgments, flows, states, and metaphors in a Chinese article into 16:9 hand-drawn illustrations. The default visual IP is Xiaohei, a small black character with white-dot eyes and thin legs who participates in the core action of each image rather than decorating it.

The skill targets people writing Chinese articles, posts, blogs, Notion docs, and methodology content who want a lighter, weirder, more recognizable illustration style than PPT infographics. It first reads the article to find cognitive anchors, proposes a shot list, then generates each image one at a time, finishing with a QA checklist pass. The single skill ships with five reference files covering style DNA, the Xiaohei IP, composition patterns, a prompt template, and a QA checklist.

## Installation

The skill installs by cloning the repo and copying the skill directory into the Codex skills folder:

```bash
git clone https://github.com/helloianneo/ian-xiaohei-illustrations.git
cd ian-xiaohei-illustrations
```

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R ./ian-xiaohei-illustrations "${CODEX_HOME:-$HOME/.codex}/skills/"
```

The README uses these commands. Only the ian-xiaohei-illustrations/ subdirectory is the skill; the root README, LICENSE, NOTICE, and examples/ are GitHub share documents. After install, invoke it from Codex with `Use $ian-xiaohei-illustrations ...`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ian-xiaohei-illustrations | 1,463 | Generate hand-drawn 16:9 illustrations for Chinese articles, with a shot list and a Xiaohei character that carries each image's core action |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Xiaohei Illustrations is a worked example of shaping an image model's output through a written style contract instead of prompt roulette. The skill forces the agent to read the article first, identify cognitive anchors, and commit to a shot list before generating anything, so illustration becomes a planning step rather than an afterthought. The five reference files encode the constraints that keep output consistent across sessions: white background, black hand-drawn line art, one idea per image, and Xiaohei as the actor. The QA checklist turns post-generation review into a repeatable check, and the rule against copying past example compositions keeps each article's metaphor original. For builders, this is a blueprint for packaging a recognizable visual brand as a skill any Codex-capable agent can apply to new content.

## Usage

| You say | What happens |
|---|---|
| "Analyze where this article needs images" | The skill reads the article, finds cognitive anchors, and outputs a 4-8 item shot list with placement, theme, and structure |
| "Generate 4 illustrations for this article" | It generates 16:9 white-background hand-drawn images, one cognitive anchor per image |
| "Illustrate this single idea" | It picks one concept, invents a metaphor, and makes Xiaohei carry the core action |
| "Remove the title from this image" | It edits the image to drop a wrong or unwanted label while keeping the rest |
| "Show me the shot list only, do not generate yet" | It plans placements and structures without calling the image model |
| "Check the images you made" | It runs the QA checklist for white background, whitespace, Xiaohei action, and annotation quality |

## Verification

After install, confirm the skill directory is in place, then review the README and SKILL.md before relying on them:

```bash
curl -sL https://raw.githubusercontent.com/helloianneo/ian-xiaohei-illustrations/main/README.md
curl -sL https://raw.githubusercontent.com/helloianneo/ian-xiaohei-illustrations/main/ian-xiaohei-illustrations/SKILL.md
```

Both paths return 200 and are the exact files the install copies into the Codex skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ian-xiaohei-illustrations | Pass | Pass | Pass |

The single sampled skill passes all three scanners.

## Limitations

- Snapshot data, verified 2026-12-03: 1,463 combined installs across 1 indexed listing; 13,421 GitHub stars; MIT license; last pushed 2026-10-27. Counts drift over time.
- The skill is Chinese-first: its guidance and example annotations are written for Chinese articles, so it is less useful for other languages out of the box.
- It is a Codex skill installed by copying a directory, not through npx skills add; other agent CLIs need their own skills-folder mapping.
- Image models can produce misspelled or hallucinated labels, so the generated Chinese annotations need a post-generation check.
- It is for editorial illustration, not editable vector art, brand key visuals, or dense infographics; the README lists those as out of scope.

## Related

- [ImageGen Skills - Design Images for Coding Agents](/hermes/skills/catalog/imagegen-skills-setup)
- [Picsart Gen-AI Skills - Generative Media Suite Setup](/hermes/skills/catalog/picsart-gen-ai-skills-setup)
- [GPT-Image-2 Style Library - Prompt and Style Templates](/hermes/skills/catalog/gpt-image-2-style-library-setup)
- [Diagram Design - Editorial HTML and SVG Diagrams](/hermes/skills/catalog/diagram-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the shot list first ("do not generate yet") to lock the structure before spending image generations.
- Let the skill read only the reference files it needs for the task, not all five at once.
- Keep Chinese annotations short; the README notes that shorter labels are more stable.
- Invent a new metaphor per article rather than copying an existing example composition.
- Save finished PNGs to `assets/<article-slug>-illustrations/` so the workspace stays organized.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
