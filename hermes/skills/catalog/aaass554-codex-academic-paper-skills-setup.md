---
title: "Codex Academic Paper Skills - Thesis Planning and Revision"
description: "aaass554/codex-academic-paper-skills: 0.2K combined installs across 2 listings; thesis planning and revision skills for software engineering papers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aaass554-codex-academic-paper-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "academic writing", "thesis", "codex"]
---

# Codex Academic Paper Skills - Setup Guide

**Source:** [aaass554/codex-academic-paper-skills](https://www.skills.sh/aaass554/codex-academic-paper-skills) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 546 stars, MIT license, `main` branch, last pushed 2026-06-29, one skill per folder under `skills/` (`<name>/SKILL.md` with `references/`, `agents/` and `scripts/`), 40 files.
**Category:** Academic thesis planning and revision (software engineering and computer science papers)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

Codex Academic Paper Skills is a two-skill package for planning and revising a software engineering or computer science undergraduate thesis from a real codebase. It is built for Codex and the Codex CLI, and its GitHub README is written in Chinese, targeting the Chinese undergraduate thesis workflow.

academic-paper-strategist plans and de-risks the thesis before final writing, producing an evidence-backed outline, a keep/rewrite/delete matrix and a handoff package. academic-paper-composer turns an existing draft into a submission-ready manuscript, restoring legacy figures and database table descriptions, lowering duplication and AIGC similarity, and finishing a DOCX to the school template.

## Installation

The GitHub README carries no `npx skills add` line; `npx skills add aaass554/codex-academic-paper-skills` is the skills.sh listing command. The README's install step copies the skill folders into the Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/academic-paper-strategist ~/.codex/skills/
cp -R skills/academic-paper-composer ~/.codex/skills/
```

Maintainers can validate the repository with `python3 scripts/validate_repo.py`. More install, skill-selection and troubleshooting notes live in docs/installation-and-faq.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| academic-paper-strategist | 132 | Plan and de-risk a thesis from a real codebase: outline, evidence mapping, keep/rewrite/delete matrix and handoff. |
| academic-paper-composer | 112 | Revise a working draft into a submission-ready manuscript and finish the DOCX to the school template. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Writing a thesis from a real project is where agents drift into fiction, because the gap between the code and the paper is exactly what a model is tempted to fill with invented detail. These two skills keep the paper grounded in the codebase: the strategist maps every planned section to evidence the code, SQL, config and docs can support, and the composer revises against that map instead of rewriting from scratch.

The revision workflow matters for the long tail of thesis work: lowering duplication against a plagiarism report, lowering AIGC similarity against an AI-detection report, and restoring legacy figures and database table descriptions rather than redrawing them. Both skills run in a working draft with backup-first behavior, so a hand-edited draft is not overwritten.

## Usage

| You say | What happens |
|---|---|
| "Plan my thesis from this project" | Loads academic-paper-strategist and produces an outline, evidence map and rewrite plan. |
| "Turn my draft into a final manuscript" | Loads academic-paper-composer and revises the draft toward a submission-ready DOCX. |
| "Lower my duplication score" | The composer rewrites high-value passages against the detection report. |
| "Keep my old database diagrams" | The composer restores legacy E-R diagrams and table descriptions instead of redrawing them. |
| "Finish the DOCX to the school template" | The composer formats fonts, headings, table sizes and the table of contents. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aaass554/codex-academic-paper-skills/main/skills/academic-paper-strategist/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/aaass554/codex-academic-paper-skills/main/skills/academic-paper-composer/SKILL.md | head -8
```

After installing, check the folder is present under ~/.codex/skills and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| academic-paper-strategist | Pass | Pass | Pass |
| academic-paper-composer | Pass | Pass | Warn |

The sample covers both indexed listings, with 5 Pass and 1 Warn across the three scanners and no Fail cells. The single Warn cell is academic-paper-composer in the Snyk column.

## Limitations

- Snapshot data, verified 2026-12-30: 244 combined installs across 2 indexed listings; 546 GitHub stars; MIT license; last pushed 2026-06-29. Counts drift over time.
- The GitHub README, skill descriptions and reference files are written in Chinese, targeting the Chinese undergraduate thesis workflow; a non-Chinese agent may need that context supplied externally.
- The two skills target software engineering and computer science undergraduate theses grounded in a real codebase, not general academic writing.
- Both skills write into a working draft with backup-first behavior, but a misdirected run can still touch the wrong file; review the handoff package before running the composer.

## Related

- [Codex Claude Academic Skills - Chinese Research Suite](/hermes/skills/catalog/codex-claude-academic-skills-setup)
- [Academic Writing Skills - Paper Workflow](/hermes/skills/catalog/academic-writing-skills-setup)
- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)
- [Research Paper Lifecycle Skills - Academic Writing Setup](/hermes/skills/catalog/research-paper-lifecycle-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the strategist first, then hand its plan to the composer; the two skills are designed to chain.
- Keep every claim traceable to code, SQL, config or docs; the strategist rejects unsupported prose.
- Back up the working draft before each composer run; the skill does not overwrite the original draft.
- Prefer restoring existing figures and table descriptions over redrawing them.
- Read docs/installation-and-faq.md before a first install for skill selection and troubleshooting.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
