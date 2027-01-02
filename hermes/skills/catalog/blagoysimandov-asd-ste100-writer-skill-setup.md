---
title: "ASD-STE100 Writer Skill - Simplified Technical English Setup"
description: "blagoysimandov/asd-ste100-writer-skill: 0.4K combined installs across 1 listing; an ASD-STE100 Simplified Technical English writer and rewriter skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/blagoysimandov-asd-ste100-writer-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "technical writing", "ste", "controlled language"]
---

# ASD-STE100 Writer Skill - Setup Guide

**Source:** [blagoysimandov/asd-ste100-writer-skill](https://www.skills.sh/blagoysimandov/asd-ste100-writer-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 116 stars, no LICENSE file, `main` branch, last pushed 2026-11-09, a single `skills/ste100-writer/SKILL.md` plus three references, 21 files.
**Category:** Technical writing (ASD-STE100 Simplified Technical English)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

blagoysimandov/asd-ste100-writer-skill is a single installable skill that writes and rewrites technical documents in ASD-STE100 Simplified Technical English, the controlled language used for aircraft, defense and industrial maintenance procedures. It turns passive, verbose text into short imperative sentences a non-native reader can follow and a translation system can handle.

The skill ships three reference files: a rule summary, a final checklist and example word choices. The repository includes before and after examples of a marketing-heavy README rewritten into STE, plus evals that exercise descriptive data, procedures and safety warnings.

## Installation

Install with the skills CLI, or target one agent by name:

```bash
npx skills add blagoySimandov/asd-ste100-writer-skill
```

```bash
npx skills add blagoySimandov/asd-ste100-writer-skill -a claude-code -g -y
```

List what the repository offers before installing with `npx skills add blagoySimandov/asd-ste100-writer-skill --list`. Without the CLI, clone the repository and copy `skills/ste100-writer` into `~/.claude/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ste100-writer | 399 | Writes and rewrites technical documents in ASD-STE100 Simplified Technical English. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Controlled language is a rule set a model can follow precisely, which makes it one of the more reliable automated writing tasks: the skill's checklist and word-choice table give an agent concrete, testable constraints instead of a vague "simplify this" instruction. The output is easy to translate, easy for non-native readers, and consistent across documents.

For maintenance and safety content, that consistency is the point. A warning or a procedure written in STE survives translation without ambiguity, and the skill keeps all technical and safety data intact while it rewrites the phrasing around it.

The before and after examples in the repository are the fastest way to judge the skill: a real README full of marketing words, gerunds and long passive sentences is reduced to short, direct instructions, which is exactly the transformation a builder should expect.

## Usage

| You say | What happens |
|---|---|
| "Rewrite this maintenance procedure in ASD-STE100" | Loads ste100-writer and rewrites each sentence as a short imperative instruction. |
| "Simplify this manual for non-native readers" | Applies the STE rules and word-choice table to the source text. |
| "Keep all technical and safety data while rewriting" | Preserves values and warnings while shortening the surrounding prose. |
| "Check my document against the STE rules" | Runs the final checklist and flags sentences that break the standard. |

## Verification

Confirm the skill and its rules reference exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/blagoySimandov/asd-ste100-writer-skill/main/skills/ste100-writer/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/blagoySimandov/asd-ste100-writer-skill/main/skills/ste100-writer/references/rules.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ste100-writer | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2027-01-02: 399 combined installs across 1 indexed listing; 116 GitHub stars; no LICENSE file; last pushed 2026-11-09. Counts drift over time.
- The repository has no LICENSE file, so its reuse terms are not stated.
- It is a single skill with a single indexed listing; the suite has no related capabilities beyond STE rewriting.
- The install commands use blagoySimandov casing while the skills.sh source uses lowercase blagoysimandov.
- STE is designed for technical and maintenance text, not marketing copy; the rewrite removes promotional phrasing by design.

## Related

- [ASD-STE100 Skill - Simplified Technical English](/hermes/skills/catalog/asd-ste100-skill-setup)
- [Woosal1337 Blog - ASD-STE100 Writing Skills Setup](/hermes/skills/catalog/woosal1337-blog-setup)
- [Unslop - De-AI Writing Skill for Agents](/hermes/skills/catalog/unslop-setup)
- [Proseify - Anti-Prose-Slop Book Writing Setup](/hermes/skills/catalog/proseify-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the prompt specific: name the document type and confirm technical and safety data must survive.
- Rewrite in passes, applying the rule summary first and the checklist last.
- Use the repository's before and after examples as a calibration reference for the output.
- For aircraft and defense work, pair the skill with a human review of every warning and caution.
- Do not expect it to add technical content; it shortens and clarifies what is already there.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
