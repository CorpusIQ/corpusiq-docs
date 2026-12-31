---
title: "Light-Science Skills - Connected Research Workflow Setup"
description: "light0305/light-science: 2.6K combined installs across 51 listings; connected research skills spanning literature, experiments, figures and writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/light0305-light-science-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "scientific research", "academic writing", "paper workflow"]
---

# Light-Science Skills - Setup Guide

**Source:** [light0305/light-science](https://www.skills.sh/light0305/light-science) via skills.sh - 2.6K combined installs across 51 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 1,247 stars, MIT license, `master` branch, last pushed 2026-11-08, one skill per top-level folder (`<skill>/SKILL.md`) plus a nested Chart skill and four Diagram sub-skills, 2,020 files.
**Category:** Scientific research workflow (literature, ideas, design, experiments, analysis, journal selection, writing, figures, review, patents, software copyright)
**Quality Tier:** 🟠 Orange. 20 of 51 sampled skills, 3 scanners each: 42 Pass, 14 Warn, 4 Fail.

Light-Science (formerly Light-skills) is a research skills suite for AI agents from Light0305. It connects literature search, ideation, design, experiments, analysis, journal selection, writing, figures and review into one project that can keep moving forward. Project memory records the reasons behind research decisions, and a leader skill coordinates the next step, so every revision traces back to a concrete source, version and artifact.

The README counts 15 main skills plus four Diagram entries, 19 in total, while skills.sh indexes 51 listings, many of them sub-capabilities or alternate names. The skill instructions are written in Chinese and several skills reply in Chinese by default.

## Installation

```bash
npx skills@latest add Light0305/Light-Science
npx skills@latest add https://github.com/Light0305/Light-Science/tree/master/light-chart/skills/light-chart
npx skills@latest add Light0305/Light-Science --skill light-write
```

The first command installs the top-level skills; the second adds Chart, which lives in a nested folder. Pick the same agent and install scope both times so Chart lands in the same place. The Diagram entry keeps its four sub-skill folders, each installable on its own. Windows uses `npx.cmd skills@latest add` with the same arguments, and for a project-level install you change into the target project first.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| light-software-copyright | 114 | Prepare Chinese software copyright filing materials (feature description, source code deposit, user manual) from real software. |
| light-write | 77 | Draft, restructure, polish, translate and consistency-check scientific manuscripts from author-provided evidence. |
| literature-search | 77 | Literature search, screening, full-text retrieval, close reading, translation, citation checking and evidence synthesis (the light-literature skill). |
| light-review | 75 | Pre-submission internal review of a manuscript, figures and tables, producing evidence-grounded issues and a repair plan. |
| light-leader | 74 | Coordinate a research project or cross-stage task, restore context and dispatch the next skill from the evidence. |
| light-memory | 72 | Keep source-linked project memory, recall decisions, resume work across chats and flag stale or conflicting context. |
| light-journal-select | 71 | Select and verify submission journals from results, an outline, an abstract or a manuscript, with a writing brief. |
| light-analysis | 71 | Analyze experiment results, error and uncertainty, and decide the next bounded research step. |
| light-patent | 70 | Prepare patent materials (disclosure, claims, specification, abstract, drawings) from papers, code or experiment records. |
| light-diagram | 70 | Produce non-data scientific figures end to end, from intent and prompts to editable Illustrator, PowerPoint or Visio output. |
| light-idea | 69 | Generate, challenge and prioritize evidence-grounded research ideas from literature notes. |
| light-experiment | 69 | Execute and document computational experiments from a frozen design, with logs, raw outputs and quality checks. |
| light-design | 69 | Turn a research idea into an executable study or experiment plan with controls, metrics, budgets and decision rules. |
| light-crawl | 69 | Build reproducible web or app data acquisition crawlers with verifiable, resumable extraction for research datasets. |
| light-typesetting | 63 | Typeset manuscript delivery (LaTeX or PDF build); an indexed listing with no separate SKILL.md folder in the current tree. |
| light-literature-search | 62 | Literature search and evidence synthesis (the light-literature skill, indexed alongside literature-search). |

The remaining 35 indexed listings range from 16 to 61 installs.

## Why This Matters for Hermes Agents

Research is a long loop, not a single prompt: an idea turns into a design, a design into an experiment, results into an analysis, and only then into a paper and figures. A Hermes agent that treats each of these as one big prompt loses the trace between them. This suite splits the loop into task-scoped skills that hand off to each other, so each stage has a bounded input, a bounded output and a written reason for the next step.

The memory and leader skills matter most for long-running work. Project memory keeps why the direction changed, which plan failed and which constraints still hold, all with their sources. The leader restores that context, checks the actual files, and dispatches the right skill, so an agent can resume a paper or a revision round without re-deriving the whole project.

For builders, the suite is a worked example of how to make an agentic research pipeline auditable: every artifact carries provenance, and the review and journal-selection skills close the loop before anything ships. The cost is a Chinese-first interface, so agents should be told to answer in English when the team prefers it.

## Usage

| You say | What happens |
|---|---|
| "Move my project forward: I want to study X and I have these papers" | light-leader restores memory, checks the materials and dispatches the next skill. |
| "Find and screen the literature on my topic" | literature-search runs search, screening and full-text retrieval with citation checking. |
| "Turn this idea into a real experiment plan" | light-idea refines the idea, then light-design produces controls, metrics and decision rules. |
| "Run this experiment and document it" | light-experiment executes the frozen design and archives logs, outputs and quality checks. |
| "Analyze my results and decide what to do next" | light-analysis reports errors and uncertainty and picks the next bounded step. |
| "Draft and polish this manuscript section" | light-write drafts, restructures and consistency-checks from the author's evidence. |
| "Rebuild this mechanism figure as an editable diagram" | light-diagram generates a prompt, then reconstructs in Illustrator, PowerPoint or Visio. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Light0305/Light-Science/master/light-write/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Light0305/Light-Science/master/light-analysis/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| light-software-copyright | Pass | Pass | Pass |
| light-write | Pass | Pass | Pass |
| literature-search | Pass | Pass | Warn |
| light-review | Pass | Pass | Warn |
| light-leader | Pass | Pass | Warn |
| light-memory | Pass | Pass | Warn |
| light-journal-select | Pass | Pass | Warn |
| light-analysis | Pass | Pass | Warn |
| light-patent | Pass | Pass | Warn |
| light-diagram | Fail | Pass | Fail |
| light-idea | Pass | Pass | Warn |
| light-experiment | Pass | Pass | Fail |
| light-design | Pass | Pass | Warn |
| light-crawl | Pass | Warn | Fail |
| light-typesetting | Pass | Pass | Warn |
| light-literature-search | Pass | Pass | Pass |
| light-review-rebuttal | Pass | Pass | Warn |
| light-idea-critique | Pass | Pass | Warn |
| light-file-reading | Pass | Pass | Warn |
| light-venue-matching | Pass | Pass | Pass |

The sample covers 20 of 51 indexed listings, with 42 Pass, 14 Warn and 4 Fail across the three scanners. The Fail cells land in light-diagram (Gen Agent Trust Hub and Snyk), light-experiment (Snyk) and light-crawl (Snyk). The other 31 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-30: 2,603 combined installs across 51 indexed listings; 1,247 GitHub stars; MIT; last pushed 2026-11-08. Counts drift over time.
- Only 20 of the 51 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README counts 19 skills while skills.sh indexes 51 listings, so the exact catalog size differs by source. Several listings (for example light-typesetting) have no separate SKILL.md folder in the current tree.
- Skill instructions are written in Chinese and several skills reply in Chinese by default; ask the agent to answer in English if preferred.
- The repository is not uniformly MIT: third-party code, adapted resources, paper figures and galleries keep their own licenses.

## Related

- [Claude Scholar - Research Pipeline for Agents](/hermes/skills/catalog/claude-scholar-setup)
- [Claude Scientific Skills - AI Research Suite Setup](/hermes/skills/catalog/thegovind-claude-scientific-skills-setup)
- [Scientific Agent Skills - Research Toolkit Setup](/hermes/skills/catalog/hkphysics-scientific-agent-skills-setup)
- [Nature Paper Skills - Manuscript Workflow Setup](/hermes/skills/catalog/boom5426-nature-paper-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from a real question with the leader skill; it restores memory and only dispatches what the project actually needs next.
- Install one skill at a time with `--skill <name>`; a focused skill list loads faster and routes more reliably.
- Keep the research project directory separate from the installed skills; skills hold capability, the project holds results.
- Ask for English output explicitly when the team does not read Chinese; the instructions default to Chinese.
- Read the project memory and the latest handoff before resuming any long-running paper or revision round.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
