---
title: "Research Workflow Skills - Academic Research Setup"
description: "luwill/research-skills: 3.3K combined installs across 11 indexed listings. Academic research skills for proposals, reviews, papers and slides."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/research-workflow-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "academic research", "literature review", "paper writing"]
---

# Research Workflow Skills - Setup Guide

**Source:** [luwill/research-skills](https://www.skills.sh/luwill/research-skills) via skills.sh - 3.3K combined installs across 11 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [luwill/research-skills](https://github.com/luwill/research-skills), 896 stars, no top-level LICENSE file (the README states MIT), branch main, last pushed 2026-11-06, not archived. Skills live in <name>/SKILL.md directories at the repo root.

**Category:** Academic Research - proposals, reviews, papers and slides for agents

**Quality Tier:** 🟡 Yellow. 10 of 11 skills sampled: 25 Pass, 5 Warn, 0 Fail verdicts across the three scanners. Warn skills: research-proposal, paper-analyst, literature-scout, survey-director and scholar-slides (Snyk). The repository has no top-level LICENSE file.

luwill/research-skills is a collection of Claude Code skills for academic research workflows, built around the idea that common research experiences and processes can be encapsulated into agent skills. It spans proposal writing, literature retrieval, review drafting, paper writing, and slide decks. Six skills ship in-tree with their own SKILL.md at the repo root.

The install index lists 11 skills, but only six have a matching directory in the current tree. The other five indexed listings (paper-analyst, literature-scout, survey-writer, quality-editor, survey-director) carry install counts without an in-tree counterpart. The six shipped skills share a citation-integrity discipline: the five writing and rendering skills instantiate the same five-rule anti-fabrication core, while lit-search is the retrieval half.

## Installation

The README documents six installable skills. Copy the desired folders into your Claude Code skills directory:

```bash
cp -r medical-imaging-review ~/.claude/skills/
cp -r paper-slide-deck       ~/.claude/skills/
cp -r research-proposal      ~/.claude/skills/
cp -r research-paper         ~/.claude/skills/
cp -r scholar-slides         ~/.claude/skills/
cp -r lit-search             ~/.claude/skills/
```

scholar-slides and lit-search carry their own toolchains; after copying, provision them once:

```bash
cd ~/.claude/skills/scholar-slides && ./install.sh
cd ~/.claude/skills/lit-search     && ./install.sh   # needs uv + Python 3.11+
```

Prereqs: Python 3.11+ and Node 18+ for scholar-slides; uv + Python 3.11+ for lit-search.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| research-proposal | 978 | Drafting PhD and doctoral research proposals with verified citations |
| medical-imaging-review | 695 | Planning and drafting medical imaging AI literature reviews |
| paper-slide-deck | 511 | Stylized AI-generated slide images for sharing |
| paper-analyst | 211 | No counterpart in the current tree |
| literature-scout | 208 | No counterpart in the current tree |
| survey-writer | 194 | No counterpart in the current tree |
| quality-editor | 185 | No counterpart in the current tree |
| survey-director | 178 | No counterpart in the current tree |
| scholar-slides | 94 | Fidelity-first academic slide decks with editable equations |
| lit-search | 52 | Exhaustive time-windowed literature retrieval with measured recall |
| research-paper | 18 | Drafting original research articles (IMRaD) from completed experiments |

All 11 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This collection is a worked example of how to turn research craft into agent skills. Its strongest asset is the shared five-rule citation-integrity discipline: every writing skill verifies each reference against a real source (DOI, PMID, arXiv, or Zotero), flags unverifiable entries instead of fabricating them, and backs the check with an executable script that reconciles in-text citations against the bibliography. lit-search goes further by making literature recall measurable, reporting a gold-set recall figure and PRISMA counts that refuse to render when they do not add up. The two-stage split is also worth copying: lit-search builds the corpus, then a writing skill consumes its dois.md. For a Hermes builder the deliberate division between scholar-slides (fidelity-first, editable equations) and paper-slide-deck (stylized AI images) shows how two skills can serve the same surface with opposite priorities. The main caution is index drift, since five indexed listings have no tree counterpart.

## Usage

| You say | What happens |
|---|---|
| "Draft my PhD research proposal" | research-proposal runs its five-phase write-with-verify workflow and verifies every citation |
| "Systematically review the literature on this topic" | lit-search retrieves a time-windowed corpus and reports measured recall |
| "Write a survey of medical imaging AI" | medical-imaging-review scaffolds a review project with a claim ledger |
| "Turn this paper into slides for my defense" | scholar-slides builds a fidelity-first deck with editable equations and cited figures |
| "Make stylized images from this article" | paper-slide-deck renders shareable AI-generated slide images in one of 17 styles |
| "Write the paper from these results" | research-paper drafts an IMRaD article bound to a reporting checklist |

## Verification

After copying the folders, confirm the skills landed:

```bash
ls ~/.claude/skills/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/luwill/research-skills/main/research-proposal/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| research-proposal | Pass | Pass | Warn |
| medical-imaging-review | Pass | Pass | Pass |
| paper-slide-deck | Pass | Pass | Pass |
| paper-analyst | Pass | Pass | Warn |
| literature-scout | Pass | Pass | Warn |
| survey-writer | Pass | Pass | Pass |
| quality-editor | Pass | Pass | Pass |
| survey-director | Pass | Pass | Warn |
| scholar-slides | Pass | Pass | Warn |
| lit-search | Pass | Pass | Pass |

Five sampled skills carry a single Snyk Warn; the other five returned Pass from all three scanners. The un-sampled listing (research-paper) has no published verdicts. The repository has no top-level LICENSE file (the README states MIT), so confirm licensing before production use.

## Limitations

- Snapshot data, verified 2026-12-01: 3,324 combined installs across 11 indexed listings; 896 GitHub stars; no top-level LICENSE file; last pushed 2026-11-06. Counts drift over time.
- Index drift: five indexed listings (paper-analyst, literature-scout, survey-writer, quality-editor, survey-director) have no matching directory in the current tree.
- The README states MIT License but the repository has no top-level LICENSE file; only the lit-search subdirectory ships its own LICENSE.
- scholar-slides and lit-search need extra provisioning (install.sh plus Python 3.11+, and Node 18+ for scholar-slides, uv for lit-search).
- One indexed listing (research-paper) has no published security verdicts on skills.sh.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Scientific Agent Skills - Research Workflow Setup](/hermes/skills/catalog/scientific-agent-skills-setup)
- [Scientific Skills - Literature Search Suite Setup](/hermes/skills/catalog/yorkeccak-scientific-skills-setup)
- [Research Paper Writing Pipeline - Hermes Skill Setup Guide](/hermes/skills/catalog/research-paper-writing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run lit-search first, then feed its dois.md to medical-imaging-review for an end-to-end systematic review.
- Use scholar-slides for a live talk and paper-slide-deck only for shareable visuals; they are deliberately different tools.
- Every writing skill enforces the same five-rule citation-integrity core, so the discipline carries across proposal, paper, and slides.
- Pass --runs-root to lit-search to keep run artifacts out of the skill folder; a systematic run can reach hundreds of MB.
- Confirm a skill directory exists before depending on it, since five indexed listings have no tree counterpart.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
