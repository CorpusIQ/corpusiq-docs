---
title: "Academic Writing Refiner - CS Paper Polish Setup"
description: "zihan-zhu/academic-writing-refiner: 0.1K combined installs across 1 listing; a Claude Skill that refines CS paper drafts for top-tier venues."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zihan-zhu-academic-writing-refiner-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "academic writing", "latex", "paper"]
---

# Academic Writing Refiner - Setup Guide

**Source:** [zihan-zhu/academic-writing-refiner](https://www.skills.sh/zihan-zhu/academic-writing-refiner) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-02-08, skill at `academic-writing-refiner/SKILL.md` with a `.skill` bundle and reference files, 7 files.
**Category:** Academic writing refinement for computer science papers
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

zihan-zhu/academic-writing-refiner is a single Claude Skill that refines academic writing for computer science research papers targeting top-tier venues: NeurIPS, ICLR, ICML, AAAI, IJCAI, ACL, EMNLP, NAACL, CVPR, WWW, KDD, SIGIR and CIKM. It turns rough or intermediate drafts into polished, publication-ready prose, prioritizing clarity and precision over fancy vocabulary.

The skill is LaTeX-aware (preserving cite, ref, equations and macros) and venue-aware across ML, NLP, CV and IR/Web community norms. It handles full-paper and section-by-section refinement, rebuttal writing, and a light grammar-only proofreading mode.

## Installation

skills.sh lists `npx skills add zihan-zhu/academic-writing-refiner`; the README carries no skills CLI command and installs through the Claude Skills upload instead.

```text
1. Download academic-writing-refiner.skill from the repository
2. Open Claude Settings, then Skills, then Add Skill
3. Upload the .skill file
```

Or copy the `academic-writing-refiner/` folder into `~/.claude/skills/` (all projects) or `.claude/skills/` (this project only).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| academic-writing-refiner | 141 | Refine CS paper drafts for top-tier venues: full paper or single section, LaTeX-aware, with a rebuttal guide. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Computer science papers have community-specific conventions, and a generic copy edit can strip the LaTeX commands or flatten the section structure reviewers expect. This skill encodes those conventions per section, from abstract through conclusion, and edits LaTeX without touching cite, ref, equations or macros, which is exactly where a general-purpose agent tends to break a draft.

The venue-awareness is the practical win: the skill adapts to ML, NLP, CV and IR/Web norms, so the same instruction produces a NeurIPS-style introduction or an ACL-style related work without the agent guessing the community's expectations.

The rebuttal guide extends the skill past drafting: when reviews come back, the same skill drafts an author response, so a Hermes agent can carry a paper from submission to camera-ready in one workflow.

## Usage

| You say | What happens |
|---|---|
| "Refine this introduction for my ICML submission" | Runs the skill and returns refined text with notes on substantive changes. |
| "Help me write a rebuttal for these NeurIPS reviews" | Uses the rebuttal guide to draft an author response. |
| "Light edit only, just fix grammar" | Runs the grammar-only mode without substantive rewrites. |
| "Polish my related work section" | Applies section-specific conventions for related work. |
| "Clean up my LaTeX draft" | Preserves cite, ref, equations and macros while refining the prose. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zihan-zhu/academic-writing-refiner/main/academic-writing-refiner/SKILL.md | head -8
```

After installing, check the skill appears in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| academic-writing-refiner | Pass | Pass | Pass |

The single indexed listing returns 3 Pass and 0 Warn across the three scanners. No findings in this sample; still re-check the skills.sh page before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 141 combined installs across 1 indexed listing; 5 GitHub stars; MIT; last pushed 2026-02-08. Counts drift over time.
- A single, narrow skill: it targets CS academic writing only, not general copy editing or other fields.
- The output flags issues it cannot fix rather than silently rewriting them, so some substantive problems still need the author.
- The venue list skews ML, NLP, CV and IR/Web; communities such as ICSE, CHI and OSDI are not covered and need custom conventions.
- Last pushed 2026-02-08, so venue-specific guidance may lag recent conference format changes.

## Related

- [Academic Writing Skills - Evidence-Locked Manuscript Setup](/hermes/skills/catalog/wenyuchiou-academic-writing-skills-setup)
- [Nature Skills - Academic Writing Setup](/hermes/skills/catalog/nature-skills-setup)
- [Academic Research Skills - Literature to Manuscript Setup](/hermes/skills/catalog/yuanyuanma03-academic-research-skills-setup)
- [Aut Sci Write - Academic Research Workflow Setup](/hermes/skills/catalog/shzhao27208-aut-sci-write-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Name the venue and the section when you invoke it; the skill tailors conventions to both.
- Use the light mode for a grammar-only pass and save the full refinement for structural changes.
- Let the skill return notes on what it changed and what it could not fix, so the author still reviews substantive edits.
- Keep the LaTeX intact: the skill is built to preserve cite, ref and equations, but a quick diff before committing is still cheap insurance.
- For reviews, invoke the rebuttal guide before drafting a response so each reviewer point is addressed deliberately.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
