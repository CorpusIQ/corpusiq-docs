---
title: "Ecommerce Visual Copywriting - Product Image SOP Setup"
description: "feichanggege/ecommerce-visual-copywriting-skill: 0.6K combined installs across 1 listing; ecommerce product image and copy playbooks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/feichanggege-ecommerce-visual-copywriting-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "ecommerce", "copywriting", "product images", "amazon a+"]
---

# Ecommerce Visual Copywriting - Setup Guide

**Source:** [feichanggege/ecommerce-visual-copywriting-skill](https://www.skills.sh/feichanggege/ecommerce-visual-copywriting-skill) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 1,785 stars, MIT license, `main` branch, last pushed 2026-12-16, SKILL.md at the repo root with an English companion SKILL.en.md; references, examples and scripts sit alongside it.
**Category:** E-commerce product image and copywriting playbooks
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`feichanggege/ecommerce-visual-copywriting-skill` turns product photos and verified specifications into on-image copy, product galleries, PDPs and Amazon A+ briefs. It can revise a single headline or deliver a full designer handoff with storyboards, per-image execution cards and image-generation prompts.

The skill is evidence-first: every factual, numerical or efficacy claim enters an evidence ledger before it reaches copy, unsupported claims are removed or downgraded, and a five-part quality gate blocks anything that scores below an internal 80-point line. The canonical SKILL.md is written in Chinese and defaults to Chinese output; SKILL.en.md is the English companion with the same evidence, compliance and execution rules, and the language switches on request.

## Installation

The README (English: README.en.md) documents the skills CLI install:

```bash
npx skills add feichanggege/ecommerce-visual-copywriting-skill
```

Manual installs cover Codex, Claude Code, the Claude plugin marketplace and Claude.ai. For Codex or Claude Code, clone the repo and copy SKILL.md, SKILL.en.md, LICENSE, agents/, references/, examples/ and scripts/ into `~/.codex/skills/ecommerce-visual-copywriting/` (or `~/.claude/skills/ecommerce-visual-copywriting/`). Claude Code can also install from the repo's own marketplace:

```text
/plugin marketplace add feichanggege/ecommerce-visual-copywriting-skill
/plugin install ecommerce-visual-copywriting@ecommerce-visual-copywriting-skill
```

For Claude.ai, build a minimal ZIP and upload it under Customize then Skills:

```text
python tools/package-skill.py --output dist/ecommerce-visual-copywriting.zip
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ecommerce-visual-copywriting | 574 | AI-powered e-commerce visual strategy for main images, PDP/A+, copywriting, localization, evidence-aware compliance and image prompts, with an evidence ledger and a five-part quality gate. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

For agent pipelines, the skill is a full operating procedure rather than a one-line prompt: it routes by intent (copy only, standard detail, professional detail, audit, designer handoff), builds an evidence ledger before writing, and runs a five-part self-review before delivery. An agent that follows it produces copy that a reviewer can trace claim by claim.

The evidence-first design matters where compliance is the failure mode: it refuses to invent sales, certifications, efficacy, comparisons, prices or reviews, and it blocks regulated promotions when statutory approval is missing. That is the opposite of the hallucination risk a generic image-copy prompt carries.

The repo also ships Python checkers (scripts/count-copy.py and scripts/scan-final-copy.py) that an agent can run before delivery to verify headline lengths and catch placeholders, plus a test suite for the skill itself.

## Usage

| You say | What happens |
|---|---|
| "Rewrite Unlock more possibilities for the second image; give me only the final line" | The skill returns a single line with no process notes; evidence and compliance checks still run. |
| "Plan a gallery for this kitchen rack; show me a storyboard first" | The skill builds an evidence ledger, maps buyer concerns to frames and returns a storyboard for confirmation. |
| "Hand off a full Amazon A+ plan to a designer" | The skill returns per-frame execution cards with composition, copy, a standalone image prompt and forbidden changes. |
| "Audit this existing PDP copy" | The skill finds problems in conversion logic, hierarchy, evidence and platform fit and makes the minimum necessary changes. |
| "Keep it in English for the US market" | The skill switches output language without changing the factual, evidence or compliance scope. |
| "Is this claim supported?" | The skill checks the claim against the evidence ledger and drops or downgrades anything unsupported. |

## Verification

Probe the English skill file before installing; it returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/feichanggege/ecommerce-visual-copywriting-skill/main/SKILL.en.md | head -20
```

The canonical SKILL.md and the English SKILL.en.md both live at the repo root. To validate a checkout, run the repo's own checks:

```bash
python tools/verify-skill.py
python -m unittest discover -s tests -v
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ecommerce-visual-copywriting | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings.

The single sampled skill passes all three scanners (Gen Agent Trust Hub, Socket and Snyk); no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-16: 574 combined installs across 1 indexed listing; 1,785 GitHub stars; MIT; last pushed 2026-12-16. Counts drift over time.
- The canonical SKILL.md is written in Chinese and defaults to Chinese output; use SKILL.en.md or ask the skill to switch language for English work.
- The skill provides an internal 80-point quality gate and compliance screening, but it does not give final legal advice, guarantee platform approval or publish listings automatically.
- Image text, packaging fidelity and mobile legibility still require inspection of the rendered artwork; the skill's self-review does not replace it.
- Platform rules, dimensions and category restrictions change over time; the skill tells agents to verify official sources rather than hard-coding them.

## Related

- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)
- [Branded Dropshipping Skills - Ecommerce Operator Setup](/hermes/skills/catalog/branded-dropshipping-skills-setup)
- [Copywriting Skills - Direct Response Ads and Pages Setup](/hermes/skills/catalog/robpalmer99-claude-code-copywriting-skills-setup)
- [Shopify Admin Skills - Store Operations and Routines Setup](/hermes/skills/catalog/40rty-ai-shopify-admin-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read references/output-contracts.md before a full plan or formal audit so cards come out in the documented template.
- Run python scripts/count-copy.py and scripts/scan-final-copy.py before delivery to verify copy lengths and catch placeholders.
- Resolve the product name first; the skill asks for a name or image-based naming authorization before a strategy or storyboard.
- Use audit mode on existing images or PDPs to get the minimum necessary changes rather than a full rewrite.
- Attach specification sheets and certificates where you have them; only Verified and Supported claims may appear as facts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
