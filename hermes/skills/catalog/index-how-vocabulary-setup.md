---
title: "Index.how Vocabulary - Design Terminology Setup"
description: "index-how/vocabulary: 1.3K combined installs across 1 indexed listing; the precise design and UI vocabulary behind index.how/to/articulate."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/index-how-vocabulary-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "design vocabulary", "ui terminology", "accessibility"]
---

# Index.how Vocabulary - Setup Guide

**Source:** [index-how/vocabulary](https://www.skills.sh/index-how/vocabulary) via skills.sh - 1.3K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 87 stars, no LICENSE file, `main` branch, last pushed 2026-06-09, one skill at `skills/vocabulary/` with a terms index and a vocabulary file (5 files).
**Category:** Design and UI terminology reference
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Index-how/vocabulary is the reference skill behind index.how/to/articulate, a glossary of precise design and UI terminology. It covers typography, color, iconography, layout, interaction, motion, accessibility, information architecture, copywriting, tools, analysis and components.

The skill is for reaching the exact word for a design concept, disambiguating near-synonyms (badge vs tag, tooltip vs popover, opacity vs visibility, kerning vs tracking), and writing or reviewing copy, specs and commits with exact terminology instead of vague language. The repo is tiny: one SKILL.md plus a terms index and a vocabulary file.

## Installation

The README carries no install instructions; it is a single link to index.how/to/articulate. The skills.sh listing command is:

```bash
npx skills add index-how/vocabulary
```

The repo layout also drops directly into an agent skills directory: copy `skills/vocabulary/` (the SKILL.md, terms-index.md and vocabulary.md) into the skills folder your agent reads.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vocabulary | 1,316 | The precise design and UI vocabulary used on index.how/to/articulate, covering typography, color, layout, motion, accessibility and more. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Naming is a surprisingly high-leverage part of an agent's output quality. When an agent writes a UI spec, a commit message or a component name, the difference between the exact term and a near-miss (tooltip vs popover, kerning vs tracking) is the difference between something a designer can act on and something that has to be re-explained.

This skill encodes that vocabulary as a lookup the agent can consult before speaking, which fixes a class of vague output at the source. For a builder shipping design or front-end work through an agent, wiring this glossary into the writing and review steps gives every spec, label and review comment a shared, precise terminology.

Because it is a single static glossary with no scripts, it is also a safe, minimal example of a reference skill: no side effects, no credentials, nothing to audit beyond the text itself.

## Usage

| You say | What happens |
|---|---|
| "What is the term for the space between two letters?" | Returns the exact typographic term (tracking or kerning) with its definition. |
| "Is this a badge or a tag?" | Disambiguates the confusable near-synonyms with their proper names. |
| "Review this spec for vague wording" | Flags loose UI language and suggests exact terminology. |
| "What is the difference between opacity and visibility?" | Explains the distinction for a component or CSS decision. |
| "Name this component correctly" | Picks the proper term from the index instead of an invented label. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/index-how/vocabulary/main/skills/vocabulary/SKILL.md | head -20
```

After installing, confirm `skills/vocabulary/` is present with its SKILL.md, terms-index.md and vocabulary.md files.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vocabulary | Pass | Pass | Pass |

The single indexed listing passes all three scanners (Gen Agent Trust Hub, Socket and Snyk). It is a static glossary with no scripts or network calls, so the attack surface is the text itself.

## Limitations

- Snapshot data, verified 2026-12-19: 1,316 combined installs across 1 indexed listing; 87 GitHub stars; no LICENSE file; last pushed 2026-06-09. Counts drift over time.
- No LICENSE file at the repo root; the content is a glossary, but confirm reuse rights before redistributing it.
- The README is a single link with no install or usage documentation; everything practical lives inside the SKILL.md and vocabulary files.
- The repo last pushed 2026-06-09, so it is effectively frozen and its terminology reflects that date.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Consult the glossary before writing specs or commits to replace vague terms with the exact word.
- Disambiguate confusables (badge vs tag, tooltip vs popover) before naming components.
- Read the SKILL.md and terms-index.md directly; the README carries no usage detail.
- Pair it with a UI review or design audit skill to name findings precisely.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
