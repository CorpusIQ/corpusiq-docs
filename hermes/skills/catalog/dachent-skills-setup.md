---
title: "Dachent Skills - Cross-Agent Office and Design Setup"
description: "dachent/skills: 0.4K combined installs across 24 listings; cross-agent office automation, code intelligence and design skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dachent-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "office", "code intelligence", "design"]
---

# Dachent Skills - Setup Guide

**Source:** [dachent/skills](https://www.skills.sh/dachent/skills) via skills.sh - 0.4K combined installs across 24 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 38 stars, MIT license, `main` branch, last pushed 2026-12-22, canonical top-level `<skill>/SKILL.md` directories plus `.shared/` runtimes and a skills-manifest.json, 698 files.
**Category:** Cross-agent tooling (Office automation, code intelligence, planning, visual design, handoffs)
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 50 Pass, 7 Warn, 3 Fail.

dachent/skills is a curated agent-operations repository built around five purposes: native Microsoft Office automation (docx-win, pptx-win, xlsx-win), Claude and agent workflow ports for Codex (Grill Me, Handoff, Deep Planning, Ultraplan), repository-owned specialist skills (Code Mapper, Document Handoff), a Codex design extension bundle, and non-installable scaffolds and historical packages.

The repository treats skills-manifest.json as the operational authority for inventory, lifecycle and platform support, with generated install inventories and CI validation. Several skills are marked deprecated for Codex GPT-5.6 Sol in favor of native Plan Mode, so the installable set is smaller than the listing count suggests.

## Installation

The skills.sh listing command is `npx skills add dachent/skills`; the repository README carries no skills CLI install and documents a manual copy instead:

```bash
git clone https://github.com/dachent/skills
```

Copy only the skills listed in the generated installation inventory (never from scaffolds/ or archive/), keep directory names unchanged, and copy shared components (`.shared/office-com` for Office skills, `.shared/visual-runtime` for design skills). Codex copies selected directories into the Codex skills directory (commonly `%USERPROFILE%\.codex\skills\`); Claude Code loads compatible directories directly. Office skills need Windows with Microsoft 365 installed; Code Mapper needs grimp, jedi and, for Git URL targets, Git.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design-codex | 130 | Build, revise or review a frontend UI or product interface with visual polish, accessibility, screenshots and browser QA. |
| docx-win | 42 | Native Microsoft Word automation for Windows .docx workflows through Word COM automation. |
| pptx-win | 30 | Windows PowerPoint automation and no-template deck design for .pptx files via PowerPoint COM automation. |
| xlsx-win | 29 | Native Microsoft Excel automation for Windows .xlsx/.xlsm/.xls/.csv/.tsv workflows via Excel COM automation. |
| grill-me-codex | 21 | Stress-test a plan or design with a rigorous interview before committing to a decision. |
| handoff-codex | 20 | Build a handoff, session summary or context packet for another agent or future session. |
| grill-with-docs-codex | 19 | Stress-test a plan against project terminology, docs, ADRs and code-backed decisions. |
| verification-plan-codex | 17 | Define proof criteria before execution, including acceptance criteria, rollback triggers and final validation. |
| code-mapper-skill | 17 | Generate deterministic Python import, reference and artifact maps plus authorized local CodeQL maps. |
| repo-map-codex | 16 | Deprecated for GPT-5.6 Sol; use native Codex Plan Mode for repository grounding. |
| canvas-design-codex | 16 | Build, debug or verify canvas, SVG, WebGL, Three.js, charting and generative visual browser artwork. |
| ultraplan-codex | 14 | Deprecated for GPT-5.6 Sol; use native Codex Plan Mode for implementation plans. |
| deep-planning-codex | 14 | Deprecated for GPT-5.6 Sol; use native Codex Plan Mode with focused verification skills. |
| web-artifacts-builder-codex | 13 | Create, package and verify a standalone web artifact (report, dashboard, microsite) with evidence. |
| code-intelligence | 13 | Claude Code-only provider router for assessing installed Graphify, code-mapper or CodeQL routes. |
| adversarial-plan-review-codex | 13 | Hostile review of a plan before execution, for high-risk coding, migrations and rollback gaps. |

The remaining 8 indexed listings range from 1 to 12 installs.

## Why This Matters for Hermes Agents

The repository is notable for treating skills as governed artifacts: skills-manifest.json owns inventory and lifecycle, provenance tracks external source identity and license boundaries, and CI validates the manifest against generated README sections and mirrors. For a Hermes builder that is a useful model for keeping a growing skill collection honest.

The Office skills replace generic file transformation with native COM automation on Windows, which matters when a deliverable is a real Word, PowerPoint or Excel file that must survive opening in the desktop app. The design extension wraps browser rendering, screenshots and accessibility review around visual work, so a UI change is verified, not just described.

Several skills are explicitly deprecated for Codex GPT-5.6 Sol (deep-planning, repo-map, ultraplan) in favor of native Plan Mode. That is worth carrying into any setup: install only the skills the target agent will actually use, and skip the deprecated planning skills unless you are on an older agent.

## Usage

| You say | What happens |
|---|---|
| "Polish this Word document for review" | Loads docx-win and edits, reviews and exports the .docx through Word COM automation. |
| "Make a deck from this outline, no template" | Loads pptx-win and builds the .pptx with slide layouts and visual QA. |
| "Refresh the pivot table in this workbook" | Loads xlsx-win and routes the .xlsx through Excel COM automation. |
| "Stress-test my migration plan" | Loads grill-me-codex or adversarial-plan-review-codex and interviews the plan. |
| "Package a handoff for the next agent" | Loads handoff-codex and writes a session summary and context packet. |
| "Build a visual report with screenshots" | Loads web-artifacts-builder-codex and packages the artifact with evidence. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dachent/skills/main/frontend-design-codex/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dachent/skills/main/docx-win/SKILL.md | head -8
```

After copying, run the repository's validation (`python .\tools\generate_repository_artifacts.py --check`) before relying on a skill on a new machine. Skills live at the repository top level, not under a shared skills/ directory.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design-codex | Pass | Pass | Pass |
| docx-win | Pass | Pass | Warn |
| pptx-win | Pass | Warn | Pass |
| xlsx-win | Pass | Warn | Fail |
| grill-me-codex | Pass | Pass | Pass |
| handoff-codex | Pass | Pass | Pass |
| grill-with-docs-codex | Pass | Pass | Pass |
| verification-plan-codex | Pass | Pass | Pass |
| code-mapper-skill | Pass | Pass | Pass |
| repo-map-codex | Pass | Pass | Pass |
| canvas-design-codex | Pass | Pass | Pass |
| ultraplan-codex | Pass | Pass | Pass |
| deep-planning-codex | Pass | Pass | Pass |
| web-artifacts-builder-codex | Pass | Pass | Pass |
| code-intelligence | Pass | Pass | Pass |
| adversarial-plan-review-codex | Pass | Pass | Pass |
| document-handoff | Pass | Warn | Warn |
| agent-project-orchestrator | Pass | Pass | Pass |
| xlsx | Pass | Warn | Fail |
| pptx | Pass | Warn | Fail |

The sample covers 20 of 24 indexed listings, with 50 Pass, 7 Warn and 3 Fail. The Fail cells land on xlsx-win (Snyk), xlsx (Snyk) and pptx (Snyk); Warn cells land on docx-win (Snyk), pptx-win (Socket), xlsx-win (Socket), document-handoff (Socket and Snyk), xlsx (Socket) and pptx (Socket). The Office skills run COM automation on the host, so review them before production use. The other 4 listings were not sampled.

## Limitations

- Snapshot data, verified 2027-01-01: 448 combined installs across 24 indexed listings; 38 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- The install index (24 listings) outruns the installable skill set; several listings are deprecated, archived, or have no active skill directory.
- deep-planning-codex, repo-map-codex and ultraplan-codex are deprecated for Codex GPT-5.6 Sol; use native Plan Mode instead.
- Office skills (docx-win, pptx-win, xlsx-win) require Windows with the matching Microsoft 365 desktop app; they do not run on macOS, Linux or machines without the desktop app.
- The repository is a curated aggregate with mixed provenance: Anthropic-derived Office skills and Matt Pocock and UltraPlan derivatives retain their own license terms, so the root MIT license does not cover everything.
- 4 of 24 indexed listings carry no sampled security verdict (docx, theme-factory-codex, sart-clinic-data-access, artifact-runtime-codex).

## Related

- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup)
- [BuilderIO Skills - Agent-Native Visual Planning Setup](/hermes/skills/catalog/builderio-skills-setup)
- [Frontend Design Skills - UI Composition and UX Review](/hermes/skills/catalog/hueyexe-frontend-agent-skills-setup)
- [Meticulous Agent Skills - Visual Regression Testing Setup](/hermes/skills/catalog/meticulous-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only skills from the generated installation inventory; scaffolds/ and archive/ are not installable.
- Skip the deprecated planning skills (deep-planning, repo-map, ultraplan) on Codex GPT-5.6 Sol; Plan Mode covers them.
- Use the Office skills only on Windows with the desktop app installed; they are not a cross-platform substitute for LibreOffice flows.
- For visual work, let the .shared/visual-runtime handle screenshots and accessibility review rather than eyeballing output.
- Re-check the skills.sh security pages before production use; the Fail cells concentrate on the Snyk scanner for Office skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
