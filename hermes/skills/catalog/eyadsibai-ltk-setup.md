---
title: "LTK - Claude Code Development Toolkit Setup"
description: "eyadsibai/ltk: 9.6K combined installs across 96 indexed listings. Claude Code plugin with skills, commands, agents and hooks for development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/eyadsibai-ltk-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "development workflow", "document automation"]
---

# LTK - Setup Guide

**Source:** [eyadsibai/ltk](https://www.skills.sh/eyadsibai/ltk) via skills.sh - 9.6K combined installs across 96 indexed listings; first seen 2026-12-01 (Dec 1 morning sweep)

**GitHub:** [eyadsibai/ltk](https://github.com/eyadsibai/ltk), 7 stars, no LICENSE file, branch master, last pushed 2026-01-15, not archived. Skills live in plugins/<plugin>/skills/<name>/SKILL.md across seven plugin directories (ltk-core, ltk-data, ltk-design, ltk-devops, ltk-engineering, ltk-github, ltk-product).

**Category:** Claude Code Plugin - development toolkit with skills, commands, agents, hooks and MCP servers

**Quality Tier:** 🟠 Community tier. Of 20 sampled skills the three scanners returned 51 Pass, 5 Warn and 1 Fail cells with 3 cells not parsed; the lone Fail is image-enhancement on Gen Agent Trust Hub, and no LICENSE file ships, so treat the suite as community-grade.

ltk is a Claude Code plugin by eyadsibai, described in its README as "Your personal development toolkit for Claude Code - extensible, per-project, and smart." It packages four component types: skills that load automatically from context, commands invoked as /ltk:name, agents that review code after edits, and hooks that fire on session events, plus optional MCP integrations for GitHub, PostgreSQL and SQLite.

skills.sh indexes 96 listings for the repo. The README banner counts 35 skills, 16 commands, 7 agents, 4 hooks and 3 MCP servers, while its own inventory section lists 30 skills and 15 commands, so the index already outruns the README. ltk adapts the obra/superpowers development-workflow skills (verification-before-completion, systematic-debugging, test-driven-development, writing-plans, executing-plans and others) into the plugin and keeps superpowers as a git submodule for reference.

## Installation

Clone the repo and install the plugin into a project:

```bash
git clone https://github.com/eyadsibai/ltk.git
cd ltk
./install.sh /path/to/your/project
```

install.sh copies the plugin into the project's .claude-plugin/ directory and creates .claude/ltk.local.md for per-project config. Then start Claude Code from the project:

```bash
cd /path/to/your/project
claude
```

For development, install as a symlink so edits sync automatically:

```bash
./install.sh -l /path/to/project
```

Or load without installing:

```bash
claude --plugin-dir /path/to/ltk
```

Remove it later with ./uninstall.sh /path/to/project.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| document-processing | 1,293 | PDF, Excel, Word and PowerPoint document manipulation |
| file-organization | 629 | Organizing files, cleaning folders and finding duplicates |
| literature-review | 343 | Literature review, research synthesis and systematic review |
| resume-generator | 235 | Tailoring resumes and CVs for job applications |
| scientific-computing | 198 | Scientific Python (astropy, biopython, sympy, statsmodels) |
| webapp-testing | 178 | Playwright web app and end-to-end testing |
| content-writing | 175 | Writing articles, blog posts and technical content |
| agent-browser | 166 | CLI browser automation, scraping and form filling |
| stripe-payments | 161 | Stripe integration, subscriptions and checkout flows |
| vector-databases | 128 | Vector databases and similarity search (Chroma, FAISS, Qdrant) |
| scikit-learn | 124 | scikit-learn classification, regression and clustering |
| experiment-tracking | 96 | MLflow and Weights & Biases experiment tracking |
| planning-with-files | 93 | File-based planning for multi-step tasks |
| geopandas | 90 | GeoPandas geospatial and GIS analysis |
| llm-inference | 86 | Serving and optimizing LLM inference (vLLM, llama.cpp) |
| FastAPI Testing | 86 | Testing FastAPI endpoints |

The remaining 80 indexed listings range from 61 to 85 installs.

## Why This Matters for Hermes Agents

ltk is a worked example of a full Claude Code plugin rather than a bare skill list. It shows how to package four component types - passive skills, manual commands, proactive agents and event hooks - into one repo with a clear mental model for when each fires. The adapted superpowers workflow skills (verification-before-completion, systematic-debugging, test-driven-development, writing-plans and executing-plans) encode the same evidence-before-claims and plan-then-execute discipline a Hermes agent builder wants. The context-triggered skill loading, where only matched skills load their full body, mirrors Hermes SKILL.md progressive disclosure, and the using-ltk meta-skill models a self-referential instruction layer. For a builder the repo is also a cautionary case for index drift: 96 indexed listings against a README that counts 30-35 skills.

## Usage

| You say | What happens |
|---|---|
| "How do I test my FastAPI endpoints?" | The fastapi and pytest skills load and give testing guidance |
| "/ltk:scan-security" | Runs a security scan and reports vulnerabilities and secrets |
| Write some Python code | The security-analyzer and code-reviewer agents check it and suggest fixes |
| "How do I add authentication to my FastAPI app?" | fastapi, python-patterns and security-scanning skills load |
| "/ltk:create-pr" | Generates a pull request with a description |
| "Start a complex multi-step task" | planning-with-files sets up task_plan.md, findings.md and progress.md |

## Verification

After install, confirm the plugin and config landed in the project:

```bash
ls /path/to/project/.claude-plugin/
ls /path/to/project/.claude/ltk.local.md
```

Review a SKILL.md before relying on it. The repo's default branch is master, not main:

```bash
curl -sL https://raw.githubusercontent.com/eyadsibai/ltk/master/plugins/ltk-product/skills/document-processing/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| document-processing | Pass | Pass | Pass |
| file-organization | Pass | Pass | Pass |
| literature-review | Pass | Pass | Warn |
| resume-generator | Pass | Pass | Pass |
| scientific-computing | Pass | Pass | Pass |
| webapp-testing | Pass | Pass | Pass |
| content-writing | Pass | Pass | Pass |
| agent-browser | Pass | Pass | Warn |
| stripe-payments | Pass | Pass | Warn |
| vector-databases | Pass | Pass | Pass |
| scikit-learn | Pass | Pass | Pass |
| experiment-tracking | Pass | Pass | Pass |
| planning-with-files | Pass | Pass | Pass |
| geopandas | Pass | Pass | Pass |
| llm-inference | Pass | Pass | Pass |
| FastAPI Testing | not parsed | not parsed | not parsed |
| context-optimization | Pass | Pass | Pass |
| nanobanana | Pass | Pass | Warn |
| image-enhancement | Fail | Pass | Warn |
| Branding | Pass | Pass | Pass |

Of the 20 sampled skills, 51 of 60 verdict cells are Pass, 5 Warn and 1 Fail, with 3 cells not parsed (FastAPI Testing). The only Fail is image-enhancement on Gen Agent Trust Hub. The repo ships no LICENSE file, so confirm licensing before production use or redistribution.

## Limitations

- Snapshot data, verified 2026-12-01: 9,607 combined installs across 96 indexed listings; 7 GitHub stars; no license; last pushed 2026-01-15. Counts drift over time.
- The default branch is master, not main; every raw URL and Verification snippet above uses master.
- The install index (96 listings) outruns the README, which counts 30-35 skills and 15-16 commands; some indexed names map to nested tree paths rather than a top-level skill directory.
- No LICENSE file in the repo; treat it as source-available and confirm before production embedding or redistribution.
- The security scan sampled only 20 of 96 listings; one sampled skill (image-enhancement) fails Gen Agent Trust Hub.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup)
- [K2F - Document Generation Skills Setup](/hermes/skills/catalog/k2f-setup)
- [PowerPoint - Create, Read, Edit .pptx Decks Setup](/hermes/skills/catalog/powerpoint-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Skills auto-load from context; keep descriptions specific so they only fire when relevant.
- Use the symlink install (./install.sh -l) while developing the plugin so edits sync immediately.
- Edit .claude/ltk.local.md for per-project settings such as quality threshold and security ignore patterns.
- Namespace commands with /ltk: so they never collide with other plugins.
- Run ./scripts/update-submodules.sh then /ltk:sync-submodules to pull new patterns from superpowers.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
