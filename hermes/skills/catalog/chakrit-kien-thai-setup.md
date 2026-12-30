---
title: "Kien Thai - Thai Writing Skills Setup"
description: "chakrit/kien-thai: 0.4K combined installs across 2 listings; skills that write and audit natural Thai prose, countering AI-sounding Thai."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chakrit-kien-thai-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "thai language", "writing", "audit loop"]
---

# Kien Thai - Setup Guide

**Source:** [chakrit/kien-thai](https://www.skills.sh/chakrit/kien-thai) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 123 stars, MIT license, `main` branch, last pushed 2026-11-13, two skills under `skills/<name>/SKILL.md` with reference files and scripts, 92 files.
**Category:** Writing and language quality (Thai prose style, audit loops, register and voice)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

chakrit/kien-thai teaches an agent to write Thai that reads like a native writer rather than generic AI output, countering the training-data skew toward over-formal, calqued Thai. The rules are distilled from real Thai dev blogs, bank explainers, newer columnists and respected translators, and are organized around a seven-point framing framework rather than a flat list of forbidden phrases.

The second skill, kode-thai, wraps an iterative audit-and-fix loop around kien-thai: it repeats audit and fix passes on Thai prose until a full pass produces no new edits. The repository ships its own pytest harness that compares outputs with and without the skill, plus a local Typhoon model leg for drafting.

## Installation

The GitHub README carries no `npx skills add` line; it describes copying the skill folder and importing it. The skills.sh listing command is:

```bash
npx skills add chakrit/kien-thai
```

The README's own instructions: copy the `skills/kien-thai/` folder into the project's `.claude/skills/`, or import it with the ACE tool (`ace import skills/kien-thai` from a clone of the repository).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kien-thai | 276 | Write or translate Thai prose that reads native, with framing, register and anti-pattern rules. |
| kode-thai | 147 | Run the iterative audit-and-fix loop on Thai prose until a pass makes no new edits. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Thai written by AI tends to be over-formal, over-polite and calqued from English, which native readers notice and abandon. This suite encodes a seven-point framing framework (topic-first, conditions before the main clause, spacing and paragraph breaks over full stops, sentence-final particles, and rhetorical questions to shift topics) that produces natural Thai rather than patching individual phrases.

For a Hermes agent producing Thai deliverables, kode-thai's audit loop is the practical workhorse: it keeps auditing and fixing until a pass is clean, which is more rigorous than a single rewrite. The trade-off is token cost, which the README is explicit about: the skill plus its references run to tens of thousands of tokens, and long multi-pass audits can burn through context budget fast.

The repository treats its rules as evidence-backed: every rule traces to real writing, and a new rule with no source is flagged as provisional. That discipline matters for a language-quality skill, where made-up rules do more harm than none.

## Usage

| You say | What happens |
|---|---|
| "Write this blog post in Thai" | Loads kien-thai and applies the framing framework and register rules. |
| "Translate this into Thai" | Loads kien-thai and produces natural Thai rather than a calque. |
| "Audit my Thai writing in a loop" | Loads kode-thai and repeats audit and fix passes until clean. |
| "Rewrite this Thai paragraph" | Loads kien-thai and edits against the anti-pattern blocklist. |
| "Make this landing page read natively" | Loads kien-thai and chooses the right register for the audience. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/chakrit/kien-thai/main/skills/kien-thai/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kien-thai | Pass | Pass | Pass |
| kode-thai | Pass | Pass | Pass |

The sample covers both indexed listings, with 6 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 423 combined installs across 2 indexed listings; 123 GitHub stars; MIT; last pushed 2026-11-13. Counts drift over time.
- The skill and its references run to tens of thousands of tokens; multi-pass audit loops are token-heavy, so budget context before running them.
- The GitHub README is written in Thai; this guide summarizes it in English.
- The repository's own evaluation notes that quality judgments are a human task and that its automated checks flag mechanical issues, not writing quality.

## Related

- [Vietnamese Writing Skills - Natural Vietnamese Prose Setup](/hermes/skills/catalog/longhang2004-vietnamese-humanizer-setup)
- [Chinese Style Guide - Writing and Formatting Setup](/hermes/skills/catalog/rightcapitalhq-chinese-style-guide-setup)
- [Naskah ID - Indonesian Academic Writing Skill Setup](/hermes/skills/catalog/nothinx-naskah-id-setup)
- [Academic Writing Refiner - CS Paper Polish Setup](/hermes/skills/catalog/zihan-zhu-academic-writing-refiner-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use kien-thai directly for a single rewrite; use kode-thai only when you want repeated passes until clean.
- Pin the register for the audience before drafting; the skill ships six register families.
- Budget context for the audit loop; scope the register first to cut the loaded references.
- Keep the audit loop for prose deliverables, not for short UI strings or button labels.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
