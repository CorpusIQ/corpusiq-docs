---
title: "Dangeles Claude Skills - Research Pipeline Setup"
description: "dangeles/claude: 1.3K combined installs across 59 listings; research and scientific-analysis skills that orchestrate Claude Code agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dangeles-claude-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "research", "scientific analysis", "literature review"]
---

# Dangeles Claude Skills - Setup Guide

**Source:** [dangeles/claude](https://www.skills.sh/dangeles/claude) via skills.sh - 1.3K combined installs across 59 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 7 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-08-10, skills under `claude-config/skills/<name>/SKILL.md`, 439 files.
**Category:** Research and scientific-analysis workflows (literature review, statistics, CFD simulation, essay and document pipelines)
**Quality Tier:** 🟡 Yellow. 20 of 59 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

dangeles/claude is a personal Claude Code configuration repository built around a bidirectional sync system, with 59 indexed listings of research and scientific-analysis skills. The skills are orchestrated agent personas that chain into pipelines: a literature-review manager dispatches specialist researchers, a scientific-analysis architect plans multi-chapter analyses, and an essay pipeline writes and fact-checks blog essays.

The suite spans quantitative and experimental work, from statistics and deterministic mathematics to CFD bioreactor simulation, plus supporting roles like requirements analysis, edge-case planning and completion verification. Because it is a working Claude Code config rather than a polished product, it is a close look at how one power user organizes a full research automation stack.

## Installation

Install the skills via skills.sh:

```bash
npx skills add dangeles/claude
```

The GitHub README carries no `npx skills add` line of its own; its setup is a config-sync workflow (`pip install pyyaml`, then `./sync-config.py pull` or `./sync-config.py push`), which moves the `claude-config/` tree between the repository and `~/.claude`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| procurement | 150 | Match equipment specs to vendors and map the sourcing landscape. |
| bioinformatician | 64 | Build omics data pipelines, statistical tests and bioinformatics workflows in Python/R. |
| statistician | 62 | Select statistical methods, run power analysis and guide uncertainty quantification. |
| mathematician | 60 | Design deterministic algorithms and select numerical methods. |
| cfd-reviewer | 59 | Adversarial review of CFD simulation plans and generated code. |
| cfd-mathematician | 37 | Mathematical analysis of FEM formulations and stability for CFD. |
| consistency-auditor | 34 | Verify quantitative parameter consistency across documents. |
| researcher | 31 | Source quantitative parameters from primary literature with citations. |
| cfd-bioreactor | 30 | Simulate flow and species transport through bioreactor geometries with FEniCSx. |
| requirements-analyst | 28 | Refine vague requirements and undefined scope before implementation. |
| completion-verifier | 28 | Verify requirements, tests and edge cases before marking work complete. |
| edge-case-analyst | 27 | Identify failure scenarios before implementing a feature. |
| literature-researcher | 25 | Discover and survey literature for deep reviews, dispatched by lit-pm. |
| software-developer | 24 | Deprecated entry point that routes to python-developer. |
| systematic-troubleshooter | 22 | Systematically debug errors, bugs and unexpected behavior. |
| fact-checker | 22 | Verify quantitative claims trace to inline citations. |

The remaining 43 indexed listings range from 2 to 20 installs.

## Why This Matters for Hermes Agents

Research automation is hard to do well because the failure modes are subtle: an analysis proceeds on unverified parameters, a literature review skips the statistical method selection, or a task is marked complete without checking edge cases. This suite encodes those checks as named skills with explicit hand-off boundaries, so an agent follows a review pipeline instead of improvising one.

The orchestration pattern is the reusable part. Personas like lit-pm, scientific-analysis-architect and programming-pm exist to dispatch specialist skills and validate their hand-offs, which is a template a Hermes builder can copy for any multi-stage research or analysis workflow.

The suite is also honest about its own drift: software-developer is marked deprecated and routes to python-developer, which shows how a maintained skill set should retire superseded entries rather than leave them ambiguous.

## Usage

| You say | What happens |
|---|---|
| "Review the literature on this topic" | Loads lit-pm, which dispatches literature-researcher and lit-synthesizer in stages. |
| "Check these numbers against the sources" | Loads fact-checker and verifies every quantitative claim traces to a citation. |
| "Is this task actually done?" | Loads completion-verifier and checks requirements, tests and edge cases. |
| "Plan this RNA-seq analysis" | Loads scientific-analysis-architect and drafts a multi-chapter analysis plan. |
| "Why does this run keep failing?" | Loads systematic-troubleshooter and works the bug through hypothesis tests. |
| "Simulate flow through this bioreactor" | Loads cfd-bioreactor and drives the FEniCSx simulation workflow. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dangeles/claude/main/claude-config/skills/procurement/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dangeles/claude/main/claude-config/skills/statistician/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| procurement | Pass | Pass | Pass |
| bioinformatician | Pass | Pass | Pass |
| statistician | Pass | Pass | Pass |
| mathematician | Pass | Pass | Pass |
| cfd-reviewer | Pass | Pass | Pass |
| cfd-mathematician | Pass | Pass | Pass |
| consistency-auditor | Pass | Pass | Pass |
| researcher | Pass | Pass | Warn |
| cfd-bioreactor | Pass | Pass | Pass |
| requirements-analyst | Pass | Pass | Pass |
| completion-verifier | Pass | Pass | Pass |
| edge-case-analyst | Pass | Pass | Pass |
| literature-researcher | Pass | Pass | Warn |
| software-developer | Pass | Pass | Pass |
| systematic-troubleshooter | Pass | Pass | Pass |
| fact-checker | Pass | Pass | Pass |
| senior-developer | Pass | Pass | Pass |
| lit-synthesizer | Pass | Pass | Pass |
| essay-pipeline | Pass | Pass | Pass |
| scientific-analysis-architect | Pass | Pass | Pass |

The sample covers 20 of 59 indexed listings, with 58 Pass and 2 Warn across the three scanners and no Fail cells. The two Warn cells (Snyk) land in researcher and literature-researcher. The other 39 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 1,262 combined installs across 59 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-08-10. Counts drift over time.
- The repository has no LICENSE file, although the README states MIT; treat licensing as unconfirmed rather than a standard permissive grant.
- Only 20 of the 59 indexed listings carry a sampled security verdict above; the other 39 are unreviewed here.
- This is a personal Claude Code configuration repo (7 stars), so it may not be maintained with the same rigor as a product repository.
- Several listings are orchestration personas whose value only appears when dispatched by another skill in the suite.

## Related

- [Scientific Agent Skills - Research Workflow Setup](/hermes/skills/catalog/scientific-agent-skills-setup)
- [Claude Scholar - Research Pipeline for Agents](/hermes/skills/catalog/claude-scholar-setup)
- [CCFA Skills - Academic Paper and Research Suite](/hermes/skills/catalog/ccfa-skills-setup)
- [bioSkills - Bioinformatics Agent Skills Setup](/hermes/skills/catalog/gptomics-bioskills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Follow the sync-config workflow when modifying config; the repository is the source of truth, not `~/.claude`.
- Dispatch persona skills through their orchestrator (for example lit-pm), not standalone, so the hand-off contract holds.
- Treat software-developer as deprecated and route to python-developer.
- Read a skill's SKILL.md to see which specialist it explicitly routes to, since the suite names its not-for cases precisely.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
