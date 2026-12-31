---
title: "Research Units Pipeline Skills - Evidence-First Setup"
description: "willoscar/research-units-pipeline-skills: 4.3K combined installs across 95 listings; evidence-first research pipeline skills for recoverable runs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/willoscar-research-units-pipeline-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "research pipeline", "evidence", "academic writing", "latex"]
---

# Research Units Pipeline Skills - Setup Guide

**Source:** [willoscar/research-units-pipeline-skills](https://www.skills.sh/willoscar/research-units-pipeline-skills) via skills.sh - 4.3K combined installs across 95 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 519 stars, no LICENSE file, `main` branch, last pushed 2026-10-05, one skill per folder under `.codex/skills/<skill>/SKILL.md` (with optional assets, references and scripts), 767 files.
**Category:** Research pipeline orchestration (evidence-first writing, citation verification, LaTeX delivery)
**Quality Tier:** 🟡 Yellow. 20 of 95 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

willoscar/research-units-pipeline-skills is Research Harness, an open-source system that turns a research goal into a file-first, recoverable Run. The 95 indexed listings are semantic execution units: each skill declares its inputs, outputs, acceptance criteria and guardrails, and an evidence-first methodology prevents hollow writing by forcing structured intermediate artifacts.

The repository organizes focused skills into explicit Workflows (research-brief, paper-review, evidence-review, arxiv-survey, arxiv-survey-latex, idea-brainstorm, source-tutorial), preserves intermediate artifacts and decisions, checks observable contracts, and points failures back to the smallest repair surface. It runs from a source checkout with Python 3.10+ and uv rather than the skills CLI.

## Installation

The repository installs from a source checkout with Python 3.10+ and uv, not the skills CLI:

```bash
git clone https://github.com/WILLOSCAR/research-units-pipeline-skills.git
cd research-units-pipeline-skills
uv sync --locked

uv run rh goal create \
  --goal "Understand test-time adaptation for robotics and decide what to read" \
  --workflow research-brief \
  --workspace workspaces/robot-adaptation

uv run rh run start --workspace workspaces/robot-adaptation
```

`npx skills add willoscar/research-units-pipeline-skills` is the skills.sh listing command; the README carries none.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| latex-compile-qa | 158 | Compile a LaTeX project and run QA for missing refs, bib errors and broken citations, producing a PDF and a build report. |
| pdf-text-extractor | 130 | Download PDFs when available and extract plain text to support full-text evidence, writing a fulltext index and text files. |
| citation-verifier | 114 | Generate and verify BibTeX entries from paper notes into the references and verification files. |
| draft-polisher | 105 | Audit-style editing pass for the draft: remove template boilerplate, improve coherence and enforce citation anchoring. |
| paper-notes | 91 | Write structured summary, method, results and limitation notes for each paper in the core set. |
| claim-evidence-matrix | 68 | Seed the claim-evidence matrix from outline and notes so claims can be rewritten from evidence later. |
| section-logic-polisher | 64 | Logic pass per section file: enforce a clear first-paragraph thesis and surface paragraph-island risks. |
| latex-scaffold | 63 | Scaffold a LaTeX project from an existing Markdown draft with bibliography wiring. |
| arxiv-search | 58 | Retrieve arXiv paper metadata by keyword or offline export and save results as JSONL. |
| subsection-polisher | 57 | Polish one H3 unit into survey-grade prose with de-templating, contrast, evaluation and limitation, keeping citation keys. |
| terminology-normalizer | 56 | Normalize terminology across a draft to canonical terms and a synonym policy without changing meaning. |
| keyword-expansion | 55 | Expand and refine search keywords with synonyms, acronyms and exclusions, updating the queries file. |
| subsection-writer | 54 | Write survey prose into per-section files so each unit can be reviewed independently before merging. |
| evidence-auditor | 54 | Produce a claim-by-claim evidence gap report for paper review, grounded in an extracted claim ledger. |
| taxonomy-builder | 53 | Build a 2+ level taxonomy from a core paper set and scope constraints with short node descriptions. |
| novelty-matrix | 53 | Position the paper's overlap and delta against related work for novelty review. |

The remaining 79 indexed listings range from 17 to 51 installs.

## Why This Matters for Hermes Agents

Long research tasks can produce a polished PDF and still leave basic questions unanswered: which sources support this paragraph, what changed after the last failure, and can the work resume tomorrow without reconstructing a chat. Research Harness answers those by turning a goal into a Run with an explicit plan, pinned contracts and evidence-backed completion.

For a Hermes agent doing multi-step research, the value is inspectability and resumability: every transition has an owner, and a PASS means the artifacts and hashes agree, not that the answer is good. The evidence-first rule also matters for quality, since claims are anchored to sources before prose is merged and a template-residue gate keeps scaffolding out of the final paper.

The suite is honest about its limits too: it separates execution integrity and contract acceptance from research quality, so an agent does not mistake a green check for a correct conclusion.

## Usage

| You say | What happens |
|---|---|
| "Map test-time adaptation for robotics and tell me what to read" | Loads the research-brief workflow and produces a paper set, taxonomy and outline for review. |
| "Review this manuscript and trace every concern to the paper" | Loads paper-review and writes a review with claim-by-claim evidence gaps. |
| "Write an 8-10 page course paper on RAG evaluation as a PDF" | Loads arxiv-survey-latex and runs the survey through draft, LaTeX compile and QA. |
| "Compile my LaTeX and check for broken citations" | Loads latex-compile-qa and produces a PDF plus a build report of missing refs and bib errors. |
| "Normalize the terminology across my draft" | Loads terminology-normalizer and rewrites terms to canonical forms without changing meaning. |
| "Verify the BibTeX entries against my paper notes" | Loads citation-verifier and writes verified entries into the references and verification files. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/WILLOSCAR/research-units-pipeline-skills/main/.codex/skills/latex-compile-qa/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/WILLOSCAR/research-units-pipeline-skills/main/.codex/skills/citation-verifier/SKILL.md | head -8
```

After a source checkout, confirm the harness CLI works with `uv run rh --help`, then read the SKILL.md frontmatter for each skill's trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| latex-compile-qa | Pass | Pass | Pass |
| pdf-text-extractor | Pass | Warn | Warn |
| citation-verifier | Pass | Pass | Pass |
| draft-polisher | Pass | Pass | Pass |
| paper-notes | Pass | Pass | Pass |
| claim-evidence-matrix | Pass | Pass | Pass |
| section-logic-polisher | Pass | Pass | Pass |
| latex-scaffold | Pass | Pass | Pass |
| arxiv-search | Pass | Pass | Warn |
| subsection-polisher | Pass | Pass | Pass |
| terminology-normalizer | Pass | Pass | Pass |
| keyword-expansion | Pass | Pass | Pass |
| subsection-writer | Pass | Pass | Pass |
| evidence-auditor | Pass | Pass | Pass |
| taxonomy-builder | Pass | Pass | Pass |
| novelty-matrix | Warn | Pass | Pass |
| pipeline-router | Warn | Pass | Pass |
| synthesis-writer | Pass | Pass | Pass |
| redundancy-pruner | Pass | Pass | Pass |
| global-reviewer | Pass | Pass | Pass |

The sample covers 20 of 95 indexed listings, with 55 Pass, 5 Warn and 0 Fail across the three scanners. The 5 Warn cells fall on novelty-matrix and pipeline-router (Gen Agent Trust Hub), pdf-text-extractor (Socket and Snyk), and arxiv-search (Snyk). The other 75 listings were not sampled, and the repository ships no LICENSE file, so check the skills.sh security pages and terms before relying on them.

## Limitations

- Snapshot data, verified 2026-12-31: 4,308 combined installs across 95 indexed listings; 519 GitHub stars; no LICENSE file; last pushed 2026-10-05. Counts drift over time.
- Only 20 of the 95 indexed listings carry a sampled security verdict above; the other 75 are unreviewed here.
- The harness runs from a source checkout (Python 3.10+, uv), not the skills CLI, and the skills live under `.codex/skills/` rather than a top-level `skills/` directory.
- LaTeX and PDF delivery need extra tooling: `pdftotext` for PDF ingestion, and `latexmk`, XeLaTeX, BibTeX and `pdfinfo` for LaTeX output.
- The repository has no top-level LICENSE file; verify redistribution terms before embedding it in a product.

## Related

- [Claude Scholar - Research Pipeline for Agents](/hermes/skills/catalog/claude-scholar-setup)
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)
- [arXiv - Academic Paper Search Setup Guide](/hermes/skills/catalog/arxiv-setup)
- [Neuromechanist Research Skills - Academic Research Setup](/hermes/skills/catalog/neuromechanist-research-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Choose a Workflow by outcome (research-brief, paper-review, arxiv-survey) and let the skills stay implementation details until repair is needed.
- Approve each checkpoint before resuming; changing an approved outline, scope or protocol revokes the stale authorization.
- Keep the harness CLI in a uv-managed checkout so the pinned contract and kernel stay in sync across runs.
- Run `uv run rh improve diagnose` when a contract fails to find the smallest repair surface instead of rewriting the harness.
- Check the security pages on skills.sh for any listing outside the 20 sampled above before relying on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
