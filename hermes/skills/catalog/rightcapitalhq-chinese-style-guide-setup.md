---
title: "Chinese Style Guide - Writing and Formatting Setup"
description: "rightcapitalhq/chinese-style-guide: 0.3K combined installs across 1 listing; Chinese writing and formatting standards for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rightcapitalhq-chinese-style-guide-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "chinese writing", "typography"]
---

# Chinese Style Guide - Setup Guide

**Source:** [rightcapitalhq/chinese-style-guide](https://www.skills.sh/rightcapitalhq/chinese-style-guide) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 124 stars, MIT license, `main` branch, last pushed 2026-12-23, the skill under `.claude/skills/chinese-style-guide/` (SKILL.md plus references, examples and a check_format.py script), 17 files.
**Category:** Chinese writing and typography standards
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

rightcapitalhq/chinese-style-guide is a single skill that encodes a company style guide for Chinese writing and typography, covering Chinese and Chinese-English mixed content. It applies formatting and typographical corrections without altering the author's intended expression.

It installs as an AI assistant plugin for Claude Code, Gemini and Codex, and ships a `check_format.py` script for programmatic checks.

## Installation

Install as a Claude Code plugin, or for Gemini and Codex:

```text
/plugin marketplace add https://github.com/RightCapitalHQ/chinese-style-guide.git
/plugin install chinese-style-guide@rightcapital-chinese-style-guide
```

```bash
# Gemini
skills install https://github.com/RightCapitalHQ/chinese-style-guide

# Codex
skill-installer install https://github.com/RightCapitalHQ/chinese-style-guide/tree/main/.claude/skills/chinese-style-guide
```

The README and INSTALLATION.md carry no `npx skills add` line; `npx skills add rightcapitalhq/chinese-style-guide` is the skills.sh listing command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chinese-style-guide | 300 | Applies the Chinese Style Guide's formatting and typography corrections without altering the author's meaning. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Chinese text has precise, machine-checkable rules that general models routinely get wrong: a space between Han characters and Latin words or Arabic digits, full-width punctuation, thousand-separator commas in numbers, and the correct date and phone-number grouping. This skill turns those conventions into a reference the agent can follow and correct against.

Because the skill only touches formatting and typography, not expression, it is safe to apply to formal documents, emails and articles where the author's wording must be preserved. That split between layout and intent is what makes it useful as an always-on editing pass rather than a one-off rewrite.

The bundled `check_format.py` script means the same rules can run in CI or a pre-commit hook, so a Hermes agent can verify its own output instead of relying on a human to catch spacing and punctuation drift.

## Usage

| You say | What happens |
|---|---|
| "Check this Chinese doc's formatting" | Loads chinese-style-guide and corrects spacing, punctuation and typography without changing meaning. |
| "Format a mixed Chinese-English article" | Applies the mixed-content rules for spacing, punctuation and brand names. |
| "Fix my email before sending" | Applies the punctuation and number rules to formal Chinese text. |
| "Run a programmatic format check" | Runs scripts/check_format.py to flag style violations. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rightcapitalhq/chinese-style-guide/main/.claude/skills/chinese-style-guide/SKILL.md | head -8
```

After installing, read the SKILL.md frontmatter for the trigger wording and review the references/quick-reference.md for the rule summary.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chinese-style-guide | Pass | Pass | Pass |

The single listing sampled passes all three scanners (Gen Agent Trust Hub, Socket and Snyk all Pass), with no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-27: 300 combined installs across 1 indexed listing; 124 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- A single skill and a single sampled verdict, so coverage here reflects that one listing only.
- The README points to INSTALLATION.md for install steps; the commands vary by assistant (Claude Code, Gemini, Codex).
- The check_format.py script and the full style guide live under `.claude/skills/`, so direct use outside a plugin install requires that path.

## Related

- [Technical Writing - Chinese Internal Doc Style Setup](/hermes/skills/catalog/luoling8192-technical-writing-setup)
- [Sumeru Writing - Chinese Web Novel Skills Setup](/hermes/skills/catalog/xindoo-sumeru-setup)
- [Chinese Novelist - AI Fiction Writing Skill Setup](/hermes/skills/catalog/zh30-chinese-novelist-skill-setup)
- [Novel Writer Skills - Chinese Fiction Writing Suite Setup](/hermes/skills/catalog/novel-writer-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as a Claude Code plugin so the guide is referenced automatically while writing Chinese documents.
- Use check_format.py in CI for programmatic style checks rather than manual review.
- Ask "check my formatting" instead of naming the skill, so the agent loads it from the trigger list.
- The guide's corrections are layout-only, so it is safe on text whose wording must not change.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
