---
title: "Valantic Claude Code Marketplace - Branded Documents Setup"
description: "valantic-cec-deutschland-gmbh/claude-code-marketplace: 0.8K combined installs across 4 listings; Valantic branded PDF, DOCX, PPTX and brand skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/valantic-cec-deutschland-gmbh-claude-code-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "brand", "documents", "office"]
---

# Valantic Claude Code Marketplace - Setup Guide

**Source:** [valantic-cec-deutschland-gmbh/claude-code-marketplace](https://www.skills.sh/valantic-cec-deutschland-gmbh/claude-code-marketplace) via skills.sh - 0.8K combined installs across 4 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 0 stars, NOASSERTION license, `main` branch, last pushed 2026-06-10, plugins under `plugins/<name>/` with skills in `plugins/<name>/skills/<skill>/SKILL.md`, 46 files.
**Category:** Branded document generation: PDF, DOCX and PPTX with Valantic Liquid Brand Design, plus dev workflow plugins
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

valantic-cec-deutschland-gmbh/claude-code-marketplace is a company-internal Claude Code marketplace for Valantic developers. It packages seven plugins covering branded document generation, dev workflows, coding standards, project templates, an LLM permission evaluator and fast CLI tool enforcement.

skills.sh indexes four of these as individual skills: valantic-pdf, valantic-docx and valantic-pptx for branded document generation under the Liquid Brand Design system, and valantic-brand for the design system itself. The marketplace installs through Claude Code plugin slash commands rather than the skills CLI.

## Installation

Add the marketplace and install plugins as Claude Code slash commands:

```text
/plugin marketplace add valantic-CEC-Deutschland-GmbH/claude-code-marketplace
/plugin install valantic-documents@valantic-claude-code-marketplace
/plugin install valantic-brand-guidelines@valantic-claude-code-marketplace
```

The README carries no `npx skills add` line; install runs through the plugin commands above. The skills.sh listing command is `npx skills add valantic-cec-deutschland-gmbh/claude-code-marketplace`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| valantic-pdf | 197 | Generate branded PDF reports, whitepapers and proposals with Liquid Brand Design. |
| valantic-brand | 196 | Apply the Liquid Brand Design system: routes A, B and C, colors, typography and standards. |
| valantic-pptx | 196 | Create branded PowerPoint presentations with Valantic slide layouts and typography. |
| valantic-docx | 196 | Generate branded Word documents like proposals, reports and specifications. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Brand consistency is a classic agent failure mode: a document gets the wrong color, the wrong font, or a layout nobody recognizes. These skills encode Valantic's Liquid Brand Design system, so an agent produces documents that already match the house style instead of inventing a look per task.

The valantic-brand skill is the interesting one for builders: it names the system's visual routes (A, B and C), the official palette and the typography, so the brand rules are a loadable reference rather than tribal knowledge. The three document skills then reuse that system for PDF, Word and PowerPoint output.

For anyone running a company marketplace, this repo is also a clean reference structure: plugins, skills, hooks and commands live under one marketplace.json manifest, which is a pattern worth copying.

## Usage

| You say | What happens |
|---|---|
| "Create a branded PDF report" | Loads valantic-pdf and generates a report with Valantic colors, typography and layout. |
| "Make a PowerPoint for this proposal" | Loads valantic-pptx and builds slides with Valantic layouts. |
| "Generate a Word document for this spec" | Loads valantic-docx and produces a branded DOCX. |
| "Apply the brand colors to my document" | Loads valantic-brand and applies the Liquid Brand Design palette and routes. |
| "Bootstrap a new PHP project" | Uses the valantic-project-setup plugin's project templates. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/valantic-cec-deutschland-gmbh/claude-code-marketplace/main/plugins/valantic-documents/skills/valantic-pdf/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/valantic-cec-deutschland-gmbh/claude-code-marketplace/main/plugins/valantic-brand-guidelines/skills/valantic-brand/SKILL.md | head -8
```

After adding the marketplace, run `/plugins` in Claude Code to confirm the plugins are listed, then install the ones a job needs.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| valantic-pdf | Pass | Pass | Pass |
| valantic-brand | Pass | Pass | Pass |
| valantic-pptx | Pass | Pass | Pass |
| valantic-docx | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings, with 12 Pass, 0 Warn and 0 Fail across the three scanners. All four listings passed all three scanners. Note the valantic-ai-permission-evaluator plugin sends tool calls to an external LLM and requires an OPENAI_API_KEY, which is separate from these four sampled skills.

## Limitations

- Snapshot data, verified 2026-12-26: 785 combined installs across 4 indexed listings; 0 GitHub stars; NOASSERTION; last pushed 2026-06-10. Counts drift over time.
- GitHub reports the license as NOASSERTION; a LICENSE file is present but the reuse terms are not a standard SPDX license, so treat them as unclear.
- The four indexed skills are part of a larger marketplace; most of the other plugins are not indexed as standalone skills here.
- The templates target Valantic's own design system, so the branding is company-specific rather than generic.
- Install is Claude Code specific; the slash commands do not apply to other agents without a plugin equivalent.

## Related

- [OfficeCLI Skills - Word, Excel and PowerPoint Setup](/hermes/skills/catalog/iofficeai-officecli-setup)
- [read-pdfs - Token-Efficient PDF Reading Setup](/hermes/skills/catalog/brainqub3-read-pdfs-setup)
- [pptx-nova - Editable PowerPoint for Agents](/hermes/skills/catalog/hustcer-pptx-nova-setup)
- [Agent Slides - PowerPoint Deck Skill Suite Setup](/hermes/skills/catalog/mpuig-agent-slides-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the document and brand plugins you need; the marketplace also ships permission and fast-tool hooks that change agent behavior.
- Read the valantic-brand skill first so document output matches the right visual route.
- The permission evaluator plugin sends every tool call to an external model, so leave it off unless you need that safety layer.
- Use the valantic-project-setup plugin's templates to keep new projects on the company stack.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
