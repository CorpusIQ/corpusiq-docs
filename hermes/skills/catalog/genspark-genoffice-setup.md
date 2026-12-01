---
title: "GenOffice Skills - Open-Source AI Office Suite Setup"
description: "genspark-ai/genoffice: 5.5K combined installs across 43 skills. Open-source AI Office suite: CLI and agent skill to make and edit .docx, .xlsx, .pptx."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/genspark-genoffice-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "office suite", "document generation", "spreadsheet", "presentation"]
---

# GenOffice Skills - Setup Guide

**Source:** [genspark-ai/genoffice](https://www.skills.sh/genspark-ai/genoffice) via skills.sh - 5.5K combined installs across 43 indexed listings; first seen 2026-12-01 (Dec 1 sweep)

**GitHub:** [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice), 13,218 stars, Apache-2.0 license, branch main, last pushed 2026-12-01, not archived. The core skill is skills/genoffice/SKILL.md, with 42 recommended skills under skills/recommended/.

**Category:** Office Document Generation - Word, Excel, PowerPoint, PDF, Markdown and HTML creation and editing

**Quality Tier:** 🟡 Yellow - 57 Pass, 3 Warn, 0 Fail across 20 of 43 sampled skills; no skill fails a scanner, three carry a Snyk Warn.

genspark-ai/genoffice is the skills and agent entry point for GenOffice, an open-source, local-first AI Office suite for macOS, Windows and Linux. It opens and saves native .docx, .xlsx and .pptx files, edits PDF, Markdown and HTML, and ships a genoffice CLI that runs the same engines headless. The repo is large and active: 13,218 GitHub stars, Apache-2.0, last pushed 2026-12-01.

The 43 indexed listings split into the core genoffice skill plus 42 single-purpose recommended skills (business-plan, executive-deck, budget-planner, seo-content and so on), each delivered as a Word, Excel, PowerPoint or Markdown file. Only the AI calls leave the machine; file open, edit, save and convert all run locally on your own key.

## Installation

Install the agent skill from the skills.sh marketplace:

```bash
npx skills add genspark-ai/genoffice
```

The skill drives the genoffice CLI, which ships inside the GenOffice desktop app (macOS .dmg, Windows .exe, Linux .deb/.rpm/.AppImage from the releases page). On Linux the app installs with apt, dnf or zypper:

```bash
sudo apt install ./genoffice_<version>_amd64.deb
sudo dnf install ./genoffice-<version>.x86_64.rpm   # Fedora / RHEL family
sudo zypper install ./genoffice-<version>.x86_64.rpm  # openSUSE
```

For agents that cannot run a terminal, register the MCP server (the same commands are available as MCP tools), from Settings > Integrations > MCP or directly:

```json
{ "mcpServers": { "genoffice": { "command": "genoffice", "args": ["mcp"] } } }
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| genoffice | 455 | Create, convert, read and edit Office files via CLI |
| business-plan | 128 | Business plan from idea to Word document |
| personal-finance | 125 | Budget and savings plan Excel workbook |
| course-slides | 124 | Courseware deck from a handout or lesson |
| executive-deck | 123 | Answer-first executive presentation deck |
| business-report | 123 | Structured Word report with sourced numbers |
| deep-research | 122 | Multi-round cited research Word report |
| budget-planner | 122 | Budget from a business plan workbook |
| sop-writer | 121 | SOP or policy Word document |
| proposal-writer | 121 | Project or solution proposal document |
| product-launch | 121 | Launch plan with timeline and FAQ |
| labor-contract | 121 | Employment contract or offer letter |
| kpi-dashboard | 121 | KPI dashboard Excel workbook |
| weekly-report | 120 | Weekly or monthly report document |
| study-plan | 120 | Weekly and daily study schedule |
| social-media | 120 | Content calendar and platform copy |
| slide-planner | 120 | Plan a presentation from an outline |
| sales-forecast | 120 | Sales forecast with confidence bands |
| quiz-maker | 120 | Test paper with answer key |
| policy-compliance | 120 | Compliance policy plus checklist |
| data-cleaning | 120 | Clean and deduplicate dirty data workbook |
| contract-drafter | 120 | Contract with pre-signing risk checklist |
| campaign-planner | 120 | Campaign plan with run-of-show |
| thesis-advisor | 119 | Thesis outline and chapter drafts |
| swot-strategy | 119 | SWOT, PEST and competitive analysis |
| survey-analyst | 119 | Survey cross-tabs and findings report |
| seo-content | 119 | Keyword-cluster table and SEO article |
| resume-polisher | 119 | Resume rewrite for a target role |
| okr-planner | 119 | Objectives and Key Results table |
| nda-drafter | 119 | One-way or mutual NDA draft |
| lesson-plan | 119 | Lesson plan with timed stages |
| invoice-tax-checklist | 119 | Invoicing and tax checklist document |
| interview-coach | 119 | Interview questions and STAR scripts |
| financial-statement-analysis | 119 | Ratio analysis of financial statements |
| expense-report | 119 | Expense claim summary workbook |
| email-drafter | 119 | Business emails in several tones |
| data-analyst | 119 | Data to plain-language conclusions |
| brand-copy | 119 | Taglines, selling points and brand story |
| terms-of-service | 118 | Terms of service and privacy notice |
| performance-review | 118 | Evidence-based performance review document |
| onboarding-plan | 118 | 30/60/90-day onboarding plan workbook |
| meeting-minutes | 118 | Structured meeting minutes document |
| job-description | 118 | Job description with screening rubric |

All 43 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

GenOffice closes the gap between an agent that writes Markdown and a user who needs a real .docx, .xlsx or .pptx. The genoffice CLI turns the agent into a document worker: create, convert, read, edit and render Office files headless, with atomic edits and a JSON output mode that composes well with shell tooling. Each recommended skill is a focused one-job prompt that ends in a concrete deliverable, so an agent can be pointed at the exact skill for the exact file type rather than a sprawling instruction surface. The docs read and docs compare commands give an agent a real feedback loop: read a file before editing it, and redline the differences as tracked revisions. The staged deck workflow (guide, outline, per-page check, render, audit) shows a checking discipline that maps well to a verify-before-assertion agent loop. Everything except the AI call and optional search/image/media stays local, which suits agents that must not exfiltrate document contents.

## Usage

| You say | What happens |
|---|---|
| "Make a slide deck for the Q3 board meeting" | Agent builds an outline, then renders a .pptx deck via the CLI |
| "Turn this CSV into a spreadsheet with formulas" | Agent creates an .xlsx with live formulas from the data |
| "Convert report.md to PDF" | genoffice converts the Markdown to a PDF locally |
| "Redline the differences between these two drafts" | genoffice docs compare emits tracked Word revisions |
| "Read this client's .docx and pull the key points" | genoffice info or docs read returns structure and text |
| "Make a monthly budget workbook" | Agent runs the budget-planner skill to produce an .xlsx |

## Verification

Confirm the CLI is installed and can read a file:

```bash
genoffice --version
genoffice info report.docx --json
```

Review the skill before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/genspark-ai/genoffice/main/skills/genoffice/SKILL.md
```

Documents are processed locally; only search, image and media send the query or referenced file to the provider configured in GenOffice.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| genoffice | Pass | Pass | Warn |
| business-plan | Pass | Pass | Warn |
| personal-finance | Pass | Pass | Pass |
| course-slides | Pass | Pass | Pass |
| executive-deck | Pass | Pass | Pass |
| business-report | Pass | Pass | Pass |
| deep-research | Pass | Pass | Warn |
| budget-planner | Pass | Pass | Pass |
| sop-writer | Pass | Pass | Pass |
| proposal-writer | Pass | Pass | Pass |
| product-launch | Pass | Pass | Pass |
| labor-contract | Pass | Pass | Pass |
| kpi-dashboard | Pass | Pass | Pass |
| weekly-report | Pass | Pass | Pass |
| study-plan | Pass | Pass | Pass |
| social-media | Pass | Pass | Pass |
| slide-planner | Pass | Pass | Pass |
| sales-forecast | Pass | Pass | Pass |
| quiz-maker | Pass | Pass | Pass |
| policy-compliance | Pass | Pass | Pass |

All 20 sampled skills pass Gen Agent Trust Hub and Socket; three (genoffice, business-plan, deep-research) carry a Snyk Warn, and none fail any scanner. The repo is Apache-2.0 with an ee/ directory reserved for future enterprise modules under a separate license.

## Limitations

- Snapshot data, verified 2026-12-01: 5,502 combined installs across 43 indexed listings; 13,218 GitHub stars; Apache-2.0; last pushed 2026-12-01. Counts drift over time.
- The install band is flat (455 down to 118) because the suite publishes 42 sibling recommended skills; the core genoffice skill is the single largest listing at 455.
- The genoffice CLI ships inside the desktop app; a headless Linux host needs the app plus a virtual display (xvfb-run) for render, PDF convert and create_pdf.
- Only the AI calls leave the machine; search, image and media send the query or referenced file to the configured provider.
- The ee/ directory is covered by a separate GenOffice Enterprise License, and the GenOffice and Genspark names are trademarks of Mainfunc, Inc. that Apache-2.0 does not license.

## Related

- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)
- [PowerPoint - Create, Read, Edit .pptx Decks Setup](/hermes/skills/catalog/powerpoint-setup)
- [Lark & Feishu Skills - Office Suite Automation Setup](/hermes/skills/catalog/lark-feishu-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the desktop app first so the genoffice CLI is on PATH before the agent needs it.
- Prefer the MCP server (genoffice mcp) when the agent must not run a shell.
- Run genoffice docs read before editing a file so the agent works from the real structure.
- Set GENOFFICE_ALLOWED_ROOTS to confine MCP tools to the folders you list.
- Pick the recommended skill that matches the deliverable file type, not the closest topic.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
