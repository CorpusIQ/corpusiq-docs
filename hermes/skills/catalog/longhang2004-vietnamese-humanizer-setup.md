---
title: "Vietnamese Writing Skills - Natural Vietnamese Prose Setup"
description: "longhang2004/vietnamese-humanizer: 0.8K combined installs across 5 listings; skills and a lint CLI for natural, consistent Vietnamese writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/longhang2004-vietnamese-humanizer-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "vietnamese", "writing", "humanizer", "translation"]
---

# Vietnamese Writing Skills - Setup Guide

**Source:** [longhang2004/vietnamese-humanizer](https://www.skills.sh/longhang2004/vietnamese-humanizer) via skills.sh - 0.8K combined installs across 5 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 102 stars, MIT license, `main` branch, last pushed 2026-12-08, one skill per folder under `skills/<name>/SKILL.md` with references and assets, 344 files.
**Category:** Vietnamese writing and editing (humanizing, translation cleanup, grammar, style consistency).
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 11 Pass, 2 Warn, 2 Fail.

longhang2004/vietnamese-humanizer is the project URL for Vietnamese Writing Skills, a set of four Agent Skills plus a Python lint CLI that edit Vietnamese prose without changing its facts. The four skills humanize templated or machine-like text, clean English-flavored translationese, check grammar and punctuation, and enforce a consistent style guide.

The repository is deliberately narrow: it does not classify authorship, produce an AI-probability score, or offer detector-evasion advice. Its linter reports surface signals for a person to review, backed by 63 deterministic lint patterns, 103 preservation-audited examples and a 211-case benchmark suite. skills.sh also indexes a fifth listing, impeccable, which has no directory in the current skills tree and no README description.

## Installation

Install all four skills with the skills CLI, or one skill by name:

```bash
npx skills add longhang2004/vietnamese-humanizer
npx skills add longhang2004/vietnamese-humanizer --skill humanizer-vi
```

As a Claude Code plugin:

```
/plugin marketplace add longhang2004/vietnamese-humanizer
/plugin install vietnamese-writing-skills@vietnamese-writing-skills
```

The repository also ships a Python lint CLI on PyPI: `python -m pip install vietnamese-writing-skills` (or `uv tool install vietnamese-writing-skills`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| humanizer-vi | 286 | Edits templated, machine-like Vietnamese into natural, clear, audience-appropriate prose without changing facts. |
| translationese-cleaner-vi | 189 | Removes English word order, nominalization, passive voice and cliches from translated Vietnamese. |
| style-guide-vi | 159 | Applies a consistent Vietnamese style guide for pronouns, terms, capitalization, numbers and formatting. |
| grammar-checker-vi | 159 | Checks spelling, punctuation, spacing, sentence structure, pronoun reference and collocations. |
| impeccable | 27 | Indexed listing with no directory in the current skills tree and no README description. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Vietnamese is a high-context language with strict pronoun and register rules, and machine-written Vietnamese carries recognizable tells: English word order, overuse of the passive, boilerplate openings and flat rhythm. This suite encodes those tells as patterns, so an agent edits toward natural prose instead of swapping in new cliches.

The fact-preservation constraint is the important part for builders: every skill and the linter are built to change wording, not content. Numbers, product names, conditions and deadlines are preserved, and the four output modes (clean_rewrite, review_comment, needs_author_decision, no_change) keep edits reviewable instead of silently rewriting.

The suite refuses the jobs it is not for: it does not score AI likelihood, guess authorship, or advise on evading detectors, which keeps it usable inside compliance-sensitive writing pipelines.

## Usage

| You say | What happens |
|---|---|
| "Edit this Vietnamese email, keep the numbers and deadlines" | humanizer-vi rewrites it naturally while preserving every fact. |
| "Check this for grammar and punctuation" | grammar-checker-vi reports spelling, spacing and structure issues. |
| "This reads like a bad translation" | translationese-cleaner-vi removes English word order and nominalization. |
| "Make these docs use consistent pronouns and terms" | style-guide-vi applies the Vietnamese style guide across the files. |
| "Lint this article for surface signals" | viet-writing-lint reports ERROR, WARNING and HEURISTIC findings for review. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/longhang2004/vietnamese-humanizer/main/skills/humanizer-vi/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/longhang2004/vietnamese-humanizer/main/skills/grammar-checker-vi/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| humanizer-vi | Pass | Pass | Fail |
| translationese-cleaner-vi | Pass | Pass | Pass |
| style-guide-vi | Pass | Pass | Warn |
| grammar-checker-vi | Pass | Pass | Pass |
| impeccable | Fail | Warn | Pass |

The sample covers all 5 indexed listings, with 11 Pass, 2 Warn and 2 Fail across the three scanners. The two Fail cells land in humanizer-vi (Snyk) and impeccable (Gen Agent Trust Hub); the Warn cells sit in style-guide-vi (Snyk) and impeccable (Socket). Re-check the security pages before relying on any of them.

## Limitations

- Snapshot data, verified 2026-12-27: 820 combined installs across 5 indexed listings; 102 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- impeccable is indexed but has no directory in the current skills tree and no README entry; treat its provenance as unresolved.
- The skills and their SKILL.md descriptions are written in Vietnamese; the English summaries here condense them.
- The linter cannot prove semantic equivalence: regexes and validators can miss problems or produce false positives, and 103 examples cannot cover every regional or register difference.
- The project does not classify authorship or score AI probability; do not use it to evade detectors.

## Related

- [Trussary Vietnamese Language - Professional Copy Setup](/hermes/skills/catalog/trussary-vietnamese-language-setup)
- [Humanizer - Anti-AI-Slop Text Humanizer Setup Guide](/hermes/skills/catalog/humanizer-setup)
- [Ultimate Humanizer - Anti-AI-Slop Skill Setup Guide](/hermes/skills/catalog/ultimate-humanizer-setup)
- [Humanizer RU - De-AI Writing Skill Setup](/hermes/skills/catalog/thevseprod-humanizer-ru-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with --skill; the four skills are independent and a short list routes more reliably.
- Ask for the result (natural, fact-preserving prose), not the skill name; the agent picks from the descriptions.
- Keep humanizer-vi away from authorship-inference or detector-evasion asks; the skill declines those by design.
- Use the four output modes (clean_rewrite, review_comment, needs_author_decision, no_change) to keep edits reviewable.
- For CI, wire viet-writing-lint into pre-commit so surface signals surface before human review.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
