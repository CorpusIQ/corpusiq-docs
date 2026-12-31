---
title: "Neuromechanist Research Skills - Academic Research Setup"
description: "neuromechanist/research-skills: 1.1K combined installs across 41 listings; academic research skills for figures, manuscripts, grants and papers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/neuromechanist-research-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "academic research", "figures", "manuscripts", "grants"]
---

# Neuromechanist Research Skills - Setup Guide

**Source:** [neuromechanist/research-skills](https://www.skills.sh/neuromechanist/research-skills) via skills.sh - 1.1K combined installs across 41 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 65 stars, BSD-3-Clause license, `main` branch, last pushed 2026-12-24, skills under `plugins/<plugin>/skills/<name>/SKILL.md` across eight plugins, 478 files.
**Category:** Academic research workflows and development tooling (literature review, grants, manuscripts, figures, presentations, project lifecycle, neuroinformatics, GPU training)
**Quality Tier:** 🟠 Orange. 20 of 41 sampled skills, 3 scanners each: 49 Pass, 8 Warn, 3 Fail.

neuromechanist/research-skills is a cross-agent marketplace for academic research workflows and development tooling, with eight independently installable plugins: project, grant, manuscript, opencite, figures, presentation, neuroinformatics and ml-training. The same skills run in Claude Code, Codex, GitHub Copilot CLI and the Antigravity CLI (agy).

The repository is taught week by week in the free Agentic Research Course from the Open Science Collective and is archived on Zenodo with a DOI. Skills load on their own when a request matches them, while slash commands are reserved for workflows that need an explicit entry point. Install only the plugins you need; the opencite plugin here is a snapshot of the standalone neuromechanist/opencite plugin, and installing both makes the skills appear twice.

## Installation

`npx skills add neuromechanist/research-skills` is the skills.sh listing command; the GitHub README carries none and documents four runtime marketplaces instead.

```bash
# Claude Code
claude plugin marketplace add neuromechanist/research-skills

# Codex
codex plugin marketplace add neuromechanist/research-skills

# GitHub Copilot CLI
copilot plugin marketplace add neuromechanist/research-skills
copilot plugin install project@research-skills

# Antigravity: installs all eight plugins at once; rerun to update
agy plugin install https://github.com/neuromechanist/research-skills
```

Each plugin is independent, so install only the ones you need. The Start Here page walks through a first install and a first task, and the Install page covers per-plugin requirements, updates, the HTTPS fallback for Claude Code and the optional Antigravity agent installer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| svg-figure | 61 | Hand-author or programmatically build an SVG schematic with shapes, arrows and labels for a figure-qa agent to verify. |
| svg-primitives | 48 | Build a programmatic SVG schematic in Python (flowcharts, boxes and arrows, mm-precise diagrams) on drawsvg, svgpathtools and fontTools. |
| scientific-figure | 48 | Compose multi-panel figures at exact journal dimensions with svgutils, validate font sizes and export PDF or PNG. |
| manuscript-formatting | 46 | Format a manuscript for journal submission with Word/DOCX and LaTeX templates, references and page limits. |
| plot-styling | 45 | Style publication plots with journal-quality defaults and choose between matplotlib, seaborn, plotnine, plotly and pyvista. |
| opencite | 44 | Search for papers, find citations, look up DOIs, download PDFs and convert them to markdown via opencite. |
| pr-review-toolkit | 42 | Review pull requests and recent changes across code quality, tests, error handling, docs, types, simplification and seam review. |
| figure-qa | 42 | QA a scientific figure for journal compliance, alignment, palette and text legibility, returning a JSON verdict. |
| humanizer | 40 | Remove AI writing tells from papers, grants, abstracts and cover letters while preserving meaning. |
| manuscript-writing | 39 | Draft or revise academic manuscript sections such as intro, methods, results, discussion and abstract. |
| grant-review | 38 | Review a grant proposal with NIH and NSF criteria, scoring, readability and specific-aims critique. |
| document-processing | 36 | Extract text from PDFs, OCR documents, convert PDF to markdown and process scanned images. |
| paper-review | 35 | Peer-review a manuscript with methodological and statistical review checklists. |
| docker-packaging | 34 | Create Dockerfiles, docker-compose files and multi-stage builds to containerize a project. |
| presentation-builder | 32 | Build interactive Reveal.js presentations from JSON for talks, lectures and posters. |
| grant-writing | 32 | Draft grant proposals, specific aims and research strategy for NIH and NSF mechanisms. |
| bids-conversion | 32 | Convert neuroscience data to Brain Imaging Data Structure (BIDS) format and validate compliance. |

The remaining 24 indexed listings range from 1 to 31 installs.

## Why This Matters for Hermes Agents

The academic research lifecycle is full of repetitive, standards-heavy work: figures must hit exact journal dimensions, manuscripts must satisfy submission checklists, grants must score against NIH and NSF criteria, and neuroimaging data must land in BIDS. Each is a place where a generic agent drifts, and where an installable skill with pinned rules and reference files prevents that drift.

The figures pipeline is a good example of the suite's shape: svg-figure and svg-primitives produce schematics, scientific-figure composes panels at journal dimensions, and figure-qa returns a machine-readable verdict that drives a generate, QA, fix loop. For builders, that is a real quality gate, not a prompt. The project plugin adds lifecycle tooling (init, PR review panels, manager loop with a live board) that makes the suite useful beyond pure academia.

## Usage

| You say | What happens |
|---|---|
| "Make a publication figure for my paper" | Loads scientific-figure and composes panels at the journal's exact dimensions. |
| "QA this figure before I submit" | Loads figure-qa and runs programmatic checks plus a vision rubric, returning a JSON verdict. |
| "Write the specific aims for my R01" | Loads grant-writing and drafts specific aims against NIH requirements. |
| "Review this grant as an NIH reviewer" | Loads grant-review and scores the proposal against NIH and NSF criteria. |
| "Convert my EEG data to BIDS" | Loads bids-conversion and restructures the dataset with sidecars and validation. |
| "Humanize this grant prose" | Loads humanizer and strips AI writing tells while keeping the meaning. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/neuromechanist/research-skills/main/plugins/figures/skills/svg-figure/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/neuromechanist/research-skills/main/plugins/grant/skills/grant-writing/SKILL.md | head -8
```

After installing, confirm the plugin is present in the agent's plugin directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| svg-figure | Fail | Pass | Pass |
| svg-primitives | Pass | Pass | Pass |
| scientific-figure | Pass | Pass | Pass |
| manuscript-formatting | Pass | Pass | Pass |
| plot-styling | Pass | Pass | Pass |
| opencite | Pass | Pass | Warn |
| pr-review-toolkit | Pass | Pass | Warn |
| figure-qa | Pass | Pass | Warn |
| humanizer | Fail | Pass | Fail |
| manuscript-writing | Pass | Pass | Pass |
| grant-review | Pass | Pass | Warn |
| document-processing | Pass | Pass | Pass |
| paper-review | Pass | Pass | Warn |
| docker-packaging | Pass | Pass | Pass |
| presentation-builder | Pass | Pass | Warn |
| grant-writing | Pass | Pass | Warn |
| bids-conversion | Pass | Pass | Pass |
| update-rules | Pass | Pass | Pass |
| init-project | Pass | Pass | Pass |
| experiment-design | Pass | Pass | Warn |

The sample covers 20 of 41 indexed listings, with 49 Pass, 8 Warn and 3 Fail across the three scanners. The Fail cells land in svg-figure (Gen Agent Trust Hub) and humanizer (Gen Agent Trust Hub and Snyk). The other 21 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-30: 1,116 combined installs across 41 indexed listings; 65 GitHub stars; BSD-3-Clause; last pushed 2026-12-24. Counts drift over time.
- Only 20 of the 41 indexed listings carry a sampled security verdict above; the other 21 are unreviewed here.
- The opencite plugin is a snapshot of the standalone neuromechanist/opencite plugin; install one or the other, not both, or the skills appear twice.
- Some skills need external tools: Inkscape or cairosvg for figure export, drawsvg and fontTools for svg-primitives, and a GPU provider for runpod.
- The documentation lives off-repo at neuromechanist.github.io/research-skills, and the source is archived on Zenodo with a DOI.

## Related

- [Academic Figure Skills - Paper Figure Generation Setup](/hermes/skills/catalog/azhi-ss-academic-figure-skills-setup)
- [Academic Figure Generator - Paper Figure Skill Setup](/hermes/skills/catalog/ligphidonk-academic-figure-generator-setup)
- [Claude Scientific Skills - AI Research Suite Setup](/hermes/skills/catalog/thegovind-claude-scientific-skills-setup)
- [Scientific Agent Skills - Research Toolkit Setup](/hermes/skills/catalog/hkphysics-scientific-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugins you need; each of the eight plugins is independent.
- Ask for the result, not the skill name: skills load on their own when a request matches them.
- Route programmatic SVG figures to svg-primitives and hand-authored schematics to svg-figure, then run figure-qa on the output.
- Keep opencite installed in one place only (here or standalone) to avoid duplicate skills.
- Use the figure-qa JSON verdict to drive a generate, QA, fix loop rather than eyeballing renders.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
