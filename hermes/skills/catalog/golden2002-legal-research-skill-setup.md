---
title: "Legal Research Skill - Chinese Legal Retrieval Setup"
description: "golden2002/legal-research-skill: 0.1K combined installs across 2 listings; a Chinese legal research skill plus a Word document editing skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/golden2002-legal-research-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "legal research", "chinese law", "docx", "document editing"]
---

# Legal Research Skill - Setup Guide

**Source:** [golden2002/legal-research-skill](https://www.skills.sh/golden2002/legal-research-skill) via skills.sh - 0.1K combined installs across 2 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 179 stars, MIT license, `main` branch, last pushed 2026-08-28, two skill folders at the repo root (`legal-research/` and `docx/`, each with a SKILL.md plus scripts and examples), 100 files.
**Category:** Legal research and document editing (Chinese legal retrieval and .docx manipulation)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 2 Pass, 3 Warn, 1 Fail.

golden2002/legal-research-skill provides a Chinese legal research agent skill for Cursor, Claude Code and OpenCode, plus a Word document editing skill. The research skill identifies the user's role (layperson, law student, lawyer, judge or prosecutor) and adapts retrieval depth accordingly, covering labor disputes, contracts, tort liability, marriage and family, administrative and criminal law.

The legal-research skill retrieves laws, administrative regulations, judicial interpretations, departmental rules, local regulations and guiding cases, and writes a structured report with citation standards and validity checks. The docx skill handles .docx creation, editing, tracked changes and comments. The indexed name legal-issue-research corresponds to the legal-research folder in the tree.

## Installation

The GitHub README installs through OpenSkills or a manual clone; it carries no `npx skills add` line:

```bash
npx openskills install golden2002/legal-research-skill
git clone https://github.com/golden2002/legal-research-skill.git
```

The GitHub README shows a `your-username` placeholder in these commands; substitute the real owner. Then copy the `legal-research` folder into the target tool's skills directory (`.cursor/skills/` or `.claude/skills/`) and restart the tool. Prerequisites are Node.js 20.6+ and Git. The skills.sh listing command is `npx skills add golden2002/legal-research-skill`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| legal-issue-research | 102 | Systematic Chinese legal research: retrieve laws, regulations, judicial interpretations and guiding cases, then write a structured legal research report with citation standards. |
| docx | 41 | Create, read, edit and manipulate Word documents, including tracked changes, comments and find-and-replace. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Legal retrieval is a high-stakes task where a hallucinated provision or a stale law is worse than no answer. The legal-issue-research skill encodes the discipline: identify the dispute type and key facts first, retrieve sources by legal force level, resolve conflicts with the Legislation Law rules, and validate citations, validity periods and name normalization. A Hermes agent gets a structured, citable report instead of a confident guess.

The skill is explicitly scoped to Chinese law, which matters because its source hierarchy (laws, administrative regulations, judicial interpretations, guiding cases) and citation formats are jurisdiction-specific. It also routes by user role, so a layperson asking about social insurance gets a different depth than a lawyer checking a judicial interpretation. The docx skill rounds out the workflow by turning research into a formatted Word deliverable.

## Usage

| You say | What happens |
|---|---|
| "Look up the rules on severance pay for wrongful dismissal" | legal-issue-research retrieves the relevant labor law provisions and writes a structured report. |
| "Is it illegal if my company does not pay social insurance?" | legal-issue-research analyzes legality and writes an analysis report. |
| "What judicial interpretations cover this contract dispute?" | legal-issue-research summarizes the relevant regulations by legal force level. |
| "Create a Word report with a table of contents" | docx builds a formatted .docx with headings and page numbers. |
| "Track the changes in this contract" | docx handles tracked changes and comments in .docx files. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/golden2002/legal-research-skill/main/legal-research/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/golden2002/legal-research-skill/main/docx/SKILL.md | head -8
```

After installing, read the example reports under `legal-research/examples/` to see the expected output format.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| legal-issue-research | Warn | Warn | Pass |
| docx | Fail | Warn | Pass |

The sample covers 2 of 2 indexed listings, with 2 Pass, 3 Warn and 1 Fail across the three scanners. Both Snyk cells are Pass; the three Warn cells sit on Gen Agent Trust Hub and Socket, and docx carries the single Fail on Gen Agent Trust Hub.

## Limitations

- Snapshot data, verified 2026-12-31: 143 combined installs across 2 indexed listings; 179 GitHub stars; MIT; last pushed 2026-08-28. Counts drift over time.
- The indexed listing legal-issue-research corresponds to the legal-research folder in the tree; the names differ.
- The GitHub README and most documentation are in Chinese, and the research skill targets Chinese legal sources, so it is not general-purpose for other jurisdictions.
- The docx skill carries a Fail on the Gen Agent Trust Hub scanner.
- The GitHub README install commands use a `your-username` placeholder that must be replaced with the real owner.

## Related

- [Lawve AI Legal Skills - Curated Agent Skills for Legal Work](/hermes/skills/catalog/lawve-ai-awesome-legal-skills-setup)
- [Claude for Legal Skills - Anthropic Legal Workflow Suite](/hermes/skills/catalog/claude-for-legal-skills-setup)
- [JP Law - Japanese Legal Research Skill Setup](/hermes/skills/catalog/highbridgedragon-jp-law-skill-setup)
- [Skala Legal Skills - Startup Legal Skill Suite Setup](/hermes/skills/catalog/skala-io-skala-legal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy the `legal-research` folder (not the indexed name legal-issue-research) into the target tool's skills directory.
- Read the example reports under `legal-research/examples/` to match the expected structured output.
- The research skill can also be copied directly as a prompt into conversational AIs like Doubao or DeepSeek.
- Configure the pkulaw database API for authoritative legal database retrieval.
- Use the docx skill for any .docx request, from letterheads to tracked changes; it does not handle PDFs or spreadsheets.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
