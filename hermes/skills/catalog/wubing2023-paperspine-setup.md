---
title: "PaperSpine - Academic Paper Workflow Setup"
description: "Setup guide for wubing2023/paperspine: 4.4K combined installs across 14 indexed listings; LaTeX paper writing, audit and humanize workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wubing2023-paperspine-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "academic writing", "latex", "research"]
---

# PaperSpine - Academic Paper Workflow Setup

**Source:** [wubing2023/paperspine](https://www.skills.sh/wubing2023/paperspine) via skills.sh - 4.4K combined installs across 14 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 6582 stars, MIT license, `main` branch, last pushed 2026-12-07. The `paper-spine` skill ships as dist editions for Claude, Codex, Hermes and OpenClaw under `dist/`, with the V6 source editions under `paperspine5/core/` and a `paperFig` figure skill under `paperspine5/core/02_PaperFigure/`.

**Category:** Academic writing (LaTeX papers, audit, rewrite, citation)

**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 34 Pass, 5 Warn, 3 Fail.

wubing2023/paperspine is an AI for science skill suite that takes a research question, results or a draft and delivers an evidence-bound, editable paper from chat. The 14 indexed listings cover the full workflow plus stage skills for LaTeX, audit, rewrite, build, research, humanize, intake, citation, update, translate and a figure skill, with the paper-spine umbrella carrying 1,303 of the 4,362 combined installs.

PaperSpine is distributed as release ZIPs with an edition manager rather than a single skills.sh command, and it keeps writing and science traceable separately: Followwriting points back to reference passages while the paper's claims come from its own evidence.

## Installation

PaperSpine installs from a release ZIP with an edition manager rather than a single skills.sh command. Start with the agent-readable guide, which asks the agent to choose an edition and verify the ZIP:

```text
Install PaperSpine for this host. Read the official guide first.
https://wubing2023.github.io/PaperSpine/v6/llms.txt

Choose the edition that fits my task and environment.
Verify the ZIP with SHA-256. After installing, confirm the version and tell me how to invoke the Skill.
```

Then download the ZIP, check it against the SHA-256 checksum list, and run the manager from the extracted folder:

```bash
python -B edition_manager.py install "<original ZIP path>" --sha256 <SHA256>
```

The manager requires Python 3.12+ and supports update checks, upgrades, rollback and uninstall. Three editions are available: the Full Workflow Skill (call `$paper-spine`), the Skills Pack for stage-level work, and the Windows web workbench plugin.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| paper-spine | 1,303 | Research, write, review and deliver evidence-bound papers in one task, with real files and editable outputs. |
| paper-spine-latex | 361 | LaTeX compilation and export validation for the editable manuscript. |
| paper-spine-audit | 355 | Audit the paper's claims against its sources and evidence. |
| paper-spine-rewrite | 353 | Rewrite sections against reference papers while keeping estimates and claim scope. |
| paper-spine-build | 344 | Build and package the editable manuscript and supporting artifacts. |
| paper-spine-research | 337 | Literature review and analysis from the study's own data. |
| paper-spine-humanize | 243 | Humanize AI-written prose for a natural voice. |
| paper-spine-intake | 226 | Intake and scope paper work from a question, results or draft. |
| paper-spine-citation | 211 | Citation support and reference verification. |
| paper-spine-update | 209 | Update and revise the paper in the same task. |
| paper-spine-translate | 207 | Translate paper content between languages. |
| paper-spine-ui | 204 | Local workbench interface for previews and feedback. |
| paperFig | 8 | Scientific figure generation and validation. |
| paper-spine-web | 1 | Optional local workbench for graphical configuration, previews and downloads. |

All 14 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

PaperSpine turns an academic paper into a single task an agent can run end to end, from literature review and analysis to a LaTeX manuscript with traceable evidence. The umbrella paper-spine skill orchestrates intake, drafting, audit and packaging, so a Hermes agent working on a research paper does not have to hand off between a writing tool, a figure tool and a citation checker. The stage skills split the workflow for focused passes: paper-spine-audit checks which claims the sources and figures support, paper-spine-rewrite revises sections against reference papers, and paperFig produces vector figures with their code. Keeping the writing and the science traceable separately is the core idea: Followwriting points to the reference passages that shaped the structure while the paper's claims come from the study's own results, which makes review part of the same paper instead of a separate pass. For an agent delivering editable manuscripts with data and figure provenance, that evidence trail is the value, not just the prose.

## Usage

| You say | What happens |
|---|---|
| "Write a paper from my research question" | paper-spine scopes the work and drafts an evidence-bound manuscript. |
| "Revise the Results with these reference papers" | paper-spine-rewrite applies Followwriting while keeping estimates and claim scope. |
| "Check which claims my sources support" | paper-spine-audit flags the weak claims for revision. |
| "Make a vector figure from these analysis outputs" | paperFig builds the figure and includes the figure code. |
| "Export the editable manuscript and artifacts" | paper-spine-build packages the manuscript, reading copy and supporting files. |
| "Humanize my AI-written draft" | paper-spine-humanize rewrites the prose for a natural voice. |
| "Open the local workbench" | paper-spine-web starts the optional browser interface. |

## Verification

After installing through the edition manager, confirm the version it reports, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/wubing2023/paperspine/main/dist/claude/skills/paper-spine/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| paper-spine | Warn | Warn | Fail |
| paper-spine-latex | Pass | Pass | Pass |
| paper-spine-audit | Pass | Pass | Pass |
| paper-spine-rewrite | Pass | Pass | Pass |
| paper-spine-build | Pass | Pass | Pass |
| paper-spine-research | Pass | Pass | Pass |
| paper-spine-humanize | Pass | Pass | Pass |
| paper-spine-intake | Warn | Warn | Pass |
| paper-spine-citation | Pass | Pass | Pass |
| paper-spine-update | Pass | Pass | Fail |
| paper-spine-translate | Pass | Pass | Fail |
| paper-spine-ui | Pass | Pass | Pass |
| paperFig | Pass | Pass | Pass |
| paper-spine-web | Pass | Pass | Warn |

The sample covers 14 of the 14 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 4,362 combined installs across 14 indexed listings; 6582 GitHub stars; MIT; last pushed 2026-12-07. Counts drift over time.
- The install index outruns the tree: 11 of the 14 stage-skill listings have no matching SKILL.md in the current main-branch tree, because the Skills Pack is distributed through release ZIPs rather than the git tree.
- Installation goes through a ZIP plus the edition manager (Python 3.12+), not a single skills.sh command; SHA-256 verification is required.
- The sampled verdicts include 3 Fail cells (paper-spine, paper-spine-update, paper-spine-translate) and Warn cells (paper-spine, paper-spine-intake, paper-spine-web), so review the security pages before production use.
- Installs are concentrated in the paper-spine umbrella (1,303); paperFig (8) and paper-spine-web (1) sit near the floor.

## Related

- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)
- [Academic Writing Skills - Paper Workflow](/hermes/skills/catalog/academic-writing-skills-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `$paper-spine` for whole-paper work; call stage skills only when a single stage like figures, audit or rewrite is needed.
- Verify the ZIP against the checksum list before installing and keep the original ZIP path for the manager.
- Use Followwriting to reuse a reference paper's structure while writing from your own results, so claims stay evidence-bound.
- Save the selected figure and critique alongside the editable manuscript, so a revision can revisit the evidence.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
