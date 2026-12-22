---
title: "AIPOCH Medical Research Skills - Setup Guide"
description: "aipoch/medical-research-skills: 0.5K combined installs across 96 listings; medical research skills for evidence, protocol and writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aipoch-medical-research-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "medical research", "biomedical", "academic writing"]
---

# AIPOCH Medical Research Skills - Setup Guide

**Source:** [aipoch/medical-research-skills](https://www.skills.sh/aipoch/medical-research-skills) via skills.sh - 0.5K combined installs across 96 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 2,167 stars, MIT license, `main` branch, last pushed 2026-11-20, skills under `scientific-skills/` and `awesome-med-research-skills/<Category>/<name>/SKILL.md` (19,886 files).
**Category:** Medical research / biomedical
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 54 Pass, 4 Warn, 2 Fail.

AIPOCH Medical Research Skills is a curated library of 550+ medical research agent skills from AIPOCH (aipoch.com), built for the research workflow across four core areas: Evidence Insights, Protocol Design, Data Analysis and Academic Writing. Every skill is reviewed through MedSkillAudit, AIPOCH's domain-specific audit framework, before going live.

The library is organized into two directories: scientific-skills and awesome-med-research-skills, the latter a curated collection of 140 high-quality skills grouped by category. Only 96 listings are indexed on skills.sh, and the top listing, skill-auditor, is itself the auditing skill used to vet the rest of the library.

## Installation

The repo README carries no `npx skills add` line; it directs you to browse and copy folders. The skills.sh listing command is:

```bash
npx skills add aipoch/medical-research-skills
```

The README's own instructions are to clone and follow your platform's skill installation steps:

```bash
git clone https://github.com/aipoch/medical-research-skills.git
```

Then browse the `scientific-skills` and `awesome-med-research-skills` directories, choose a skill, and add its complete folder (SKILL.md plus supporting files) to your agent's skills directory. Review each skill's requirements and configure any dependencies or credentials it needs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| skill-auditor | 148 | Audit, score and improve any agent skill across 25 criteria plus research-integrity redlines. |
| medical-research-gap-finder | 10 | Find research gaps with an evidence audit trail across the literature. |
| journal-matchmaker | 10 | Match a manuscript to target journals by topic, design and evidence strength. |
| paper-to-claim-verifier | 8 | Verify that a claim traces back to the cited paper. |
| biomedical-search-strategy-builder | 8 | Build precision search strategies across PubMed and multiple databases. |
| search-pubmed | 6 | Precision medical literature search using the PubMed E-utilities API. |
| pubmed-search-specialist | 6 | PubMed Boolean query building for literature retrieval. |
| methods-section-writer | 6 | Write methods sections compliant with CONSORT, STROBE and PRISMA. |
| literature-close-read | 6 | Close reading of papers with structured annotation. |
| lab-result-interpretation | 6 | Turn lab results into clear, patient-friendly explanations with critical-value flags. |
| figure-legend-writer | 6 | Write publication-grade figure legends. |
| multi-database-literature-collector | 6 | Collect literature across multiple databases. |
| table-narrative-writer | 5 | Write table narratives for manuscripts. |
| reference-integrity-checker | 5 | Check reference integrity across the manuscript. |
| meta-protocol-writer | 5 | Write meta-analysis protocols. |
| literature-extensive-read | 5 | Extensive reading for rapid topic coverage. |
| graphical-abstract-generator | 5 | Generate graphical abstracts. |
| evidence-level-ranker | 5 | Rank evidence by study design. |
| discussion-composer | 5 | Compose discussion sections. |
| clinical-question-clarifier | 5 | Clarify clinical research questions. |

The remaining 76 indexed listings range from 2 to 4 installs.

## Why This Matters for Hermes Agents

The library's defining idea is domain-specific auditing: MedSkillAudit applies two hard veto gates (structural redlines and research-integrity redlines) plus a 25-criteria quality score before a skill goes live. The skill-auditor listing is the framework itself, so the library is self-hosting in a way few skill packs are.

The category structure maps cleanly onto a real research pipeline, from evidence discovery through protocol design and analysis to academic writing, with each stage further split (search strategy, paper reading, evidence mapping, gap identification). That stage-by-stage decomposition is a useful template for any domain where an agent must follow a regulated, auditable workflow.

The breadth is real but so is the skew: the top listing carries 148 installs while 76 of the 96 indexed listings sit between 2 and 4. Most of the library is essentially unbattle-tested on skills.sh despite the 2,167 GitHub stars.

## Usage

| You say | What happens |
|---|---|
| "Audit my skill before I publish it" | Uses skill-auditor for structural and research-integrity redlines plus a quality score. |
| "Find the research gap in this disease area" | Uses medical-research-gap-finder to surface gaps with an evidence trail. |
| "Build a PubMed search strategy for this review" | Uses biomedical-search-strategy-builder for precision multi-database queries. |
| "Match my manuscript to a target journal" | Uses journal-matchmaker by topic, design and evidence strength. |
| "Interpret these lab results for a patient" | Uses lab-result-interpretation to explain values and flag critical results. |
| "Verify the claims in this paper trace to its citations" | Uses paper-to-claim-verifier to check claim-to-citation integrity. |
| "Write the methods section for my manuscript" | Uses methods-section-writer with CONSORT, STROBE or PRISMA compliance. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aipoch/medical-research-skills/main/skill-auditor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/aipoch/medical-research-skills/main/scientific-skills/Other/search-pubmed/SKILL.md | head -12
```

After cloning, confirm the category layout: skills live under `scientific-skills/` and `awesome-med-research-skills/<Category>/<name>/SKILL.md`, and each skill folder should include its SKILL.md plus any supporting files before you enable it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| skill-auditor | Pass | Pass | Pass |
| medical-research-gap-finder | Pass | Pass | Warn |
| journal-matchmaker | Pass | Pass | Fail |
| paper-to-claim-verifier | Pass | Pass | Warn |
| biomedical-search-strategy-builder | Pass | Pass | Pass |
| search-pubmed | Pass | Pass | Warn |
| pubmed-search-specialist | Pass | Pass | Warn |
| methods-section-writer | Pass | Pass | Pass |
| literature-close-read | Pass | Pass | Pass |
| lab-result-interpretation | Pass | Pass | Fail |
| figure-legend-writer | Pass | Pass | Pass |
| multi-database-literature-collector | Pass | Pass | Pass |
| table-narrative-writer | Pass | Pass | Pass |
| reference-integrity-checker | Pass | Pass | Pass |
| meta-protocol-writer | Pass | Pass | Pass |
| literature-extensive-read | Pass | Pass | Pass |
| graphical-abstract-generator | Pass | Pass | Pass |
| evidence-level-ranker | Pass | Pass | Pass |
| discussion-composer | Pass | Pass | Pass |
| clinical-question-clarifier | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. Two skills carry a Snyk Fail (journal-matchmaker and lab-result-interpretation) and four carry a Snyk Warn; every skill passes the Gen Agent Trust Hub and Socket. The README notes that some inputs, such as scanned PDFs, need pre-processing before any skill can act.

## Limitations

- Snapshot data, verified 2026-12-21: 485 combined installs across 96 indexed listings; 2,167 GitHub stars; MIT license; last pushed 2026-11-20. Counts drift over time.
- The library contains 550+ skills but only 96 are indexed on skills.sh, and 76 of those sit between 2 and 4 installs, so most of the library has little install evidence.
- Install distribution is skewed: skill-auditor accounts for 148 of the 485 combined installs.
- Most sampled skills have no frontmatter description, so behavior descriptions come from the README's category prose rather than each SKILL.md.
- journal-matchmaker and lab-result-interpretation carry a Snyk Fail; review the skills.sh pages before relying on them.
- Medical output is for research support only; the README states that all outputs require researcher review and judgment before use.

## Related

- [MedSci Skills - Medical Research Agent Skills Setup](/hermes/skills/catalog/medsci-skills-setup)
- [Research Paper Lifecycle Skills - Academic Writing Setup](/hermes/skills/catalog/research-paper-lifecycle-setup)
- [CCFA Skills - Academic Paper and Research Suite](/hermes/skills/catalog/ccfa-skills-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with skill-auditor if you are curating skills yourself; it is the same framework AIPOCH uses to vet the rest of the library.
- Pre-process scanned PDFs and web-only preprints into Markdown before feeding them to the analysis skills; the README names cue-omni-reader for this.
- Browse by category under awesome-med-research-skills rather than installing the whole library; the tree is nearly 20,000 files.
- Read the skill's requirements before enabling it; several skills depend on external data sources or credentials.
- Keep the skill-auditor distinction in mind: it is a general skill-auditing tool, not a medical skill, despite living in this medical library.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
