---
title: "Color Expert - Color Science for Design Agents"
description: "meodai/skill.color-expert: 3.4K installs; a color science reference skill covering color spaces, accessibility, palettes and pigment mixing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/meodai-color-expert-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "color science", "accessibility", "design"]
---

# Color Expert - Setup Guide

**Source:** [meodai/skill.color-expert](https://www.skills.sh/meodai/skill.color-expert) via skills.sh - 3.4K combined installs across 1 indexed listing; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [meodai/skill.color-expert](https://github.com/meodai/skill.color-expert), 688 stars, CC-BY-4.0 license, branch main, last pushed 2026-10-21, not archived. One skill at the repo root (SKILL.md) plus a references/ tree of about 185 markdown files across historical/, contemporary/ and techniques/.

**Category:** Color Science and Accessibility for Design Agents - color spaces, APCA and WCAG contrast, palette generation, pigment mixing and historical color theory.

**Quality Tier:** 🟢 Green - all three scanners pass on every sampled skill.

meodai/skill.color-expert turns a coding agent into a color science expert. It is a single agent skill backed by a reference library the author compiled over time: about 185 markdown reference files (roughly 370,000 words), 109 distinct video sources, 74 catalogued online tools and 14 source PDFs. The skill has three layers: a SKILL.md of key facts and corrections that loads immediately, a compact references/INDEX.md map (one line per reference file), and deep per-directory references split into historical, contemporary and techniques.

It works with Claude Code, Codex, Cursor, Copilot, OpenCode and others, and covers color spaces, accessibility (APCA and WCAG), palette generation, pigment mixing and historical color theory.

## Installation

Install with the skills CLI, which detects your installed agents and places the skill in the right directory:

```bash
npx skills add meodai/skill.color-expert
```

Update later:

```bash
npx skills update
```

Manual install: clone and symlink into your agent's skills directory:

```bash
git clone https://github.com/meodai/skill.color-expert ~/Sites/color-expert
ln -s ~/Sites/color-expert ~/.claude/skills/color-expert
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| color-expert | 3,444 | Color science expertise: color spaces, accessibility, palette generation, pigment mixing and color theory. |

No indexed listings fall below the 500-install threshold; the single listing appears above.

## Why This Matters for Hermes Agents

Color decisions are easy to get subtly wrong: HSL lightness is misleading, contrast formulas disagree with each other, and palette tools that look generative often just reorder swatches. This skill gives an agent a curated, citable knowledge base rather than folk wisdom, with corrections backed by the research the author collected. The three-layer structure matters for agents: the SKILL.md answers most questions without loading the full library, while the index lets the agent find the one reference file it needs instead of reading everything. For builders shipping design tooling, accessibility checks or generative art, the value is a single skill that encodes both the science (OKLAB, APCA, WCAG) and the pitfalls, so the agent does not have to re-derive them.

## Usage

| You say | What happens |
|---|---|
| "What color space should I use?" | color-expert recommends OKLCH/OKLAB over HSL for perceptual work. |
| "Does this palette pass WCAG?" | color-expert applies APCA and WCAG contrast guidance. |
| "Generate a palette for my app" | color-expert points to real palette-generation algorithms such as RampenSau and Poline. |
| "How do I mix these pigments?" | color-expert explains integrated mixing and CMY versus RGB paths. |
| "Where did the color wheel come from?" | color-expert pulls historical color theory (Ostwald, Ridgway, ISCC-NBS). |
| "Name this color" | color-expert draws on multiple color-name systems. |

## Verification

```bash
# Confirm the skill is installed
ls ~/.claude/skills/color-expert
# Read the skill contract before installing
curl -fsSL https://raw.githubusercontent.com/meodai/skill.color-expert/main/SKILL.md | head -n 20
# Review the reference index
curl -fsSL https://raw.githubusercontent.com/meodai/skill.color-expert/main/references/INDEX.md | head -n 20
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| color-expert | Pass | Pass | Pass |

The single sampled cell is Pass across all three scanners.

## Limitations

- Snapshot data, verified December 7, 2026: 3,444 combined installs across 1 indexed listing; 688 GitHub stars; CC-BY-4.0 license; last pushed 2026-10-21. Counts drift over time.
- The repo is a single skill, so the skills.sh index has one listing; the 204-file tree is mostly reference material rather than additional skills.
- Source PDFs are gitignored; PDFS.md links to Archive.org instead of shipping the files.
- Third-party reference content (video transcripts, article summaries, scraped sites) remains subject to its original authorship and licenses, not CC BY 4.0.
- The README counts (185 files, about 370,000 words, 109 video sources) are self-reported and refresh via `bash scripts/stats.sh`.

## Related

- [Designer Skills - Design Process Suite Setup](/hermes/skills/catalog/designer-skills-setup)
- [UI Skills - Design Engineer Skill Registry Setup](/hermes/skills/catalog/ibelick-ui-skills-setup)
- [Uizze UI Skills - Anti-UI-Slop Design Quality Setup](/hermes/skills/catalog/uizze-ui-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `npx skills add meodai/skill.color-expert` and update with `npx skills update`.
- Point the agent at references/INDEX.md first; it maps one line per reference file.
- Prefer OKLCH over HSL for any perceptual color work; HSL lightness is misleading.
- Avoid coolors.co for palette generation; it does not generate anything, per the skill's baked-in guidance.
- Use the evals/ prompts to check whether the skill triggers and answers at the right level.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
