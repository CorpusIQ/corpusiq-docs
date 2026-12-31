---
title: "Claude Global Skills - Galaxy and Bioinformatics Setup"
description: "delphine-l/claude_global: 5.2K combined installs across 34 listings; Claude Code skills and commands for Galaxy workflows and bioinformatics research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/delphine-l-claude_global-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "bioinformatics", "galaxy", "claude code", "research"]
---

# Claude Global Skills - Setup Guide

**Source:** [delphine-l/claude_global](https://www.skills.sh/delphine-l/claude_global) via skills.sh - 5.2K combined installs across 34 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 23 stars, no LICENSE file, main branch, last pushed 2026-11-05, skills under skills/<category>/<name>/SKILL.md with a commands/ directory and hooks/, 323 files.
**Category:** Claude Code global skills and commands (Galaxy workflows, bioinformatics, project management, collaboration)
**Quality Tier:** 🟠 Orange. 20 of 34 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

delphine-l/claude_global is a centralized Claude Code repository of skills, slash commands and hooks, symlinked into each project through a single enable-skills.sh script. The suite spans analysis, bioinformatics, databases, Galaxy, packaging, project management and VGP genome-assembly work, with claude-meta and project-management skills auto-included in every project as essentials.

The repository is notable for encoding the operating discipline of a working bioinformatics researcher: a token-efficiency skill for cost control, a systematic-debugging skill that forces root-cause investigation before fixes, and a verification-before-completion skill that requires evidence before a success claim. The commands layer adds session management, planning and git-workflow slash commands, and the hooks layer adds safety guards and a sound-notification system.

## Installation

The GitHub README installs skills by symlinking a shared checkout into each project rather than through the skills CLI. Set the metadata path once, then enable skills inside a project:

```bash
export CLAUDE_METADATA="$HOME/Workdir/claude_global"
cd /path/to/your/project
bash $CLAUDE_METADATA/enable-skills.sh
```

The setup script detects the project type and suggests skills, and always includes the claude-meta and project-management sets as essentials. The skills.sh listing command is `npx skills add delphine-l/claude_global`; the GitHub README carries no npx skills add line.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| token-efficiency | 3,029 | Token optimization for cost-effective Claude Code use: efficient file reading, command execution and model selection. |
| bioinformatics-fundamentals | 458 | SAM/BAM, AGP and sequencing-technology fundamentals, quality metrics and alignment debugging for genomics work. |
| folder-organization | 156 | Project folder structure, file naming conventions and directory standards for research and development. |
| bioinformatics-visualization | 133 | Publication-quality bioinformatics figures, including phylogenetic trees, genome browsers and iTOL datasets. |
| obsidian | 103 | Obsidian vault integration for notes, tasks, knowledge management, MOCs and the Obsidian CLI. |
| jupyter-notebook-analysis | 89 | Notebook analyses with statistical rigor, outlier handling and publication-quality visualizations. |
| managing-environments | 85 | Python venv and conda environment management with a status check before any install. |
| claude-collaboration | 72 | Team workflows for skill management, knowledge capture and version control. |
| claude-skill-management | 71 | Creating, symlinking, updating and organizing the centralized skill repository. |
| conda-recipe | 68 | Conda and bioconda recipe creation, linting, dependency management and build debugging. |
| galaxy-tool-wrapping | 55 | Galaxy tool wrapper XML, Planemo testing and tool-authoring best practices. |
| galaxy-automation | 55 | BioBlend and Planemo for the Galaxy API, workflow invocation, batch processing and dataset management. |
| scientific-publication | 54 | Iterative refinement of publication-quality scientific figures and layouts. |
| project-sharing | 54 | Organized sharing packages, from summary PDFs to fully reproducible archives. |
| galaxy-workflow-development | 52 | Galaxy .ga workflows, IWC standards, testing and optimization. |
| data-visualization | 45 | Clear scientific figures with matplotlib and seaborn, from common pitfalls to publication output. |
| data-analysis-patterns | 45 | Data aggregation, recalculation versus reuse, category management and analytical accuracy. |

The remaining 17 indexed listings range from 3 to 43 installs.

## Why This Matters for Hermes Agents

This suite packages the operating discipline of a working bioinformatics researcher into skills and slash commands an agent can reuse. The claude-meta set is the highest-value layer: verification-before-completion forces an agent to prove a claim before reporting work done, and systematic-debugging requires a root cause before proposing a fix, which matters when a pipeline takes hours and a wrong result is expensive.

The Galaxy and VGP skills encode domain workflows for tool wrapping, workflow development and genome assembly that are otherwise spread across scattered documentation, so an agent gets tested recipes instead of reinventing them. Project management and collaboration skills keep a research project shareable and reproducible, from conda recipes to publication figures.

Builders who run Hermes agents against scientific workloads get one checkout that every project symlinks to, which means a single update propagates everywhere rather than per-project copies drifting out of sync.

## Usage

| You say | What happens |
|---|---|
| "Debug my failed Galaxy workflow" | Loads systematic-debugging, walks the four-phase root-cause flow, then applies galaxy-workflow-development fixes. |
| "Wrap this tool for Galaxy" | Loads galaxy-tool-wrapping and writes wrapper XML with Planemo testing. |
| "Clean up my project folders" | Loads folder-organization and applies naming conventions and directory standards. |
| "Make a publication-quality figure" | Loads data-visualization and produces matplotlib figures with journal style presets. |
| "Back up my project before I share it" | Loads data-backup, detects the project type and writes a cleaned rolling backup. |
| "Prepare a reproducible package for review" | Loads project-sharing and builds a summary-to-full archive with cleaned notebooks. |
| "Check my environment before I install" | Loads managing-environments, checks the venv or conda state and confirms before installing. |

## Verification

Confirm two skill files exist on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/delphine-l/claude_global/main/skills/claude-meta/token-efficiency/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/delphine-l/claude_global/main/skills/bioinformatics/fundamentals/SKILL.md | head -8
```

After enabling, check the symlinked skills directory inside the project and read a SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| token-efficiency | Pass | Pass | Pass |
| bioinformatics-fundamentals | Pass | Pass | Warn |
| folder-organization | Pass | Pass | Pass |
| bioinformatics-visualization | Pass | Pass | Pass |
| obsidian | Pass | Pass | Pass |
| jupyter-notebook-analysis | Pass | Pass | Warn |
| managing-environments | Pass | Pass | Pass |
| claude-collaboration | Pass | Pass | Pass |
| claude-skill-management | Pass | Pass | Warn |
| conda-recipe | Pass | Pass | Pass |
| galaxy-tool-wrapping | Pass | Pass | Pass |
| galaxy-automation | Pass | Pass | Fail |
| scientific-publication | Pass | Pass | Pass |
| project-sharing | Pass | Pass | Pass |
| galaxy-workflow-development | Pass | Pass | Pass |
| data-visualization | Pass | Pass | Pass |
| data-analysis-patterns | Pass | Pass | Warn |
| verification-before-completion | Pass | Pass | Pass |
| data-backup | Warn | Pass | Pass |
| systematic-debugging | Pass | Pass | Pass |

The sample covers 20 of 34 indexed listings, with 54 Pass, 5 Warn and 1 Fail across the three scanners. The single Fail cell is galaxy-automation (Snyk); the Warn cells are bioinformatics-fundamentals, jupyter-notebook-analysis, claude-skill-management and data-analysis-patterns (Snyk) plus data-backup (Gen Agent Trust Hub). The other 14 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-31: 5,156 combined installs across 34 indexed listings; 23 GitHub stars; no LICENSE file; last pushed 2026-11-05. Counts drift over time.
- Only 20 of the 34 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The skills.sh listing names diverge from the repo directory names in a few places (jupyter-notebook-analysis versus jupyter-notebook, claude-collaboration versus collaboration), so the install index and the tree do not match one to one.
- Installation is Claude Code specific through enable-skills.sh: a shared global checkout, not a standard per-project install.
- The repository has no LICENSE file, so treat licensing as unresolved before commercial reuse.

## Related

- [bioSkills - Bioinformatics Agent Skills Setup](/hermes/skills/catalog/gptomics-bioskills-setup)
- [SciAgent Skills - Bioinformatics & Life Science Suite Setup](/hermes/skills/catalog/jaechang-hits-sciagent-skills-setup)
- [Jupyter Live Kernel - Interactive Python REPL Setup Guide](/hermes/skills/catalog/jupyter-live-kernel-setup)
- [Token Efficiency - Token Waste Reduction Skill Setup](/hermes/skills/catalog/undefdev-token-efficiency-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the claude-meta and project-management skills symlinked everywhere; they are the auto-included essentials every project relies on.
- Prefer the GitHub README enable-skills.sh flow so every project shares one source that auto-updates.
- Leave the safety hooks on: git-guard.sh and protect-files.sh block destructive git and file edits.
- Follow the token-efficiency model guidance (Opus for learning, Sonnet for development) to control spend.
- Load verification-before-completion and systematic-debugging first; they gate every other workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
