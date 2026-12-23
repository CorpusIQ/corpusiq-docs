---
title: "Better Writing - Human Prose Agent Skill Setup"
description: "forjd/better-writing: 0.8K combined installs across 1 indexed listing; an agent skill for prose that sounds clear, specific and human."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/forjd-better-writing-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "prose", "de-ai editing"]
---

# Better Writing - Setup Guide

**Source:** [forjd/better-writing](https://www.skills.sh/forjd/better-writing) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 68 stars, MIT license, `main` branch, last pushed 2026-12-10, skill under `skills/better-writing/SKILL.md` with references and an agents/ metadata file, 124 files.
**Category:** Writing / prose quality (de-AI editing, voice, clarity)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

better-writing is an agent skill for rewriting, drafting and reviewing prose so it is clear, specific and human. Where most de-slop skills delete AI tells and converge on one generic casual register, this one adds voice calibration from a user-provided writing sample, per-genre dials, and a factual guardrail that forbids inventing numbers, anecdotes or named experts.

The skill ships with a 20-plus fixture evaluation harness and a dated pattern catalogue, and it explicitly declines to beat AI detectors. The README notes the skill is no longer maintained and recommends the author's successor project, Blue Pencil.

## Installation

```bash
npx skills add forjd/better-writing
```

Or with bunx, or from the full GitHub URL: `bunx skills add forjd/better-writing`, `npx skills add https://github.com/forjd/better-writing`. The repo is also a Claude Code plugin marketplace:

```text
/plugin marketplace add forjd/better-writing
/plugin install better-writing@forjd
```

Use one method, not both, or Claude Code loads the skill twice. For other runtimes, copy the `skills/better-writing/` folder into your agent skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| better-writing | 753 | Rewrite, draft and review prose so it is clear, specific and human, with voice calibration, anti-slop audits and preflight checks. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agent-written prose tends to converge on the same tells, and most fixes flatten the writer into a house style. This skill attacks the real problem: it removes slop while preserving a specific voice, and it refuses to add invented specifics to make a sentence sound concrete. The preflight preservation check is the part that matters most for trust, since it turns missing facts into placeholders instead of fabrications. The evaluation harness is a bonus: a repo that tests its own pattern list against a pre-AI human corpus is a rare example of a writing skill that can be measured rather than asserted.

## Usage

| You say | What happens |
|---|---|
| "Humanise this draft without making it casual" | Rewrites the text to sound human while keeping genre and legal caveats intact. |
| "Review this landing-page copy for AI writing" | Audits for AI tells and returns a sharper version. |
| "Use my writing sample as the voice reference" | Calibrates the edit to the user's own voice instead of a house style. |
| "De-slop this launch email" | Removes filler and hedging while preserving every fact, using placeholders for anything missing. |
| "Light edit this UI label" | Applies a minimal spelling, grammar or wording fix without a full rewrite pass. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/forjd/better-writing/main/skills/better-writing/SKILL.md | head -20
```

After installing, confirm the folder contains SKILL.md with `name: better-writing` in its frontmatter and that `references/` sits next to it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| better-writing | Pass | Pass | Warn |

The single sampled skill carries one Snyk Warn and passes the other two scanners. The skill is prompt-and-reference files with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 753 combined installs across 1 indexed listing; 68 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- The README states Better Writing is no longer maintained and recommends the successor project Blue Pencil.
- Beating AI detectors is explicitly a non-goal; the skill will not lower detector scores and no edit can guarantee one.
- The full skill loads about 9,500 words of references on every rewrite, which is context-heavy for a single writing task.

## Related

- [Proseify - Anti-Prose-Slop Book Writing Setup](/hermes/skills/catalog/proseify-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Agent-XLSX - Excel CLI for Agents Setup](/hermes/skills/catalog/apetta-agent-xlsx-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give the skill a writing sample; the sample is the style source of truth and beats blanket rules.
- Ask for light edits, not full rewrites, when only a label, button or tooltip needs a wording fix.
- Treat missing facts honestly: the skill uses placeholders or questions instead of inventing numbers.
- Use one install method only; mixing the skills.sh CLI and the Claude Code plugin loads the skill twice.
- Watch the successor project Blue Pencil, which the author now maintains instead.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
