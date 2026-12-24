---
title: "Arabic RTL Fixer - Bidirectional Text Repair Setup"
description: "ibadwi/arabic-rtl-fixer-ai-skill: 0.2K combined installs across 1 listing; fixes Arabic RTL and mixed Arabic-English text in DOCX, PPTX and more."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ibadwi-arabic-rtl-fixer-ai-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "arabic", "rtl", "bidi", "docx", "pptx"]
---

# Arabic RTL Fixer - Setup Guide

**Source:** [ibadwi/arabic-rtl-fixer-ai-skill](https://www.skills.sh/ibadwi/arabic-rtl-fixer-ai-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 76 stars, MIT license, `main` branch, last pushed 2026-09-04, a single skill at `SKILL.md` in the repo root with references and bundled Python tools, 25 files.
**Category:** Document and text localization (Arabic right-to-left, bidirectional text and mixed Arabic-English content repair).
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

ibadwi/arabic-rtl-fixer-ai-skill is an AI skill for creating, repairing and validating Arabic and Arabic-English content with native right-to-left direction, clean logical-order Unicode, correct BiDi behavior and Arabic language metadata. It targets Word (DOCX), PowerPoint (PPTX), PDF, web pages, spreadsheets and images with Arabic text.

The skill bundles two standard-library Python tools: arabic_docx.py audits and repairs Word documents, and arabic_pptx.py handles PowerPoint, each setting native RTL, Arabic run language and the complex-script font slot while preserving unrelated package parts.

## Installation

Install the skill from the skills.sh listing:

```bash
npx skills add ibadwi/arabic-rtl-fixer-ai-skill -s arabic-rtl-fixer-ai-skill -g -y
```

Start a new task after installation, then ask the agent to create, fix or validate an Arabic DOCX, PPTX, PDF, web page, spreadsheet or image. Requirements: Node.js with npx for installation and Python 3.9+ for the bundled OOXML tools, which use only the Python standard library.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| arabic-rtl-fixer-ai-skill | 200 | Repair and validate Arabic RTL and mixed Arabic-English text in DOCX, PPTX and other files. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Right alignment is only visual placement; it does not establish RTL reading order, and reversing Arabic strings or wrapping text in invisible BiDi controls creates broken, uneditable content. This skill keeps source text in logical Unicode order and applies RTL through paragraph and document properties, which is the correct, portable approach.

For a Hermes agent, the value is the audit-then-repair workflow with a distinct output path and a final render-and-inspect QA step: automated structural repair does not prove visual correctness, so the skill requires opening the output in Word or PowerPoint when available. That separation of structural QA from visual QA is the reusable discipline.

## Usage

| You say | What happens |
|---|---|
| "Fix the RTL in this Arabic DOCX" | The agent audits then repairs with arabic_docx.py, writing a new file. |
| "Repair this Arabic PowerPoint" | arabic_pptx.py sets paragraph RTL, run language and native bullets. |
| "Validate this mixed Arabic-English document" | The skill separates structural, layout and target-application QA. |
| "Check my PDF for Arabic text issues" | The skill provides guidance and manual checks for PDF. |
| "Make this web page Arabic-first" | The skill gives manual direction and browser testing checks. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ibadwi/arabic-rtl-fixer-ai-skill/main/SKILL.md | head -12
```

After installing, run the bundled test suite to confirm the tools work: `python3 -m unittest discover -s tests -v`. Then run `python3 scripts/arabic_docx.py audit document.docx --strict` on a sample.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| arabic-rtl-fixer-ai-skill | Pass | Pass | Pass |

The sample covers the single indexed listing and every verdict is Pass across all three scanners: 3 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 200 combined installs across 1 indexed listing; 76 GitHub stars; MIT; last pushed 2026-09-04. Counts drift over time.
- Automated structural repair does not prove visual correctness; always render and inspect the output in Word or PowerPoint when available.
- PDF, web, spreadsheet and image formats get guidance and manual checks but no automated repair.
- Both repair commands require a distinct output path and refuse to overwrite unless --force is passed.
- Parts of the description and the PPTX helper were inspired by Sultan Alsafran's MIT-licensed Arabic Presentations skill.

## Related

- [Thesis Docx - Academic Word Formatting Skill Setup](/hermes/skills/catalog/the-shy123456-thesis-docx-setup)
- [pptx2video - PowerPoint to Video Setup](/hermes/skills/catalog/ai-nuts-pptx2video-setup)
- [OfficeCLI Skills - Word, Excel and PowerPoint Setup](/hermes/skills/catalog/iofficeai-officecli-setup)
- [Game Design Document Skill - Setup Guide](/hermes/skills/catalog/ityes22-game-design-document-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run audit first, then repair; the repair always writes a new file and keeps the original.
- Keep source text in logical Unicode order and never reverse Arabic strings by hand.
- Pass --lang ar-SA to set Arabic language metadata during repair.
- Open the repaired file in Word or PowerPoint for the final visual check.
- Run the standard-library test suite after install to confirm the OOXML tools work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
