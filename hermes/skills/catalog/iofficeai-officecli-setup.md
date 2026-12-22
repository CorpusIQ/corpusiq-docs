---
title: "OfficeCLI Skills - Word, Excel and PowerPoint Setup"
description: "iofficeai/officecli: 1.9K combined installs across 10 listings; create, edit and automate Word, Excel and PowerPoint files with the OfficeCLI engine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iofficeai-officecli-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "office", "docx", "xlsx", "pptx"]
---

# OfficeCLI Skills - Setup Guide

**Source:** [iofficeai/officecli](https://www.skills.sh/iofficeai/officecli) via skills.sh - 1.9K combined installs across 10 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 34,211 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-22, ten skills under `skills/<name>/SKILL.md` with 1220 files; the skills are also embedded in the OfficeCLI binary.
**Category:** Office document automation (Word, Excel, PowerPoint)
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 13 Pass, 7 Warn, 10 Fail.

OfficeCLI is a single-binary, open-source Office suite built for AI agents to read, edit and automate Word, Excel and PowerPoint files with no Office installation and no runtime dependencies. Its built-in HTML rendering engine reproduces documents at high fidelity so an agent can render, look and fix rather than guess from the document model. The ten skills layer scene-specific rules on top of that engine.

The skill set splits into three base skills (docx, xlsx, pptx) and seven scene layers: morph-ppt and morph-ppt-3d for animated decks, pitch-deck for fundraising, financial-model and data-dashboard for spreadsheets, academic-paper for documents, and word-form for fillable templates. The base skills handle any file of their type; the scene layers inherit the base rules and add a narrow workflow on top.

## Installation

The repo README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add iofficeai/officecli
```

The README's own install path is one line for an agent, which teaches it to fetch and install everything:

```bash
curl -fsSL https://officecli.ai/SKILL.md
```

For humans, download the binary from GitHub Releases and run `officecli install`, which copies the binary to your PATH and installs the officecli skill into every detected coding agent. Package managers work too: `brew install officecli`, `scoop install officecli`, or `npm install -g @officecli/officecli`. Verify with `officecli --version`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| morph-ppt | 403 | Build .pptx decks with smooth cross-slide Morph transitions and Keynote-style shape continuity. |
| officecli-pptx | 303 | Create, read, edit and combine PowerPoint files, including templates, layouts and speaker notes. |
| officecli-docx | 227 | Create, read and edit Word documents: reports, letters, templates, tracked changes and comments. |
| officecli-xlsx | 207 | Create, read and edit Excel workbooks: formulas, charts, pivot tables and CSV import. |
| morph-ppt-3d | 141 | Extend morph-ppt with GLB model insertion, cinematographic camera moves and enriched design. |
| officecli-financial-model | 138 | Build formula-driven financial models such as 3-statement, DCF, LBO and unit economics. |
| officecli-data-dashboard | 132 | Build multi-element Excel dashboards from CSV or tabular input: KPI cards, charts and sparklines. |
| officecli-academic-paper | 129 | Build academic .docx output: citation styles, numbered equations, cross-references and bibliography. |
| officecli-pitch-deck | 118 | Build investor pitch decks for seed through Series C, including SAFE and convertible-note rounds. |
| officecli-word-form | 117 | Create fillable Word forms with content controls, form fields and mail-merge placeholders. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Office documents are where a lot of agent work still dead-ends: the agent can talk about a report or a deck but cannot produce the file. OfficeCLI closes that gap with a real binary that reads, edits and renders Office formats, and the skills teach the agent how to drive it correctly instead of emitting broken XML or Python-pptx guesses.

The rendering engine is the differentiator. An agent that can view its own .docx, .xlsx or .pptx as HTML or a PNG screenshot can iterate on the actual look of the document, which is exactly what a human reviewer would do.

The scene layers keep quality high. Every specialized skill inherits the base skill's hard rules (visual floor, grids, palettes, delivery gates), so a pitch deck or a financial model gets the same craft as a plain deck, and the agent does not reinvent layout conventions per task.

## Usage

| You say | What happens |
|---|---|
| "Make a Q4 report as a .docx" | Uses the docx skill to create and format the document with sections, tables and styles. |
| "Build a pitch deck for our Series A" | Uses the pitch-deck skill, inheriting pptx rules, to generate a fundraising .pptx. |
| "Turn this CSV into a KPI dashboard" | Uses the data-dashboard skill to produce a multi-sheet .xlsx with cards, charts and sparklines. |
| "Make these slides morph between each other" | Uses morph-ppt to add cross-slide transitions with shape continuity. |
| "Create a fillable intake form" | Uses word-form to add content controls and lock everything except the editable fields. |
| "Build a 3-statement financial model" | Uses financial-model to emit a formula-driven .xlsx with DCF and scenario support. |
| "Show me what this deck actually looks like" | Renders the .pptx to HTML or a screenshot so the agent can review and fix it. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/iOfficeAI/OfficeCLI/main/skills/morph-ppt/SKILL.md | head -12
```

After installing the binary, verify it is on the PATH with `officecli --version`, and use `officecli load_skill` to print an embedded skill's SKILL.md content without a separate install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| morph-ppt | Fail | Pass | Fail |
| officecli-pptx | Fail | Pass | Fail |
| officecli-docx | Fail | Pass | Warn |
| officecli-xlsx | Pass | Pass | Warn |
| morph-ppt-3d | Pass | Warn | Warn |
| officecli-financial-model | Fail | Pass | Warn |
| officecli-data-dashboard | Fail | Pass | Pass |
| officecli-academic-paper | Fail | Pass | Warn |
| officecli-pitch-deck | Fail | Pass | Pass |
| officecli-word-form | Fail | Pass | Warn |

The sample covers 10 of 10 indexed listings. Seven skills carry a Gen Agent Trust Hub Fail, and seven carry a Warn on Socket or Snyk. The install path downloads and runs a binary and a shell script, so review both before giving the agent write access to real documents.

## Limitations

- Snapshot data, verified 2026-12-22: 1,915 combined installs across 10 indexed listings; 34,211 GitHub stars; Apache-2.0 license; last pushed 2026-12-22. Counts drift over time.
- The skills.sh source is `iofficeai/officecli`, while the GitHub repository is published as `iOfficeAI/OfficeCLI`; both refer to the same project.
- The skills are embedded in the OfficeCLI binary and also shipped as `skills/<name>/SKILL.md` in the repo; the `load_skill` command reads the embedded copies, which may lag the repo.
- The engine is a compiled .NET binary, so the skills act as instructions to a closed tool rather than editable logic; customization is limited to the skill text.
- Seven of the ten sampled skills carry a Gen Agent Trust Hub Fail; treat the installer and the binary as third-party code and review them before production use.

## Related

- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)
- [Codex Claude Academic Skills - Chinese Research Suite](/hermes/skills/catalog/codex-claude-academic-skills-setup)
- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)
- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer `officecli install` over a manual download; it wires the skill into every agent it detects in one step.
- Use `officecli view <file> screenshot` to give a multimodal agent a real page image instead of raw XML.
- Let the scene layers own their niche: route a generic deck to officecli-pptx and a fundraising one to officecli-pitch-deck.
- Keep edits in one session and run `officecli close <file>` to flush the resident session to disk.
- Set `OFFICECLI_SKIP_UPDATE=1` in CI so background update checks do not slow batch jobs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
