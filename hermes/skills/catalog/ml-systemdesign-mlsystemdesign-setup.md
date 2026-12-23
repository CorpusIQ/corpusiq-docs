---
title: "ML System Design - Agent Review Skills Setup"
description: "ml-systemdesign/mlsystemdesign: 0.5K combined installs across 3 listings; ML system design review, doc compression and stage-gate skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ml-systemdesign-mlsystemdesign-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "ml system design", "review", "ai"]
---

# ML System Design - Setup Guide

**Source:** [ml-systemdesign/mlsystemdesign](https://www.skills.sh/ml-systemdesign/mlsystemdesign) via skills.sh - 0.5K combined installs across 3 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 909 stars, MIT license, `main` branch, last pushed 2026-08-22, `skills/<name>/SKILL.md` layout with 41 files.
**Category:** ML system design review
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

MLSystemDesign is the companion repository to the Manning book Machine Learning System Design, shipping templates, worked design-document examples and, in a recent addition, agent skills. The repo gives agents a concrete framework for reviewing ML and AI system designs, compressing design documents and running stage-gate decisions.

The three indexed skills are ml-system-design-review (grade a design doc, repo or both), lossless-doc-compress (remove only provable redundancy) and ai-stage-gate (Go, Kill or Pivot decisions built on a Stage-Gate process for AI products). The top listing, ml-system-design-review, applies the Kravchenko and Babushkin framework.

## Installation

```bash
npx skills add ML-SystemDesign/MLSystemDesign
```

See the repo's skills/README.md for details and usage.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ml-system-design-review | 196 | Review ML system design docs, repos, RAG and LLM architectures and ML readiness with a verdict and fix plan. |
| lossless-doc-compress | 176 | Compress a design doc, PRD or RFC removing only provable redundancy, with a removal log and scorecard. |
| ai-stage-gate | 127 | Run a Stage-Gate review for an AI product with Go, Kill or Pivot decisions and fast-track options. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

This trio covers three adjacent but distinct needs in an ML builder's loop: grade a design, tighten a document without losing decisions, and decide whether to keep funding a feature. Each skill is grounded in a published framework rather than generic advice, which makes the output more checkable than a free-form review.

The review skill applies the book's framework to produce a verdict, a stage-aware gradecard, severity-ranked findings and a prioritized fix plan, for a design doc, a repo, or both. That is the pattern to copy for any domain review: a rubric, a grade, and a fix list in one pass.

The doc-compression skill is notable for its fidelity rule: it removes only provable redundancy (filler, hedging, LLM-slop, restated content), never a fact, number, decision or caveat, and flags every judgment call. That discipline matters for agents that summarize internal documents.

## Usage

| You say | What happens |
|---|---|
| "Review my ML design doc" | Uses ml-system-design-review to grade the design and list severity-ranked findings. |
| "Tighten this PRD without losing information" | Uses lossless-doc-compress to remove only provable redundancy and return a removal log. |
| "Should we advance this AI feature to the next stage?" | Uses ai-stage-gate to run value and technical checks and return a Go, Kill or Pivot decision. |
| "Grade this RAG architecture" | Uses ml-system-design-review against the modern-ai-systems reference. |
| "De-slop this architecture note" | Uses lossless-doc-compress to strip filler and hedging while keeping decisions. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ml-systemdesign/mlsystemdesign/main/skills/ml-system-design-review/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ml-systemdesign/mlsystemdesign/main/skills/ai-stage-gate/SKILL.md | head -12
```

After installing, check that the chosen skill directory exists under the agent's skills folder, then read its `SKILL.md` frontmatter to confirm the trigger description.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ml-system-design-review | Pass | Pass | Pass |
| lossless-doc-compress | Pass | Pass | Pass |
| ai-stage-gate | Pass | Pass | Pass |

All three sampled listings pass all three scanners. The skills are prompt-only guidance with no bundled runtime code, so the residual risk is low; review the reference files before relying on them for production decisions.

## Limitations

- Snapshot data, verified 2026-12-22: 499 combined installs across 3 indexed listings; 909 GitHub stars; MIT license; last pushed 2026-08-22. Counts drift over time.
- The review framework is opinionated (the book's methodology); treat it as one rubric rather than a universal standard.
- The skills assume design documents in the repo's template style, so results vary with document structure.
- The three skills are instructions only; they ship no model-serving or evaluation code.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [System Design Skills - Reasoning-Driven Architecture](/hermes/skills/catalog/system-design-skills-setup)
- [UI Craft - Design Engineering System Setup](/hermes/skills/catalog/ui-craft-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use ml-system-design-review alongside the repo's templates/basic_ml_design_doc.md for new designs.
- Point lossless-doc-compress at the review output to tighten it without dropping decisions.
- Run ai-stage-gate before committing to a full build when value or technical risk is unclear.
- Start from the worked Retail Demand Forecasting example in the repo for depth and tone.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
