---
title: "Academic Figure Skills - Paper Figure Generation Setup"
description: "azhi-ss/academic-figure-skills: 1.3K combined installs across 18 listings; paper figure skills for analysis, drawing and editable PPTX."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/azhi-ss-academic-figure-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "academic figures", "paper figures", "architecture diagrams", "pptx"]
---

# Academic Figure Skills - Setup Guide

**Source:** [azhi-ss/academic-figure-skills](https://www.skills.sh/azhi-ss/academic-figure-skills) via skills.sh - 1.3K combined installs across 18 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 274 stars, MIT license, `main` branch, last pushed 2026-12-09, three skill folders (fig-analyze, fig-draw, fig-pptx) plus docs, evals and examples, 129 files.
**Category:** Academic paper figure generation, analysis and editable PPTX
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 24 Pass, 8 Warn, 1 Fail.

Academic Figure Skills is a bilingual (English and Chinese) skill suite for turning repositories, paper drafts and reference figures into evidence-grounded academic figures. The current suite is three independently installable skills: fig-analyze reads the material, fig-draw picks a style and generates, and fig-pptx converts an accepted diagram into an editable PowerPoint only after the user agrees. The README documents version 4.8.0.

skills.sh indexes 18 listings, but the current repository tree holds only the three skill folders. The pre-4.0 skills (academic-figure-designer, academic-repo-analyzer, academic-figure-draft-analyzer, academic-figure-architecture-extractor and others) were merged into fig-draw and fig-analyze, and a further group of listings carries no separate directory in the tree.

## Installation

```bash
# Global install of all skills (recommended)
npx skills add Azhi-ss/academic-figure-skills -g --all

# List skills without installing
npx skills add Azhi-ss/academic-figure-skills -l

# Install one skill
npx skills add Azhi-ss/academic-figure-skills -g -s fig-draw -y

# Update to latest main
npx skills update Azhi-ss/academic-figure-skills -g -y

# List installed skills
npx skills list -g
```

A full URL works too: `npx skills add https://github.com/Azhi-ss/academic-figure-skills -g --all`. For manual install, clone the repository and symlink each skill directory into the agent's skills path.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fig-draw | 175 | Design academic figures and architecture diagrams, construct or revise prompts, and render with audit. |
| fig-analyze | 167 | Turn repos, paper drafts and reference figures into evidence-grounded handoff specs without rendering. |
| fig-pptx | 164 | Convert an accepted diagram into an editable multi-layer PPTX or vector-text SVG/PDF with real text boxes. |
| Academic Figure Color Expert | 90 | Color and palette guidance that now ships in fig-draw references; no separate directory in the current tree. |
| Academic Paper Analyzer & Figure Planner | 89 | Analysis and figure planning folded into fig-analyze; no separate directory in the current tree. |
| Academic Figure Workflow Orchestrator | 89 | Multi-step figure workflow now covered by fig-draw; no separate directory in the current tree. |
| Academic Figure Architecture Extractor & Analyzer | 85 | Architecture extraction folded into fig-analyze; no separate directory in the current tree. |
| Academic Figure Prompt - Modern ML Airy Style | 85 | Style prompt for the modern pastel airy look, now a fig-draw reference; no separate directory in the current tree. |
| academic-repo-analyzer | 84 | Retired listing merged into fig-analyze in 4.0.0; no separate directory in the current tree. |
| academic-figure-workflow | 60 | Retired listing; the full figure workflow is now covered by fig-draw. |
| academic-figure-architecture-extractor | 49 | Retired listing merged into fig-analyze in 4.0.0. |
| Academic Figure Prompt | 48 | Prompt construction now lives in fig-draw; no separate directory in the current tree. |
| academic-figure-designer | 48 | Retired listing merged into fig-draw in 4.0.0. |
| academic-figure-draft-analyzer | 46 | Retired listing merged into fig-draw and fig-analyze in 4.0.0. |

The remaining 4 indexed listings range from 1 to 8 installs.

## Why This Matters for Hermes Agents

Academic figures are a place where agents fail visibly: a diagram that looks polished but does not match the paper's evidence is worse than no diagram. This suite front-loads evidence-grounded analysis through fig-analyze, which produces handoff specs before any image prompt is written, so a Hermes agent renders from structure rather than vibes.

The workflow enforces an order that prevents the usual collapse into one pretty-but-wrong image: understand what the reader needs to see, pick a style before layout, write edges and anchors as text, render, then check against the source. Style selection happens before layout is frozen, not as an afterthought adjective.

RenderAudit v2 binds each review record to the image and spec SHA-256, so audits are tied to an exact render instead of a floating opinion. And fig-pptx solves the downstream problem of rasterized text by producing an editable PPTX with real text boxes, which matters when a colleague has to edit the figure later.

## Usage

| You say | What happens |
|---|---|
| "Analyze this repo and figure out what figures it needs" | Loads fig-analyze and produces architecture and figure plans without rendering. |
| "Design a figure for my paper, show me style previews first" | Loads fig-draw, shows six style previews, then writes a spec and renders after you choose. |
| "Turn this accepted diagram into an editable PowerPoint" | Loads fig-pptx and rebuilds it with real text boxes instead of rasterized text. |
| "Diagnose why this figure prompt draws a mess" | Loads fig-draw and reports the problem points and a minimal fix without changing files. |
| "Match Figure 2 of this paper's style, do not copy content" | Loads fig-draw in reference-led mode and inherits composition without the source's topology. |
| "Fix the garbled text and transparent background on this figure" | Loads fig-draw for a targeted revision, then audits the result again. |

## Verification

Confirm the three skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Azhi-ss/academic-figure-skills/main/fig-draw/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Azhi-ss/academic-figure-skills/main/fig-analyze/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Azhi-ss/academic-figure-skills/main/fig-pptx/SKILL.md | head -8
```

After install, run `python3 scripts/validate_skill_pack.py` from the repository to confirm the repository structure.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fig-draw | Pass | Pass | Warn |
| fig-analyze | Pass | Pass | Warn |
| fig-pptx | Fail | Pass | Pass |
| Academic Figure Color Expert | not parsed | not parsed | not parsed |
| Academic Paper Analyzer & Figure Planner | not parsed | not parsed | not parsed |
| Academic Figure Workflow Orchestrator | not parsed | not parsed | not parsed |
| Academic Figure Architecture Extractor & Analyzer | not parsed | not parsed | not parsed |
| Academic Figure Prompt - Modern ML Airy Style | not parsed | not parsed | not parsed |
| academic-repo-analyzer | Pass | Pass | Pass |
| academic-figure-workflow | Pass | Pass | Warn |
| academic-figure-architecture-extractor | Pass | Pass | Warn |
| Academic Figure Prompt | not parsed | not parsed | not parsed |
| academic-figure-designer | Pass | Pass | Pass |
| academic-figure-draft-analyzer | Pass | Pass | Warn |
| academic-figure-analyzer | Pass | Pass | Warn |
| fig1-draw | Pass | Pass | Warn |
| fig1-analyze | Pass | Pass | Warn |
| Academic Skill Eval Team | not parsed | not parsed | not parsed |

The sample shows 24 Pass, 8 Warn and 1 Fail across the three scanners. The single Fail is fig-pptx on Gen Agent Trust Hub, and all eight Warn cells are Snyk warnings. Seven listings return "not parsed" on every scanner, so no verdict is recorded for them; check their skills.sh pages directly before relying on them.

## Limitations

- Snapshot data, verified 2026-12-29: 1,304 combined installs across 18 indexed listings; 274 GitHub stars; MIT; last pushed 2026-12-09. Counts drift over time.
- The install index outruns the tree: 18 listings carry install counts but only fig-analyze, fig-draw and fig-pptx have skill directories in the current repository; the rest are retired, merged or have no tree counterpart.
- Seven listings return "not parsed" on all three security scanners, so their security posture is unrecorded here.
- fig-pptx uses local OCR erasure; it runs zero-dependency on macOS but Linux and Windows need `uv run --with rapidocr,onnxruntime,pillow,numpy,python-pptx`.
- Generation depends on the agent's image tools (Codex image_gen in-session); vector rendering uses HTML/CSS plus SVG or Typst.
- The README is Chinese-first with an English mirror; image prompts and FigureSpec JSON are written in English.

## Related

- [Academic Figure Generator - Paper Figure Skill Setup](/hermes/skills/catalog/ligphidonk-academic-figure-generator-setup)
- [Happy Figure Skill - Scientific Figure Prompts Setup](/hermes/skills/catalog/baikemark-happy-figure-skill-setup)
- [Academic PPTX Skill - Communication-First Deck Setup](/hermes/skills/catalog/gabberflast-academic-pptx-skill-setup)
- [Claude Code Academic Workflow - Research Suite Setup](/hermes/skills/catalog/pedrohcgs-claude-code-my-workflow-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `-g --all`; three skills make a small, fast-loading list.
- Run fig-analyze on unfamiliar material before fig-draw so rendering starts from a grounded spec.
- Pick a style before layout; the first generation pauses for a six-style preview when no style is named.
- Treat RenderAudit v2 as a checklist, not proof; it cannot look at the image, so still eyeball the render.
- Skip fig-pptx for quantitative plots whose data points must stay pixel-exact.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
