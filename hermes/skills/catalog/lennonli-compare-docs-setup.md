---
title: "Compare Docs - Document Comparison Skill Setup"
description: "lennonli/compare-docs: 0.2K combined installs across 1 listing; a document comparison skill for legal and financial professionals."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lennonli-compare-docs-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "document comparison", "legal", "finance"]
---

# Compare Docs - Setup Guide

**Source:** [lennonli/compare-docs](https://www.skills.sh/lennonli/compare-docs) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 1 star, no LICENSE file, `main` branch, last pushed 2026-01-22, skill at the repository root (`SKILL.md` plus a `scripts/` tree of parsers, comparators and reporters), 14 files.
**Category:** Document comparison and analysis (tables, dates, amounts and structured data)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

lennonli/compare-docs is a single-skill document comparison tool aimed at legal and financial professionals. It goes beyond plain text diffing to understand tables, dates, amounts and structured data, then generates analysis reports. The README is bilingual (English and Chinese) and targets intermediary-institution documents such as a prospectus versus a legal opinion.

The skill checks vertical sums, percentage columns, section cross-references, definition consistency, typos and bracket balance, and it supports batch comparison of whole folders.

## Installation

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add lennonli/compare-docs`. The README installs the skill by cloning into the Antigravity skills directory:

```bash
git clone https://github.com/lennonli/document-comparison.git ~/.gemini/antigravity/skills/document-comparison
```

The README's clone command points to lennonli/document-comparison while skills.sh indexes lennonli/compare-docs; both resolve to the same repository. Invoke the skill in Antigravity with @document-comparison followed by two file or folder paths.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| compare-docs | 172 | Compare documents for tables, dates and amounts, then generate analysis reports. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Document comparison that only diffs raw text misses the errors that actually cost money in legal and financial work: a Total row that does not equal the sum of its parts, a percentage column that fails to reach 100%, a section reference that points nowhere, or a definition that is used inconsistently. This skill encodes those checks, so a Hermes agent can run substantive verification rather than a naive diff.

The batch mode is the key scaling property: point it at two folders and it matches files by name and produces reports, which fits recurring diligence workloads such as a prospectus versus a legal opinion. The README targets exactly these intermediary-institution pairings.

For builders, the value is in the parser and comparator structure: HTML and table parsing, fuzzy logic, and consistency checks are separated into small scripts, so the skill is a base to extend rather than a black box.

## Usage

| You say | What happens |
|---|---|
| "Compare these two contracts" | Runs compare-docs on both files and writes a difference report. |
| "Compare two folders of documents" | Batch mode matches files by name and reports per file. |
| "Check the totals in this table" | Verifies the Total row equals the sum of its parts. |
| "Verify the percentages add up" | Checks percentage columns reach about 100%. |
| "Find broken section references" | Detects references to sections that do not exist. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lennonli/compare-docs/main/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read SKILL.md for the invocation syntax.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| compare-docs | Pass | Pass | Pass |

The single sampled skill carries three Pass cells (Gen Agent Trust Hub, Socket, Snyk) and no Warn or Fail verdicts. Re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-24: 172 combined installs across 1 indexed listing; 1 GitHub star; no LICENSE file; last pushed 2026-01-22. Counts drift over time.
- The README's clone command points to lennonli/document-comparison while skills.sh lists lennonli/compare-docs; confirm the repository path before cloning.
- There is no LICENSE file, so treat the code as all-rights-reserved pending the author's clarification.
- The skill is built for the Antigravity Agent and uses Antigravity-style invocation (@document-comparison); other agents need the raw SKILL.md instructions.

## Related

- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)
- [SwiftUI Agent Skill - Apple UI Development Setup](/hermes/skills/catalog/avdlee-swiftui-agent-skill-setup)
- [Stageshow - Faux Product UI Skill Setup](/hermes/skills/catalog/benjitaylor-skills-setup)
- [BMAD Labs Skills - Architecture and Delivery Toolkit](/hermes/skills/catalog/bmad-labs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use batch mode for folder-to-folder diligence; files are matched by name automatically.
- Run it on structured pairs (prospectus versus legal opinion) where substantive checks pay off most.
- Extend the parsers and comparators under scripts/ rather than rewriting the entry point.
- Treat outputs as review aids and confirm flagged discrepancies before acting on them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
