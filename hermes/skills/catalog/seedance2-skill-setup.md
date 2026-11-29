---
title: "Seedance 2.0 Prompt Skills - Video Generation Prompts"
description: "dexhunter/seedance2-skill: 3.7K combined installs. A prompt-authoring skill for Seedance 2.0 video generation, in English and Chinese."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/seedance2-skill-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "seedance", "video generation", "prompt engineering", "multimodal"]
---

# Seedance 2.0 Prompt Skills - Setup Guide

**Source:** [dexhunter/seedance2-skill](https://www.skills.sh/dexhunter/seedance2-skill) via skills.sh - 3.7K combined installs across 2 indexed listings; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [dexhunter/seedance2-skill](https://github.com/dexhunter/seedance2-skill) - 4,600 stars, MIT license, branch main, last pushed 2026-09-19; skills live at SKILL.md (English) and zh/SKILL.md (Chinese), with assets/ holding the thumbnail and a prompt template.

**Category:** Marketing - video generation prompt authoring for Seedance 2.0 in English and Chinese

**Quality Tier:** 🟠 Orange - one of the two indexed listings (seedance-prompt-en) carries a Fail cell on Gen Agent Trust Hub; seedance-prompt-zh passes all three auditors.

The repository ships a prompt-authoring skill for Jimeng Seedance 2.0, ByteDance's multimodal AI video generation model, as a single Agent Skills pack available in English and Chinese. The skill covers the model's input limits, the @ reference system for assigning a role to each uploaded asset, camera language, prompt structure patterns, and ready-to-use templates for ads, short dramas, MVs and educational content. skills.sh lists two skills, seedance-prompt-en and seedance-prompt-zh, at 3,734 combined installs.

Both listings map to files in the current tree: SKILL.md carries the English guide and zh/SKILL.md the Chinese guide, while assets/ holds the thumbnail and a prompt template. Installation is either a manual copy into the Claude skills directory or npx skills add dexhunter/seedance2-skill.

## Installation

Any Agent Skills-compatible agent can add the collection with one command:

```bash
npx skills add dexhunter/seedance2-skill
```

The README's recommended path is a manual copy into the Claude skills directory, which also gives each language its own file:

```bash
mkdir -p ~/.claude/skills

# English
cp SKILL.md ~/.claude/skills/seedance-prompt-en.md

# Chinese
cp zh/SKILL.md ~/.claude/skills/seedance-prompt-zh.md
```

Then ask the agent to write a Seedance 2.0 video prompt. The README notes the skill works with Claude Code, Cursor, Cline and other compatible agents.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| seedance-prompt-en | 3,416 | Write effective prompts for Jimeng Seedance 2.0 video generation: camera movements, effects replication, video extension, editing, music beat-matching, e-commerce ads, short dramas and educational content. |
| seedance-prompt-zh | 318 | Chinese-language guide for the same model: @ reference syntax, camera movement replication, effects imitation, video extension, editing, music beat-matching, ads, short dramas and science education. |

All 2 indexed listings clear the 300-install threshold and appear in the table above.

## Why This Matters for Hermes Agents

The collection is a compact example of shipping one skill in two languages from a single repository: SKILL.md and zh/SKILL.md carry the same guide in English and Chinese, so a Hermes builder can localize a skill with per-language copies rather than separate repos. The @ reference system is a concrete, machine-readable convention for assigning a role to each uploaded asset, worth copying for any skill that coordinates multiple inputs. The guide distills ByteDance's official Seedance 2.0 documentation into prompt structure patterns and reusable templates, the same distillation a Hermes builder performs when turning an upstream model's docs into a skill. The input-limits table encodes the model's hard constraints (image, video, audio and total-file caps) as reference data the skill checks before generating, a good model for keeping constraint data inside a skill rather than in the agent's prompt. The install story is minimal: one npx skills add entry point plus a manual copy, with no plugin marketplace or MCP dependency.

## Usage

| You say | What happens |
|---|---|
| "Write a video prompt for an e-commerce ad" | Uses seedance-prompt-en to structure the prompt with camera language and the ads template. |
| "Write the same ad prompt in Chinese" | Uses seedance-prompt-zh to produce the prompt with @ reference syntax in Chinese. |
| "Replicate this camera movement from a reference clip" | Uses seedance-prompt-en to assign the clip a role with @ and apply camera movement replication. |
| "Extend this 5-second clip to 15 seconds" | Uses seedance-prompt-en to write a prompt that extends the video while keeping the style. |
| "Match my edit to the music beat" | Uses seedance-prompt-en to apply the music beat-matching pattern. |
| "Turn these images and audio into a short drama" | Uses seedance-prompt-en to assign roles to each upload with @ references and respect the input limits. |

## Verification

The two skills live at SKILL.md and zh/SKILL.md on branch main. Fetch them directly to review the frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/dexhunter/seedance2-skill/main/SKILL.md
curl -sL https://raw.githubusercontent.com/dexhunter/seedance2-skill/main/zh/SKILL.md
```

Both files return 200. After a manual copy, confirm the two skills landed in the Claude skills directory:

```bash
ls ~/.claude/skills/seedance-prompt-en.md ~/.claude/skills/seedance-prompt-zh.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| seedance-prompt-en | Fail | Pass | Pass |
| seedance-prompt-zh | Pass | Pass | Pass |

One listing, seedance-prompt-en, carries a Fail on Gen Agent Trust Hub; seedance-prompt-zh passes all three auditors. This guide is Orange because of that Fail, so review the skill's trust-hub page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-11-29: 3,734 combined installs across 2 indexed listings; 4,600 GitHub stars; MIT license; last pushed 2026-09-19. Counts drift over time.
- The skill targets Jimeng Seedance 2.0 specifically; its input limits and prompt patterns track that one model and platform.
- The two listings are near-duplicates of one guide in two languages, so installs are split across them rather than concentrated on a single canonical skill.
- seedance-prompt-en carries a Fail on Gen Agent Trust Hub in the skills.sh sample; review it before production use.
- The skill is prompt-authoring reference material, not a generator: it writes prompt text but does not call the Seedance generation API or produce video itself.

## Related

- [Seedance 2.0 API - AI Video Generation Skill Setup](/hermes/skills/catalog/seedance2-api-setup)
- [Runway Dev Skills - AI Media Generation Setup](/hermes/skills/catalog/runway-agent-skills-setup)
- [MiniMax AI Skills - Official Dev & Document Suite Setup](/hermes/skills/catalog/minimax-ai-skills-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read both SKILL.md files before installing; the curl paths above give the whole guide to review.
- Prefer npx skills add dexhunter/seedance2-skill for reproducibility, or the manual copy to pin the exact file into ~/.claude/skills.
- Install both languages only if you need them; the English and Chinese files carry the same guide in each language.
- Treat the @ reference system as the critical part; ask the skill to assign a role to every uploaded asset explicitly.
- Keep the model's input limits in mind (up to 12 files total, no realistic human faces); the skill encodes them but the platform enforces them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
