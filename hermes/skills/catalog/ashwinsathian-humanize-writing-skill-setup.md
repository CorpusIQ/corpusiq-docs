---
title: "Humanizing Writing Skill - Human Prose for Claude Setup"
description: "ashwinsathian/humanize-writing-skill: 0.1K combined installs across 1 listing; makes Claude's prose read as written by a person."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ashwinsathian-humanize-writing-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "humanize", "prose"]
---

# Humanizing Writing Skill - Setup Guide

**Source:** [ashwinsathian/humanize-writing-skill](https://www.skills.sh/ashwinsathian/humanize-writing-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-12-29, skill at `skills/humanizing-writing/SKILL.md` with benchmarks and reference files, 1,922 files.
**Category:** Writing style and prose humanization
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

ashwinsathian/humanize-writing-skill guides how Claude writes prose (docs, reports, emails, posts, PR descriptions) so it does not read as machine-written. It applies while Claude is writing and when asked to humanize a draft. It does not change AI-detector scores.

It is a standard SKILL.md, so Codex and Gemini CLI load it too, but every test of what it does ran on Claude. The rules cover claims, sentence shape and endings, drawn from 2026 research and tested blind on Haiku, Sonnet and Opus.

## Installation

Install with the skills CLI, or as a Claude Code plugin:

```bash
npx skills add AshwinSathian/humanize-writing-skill
```

```bash
/plugin marketplace add AshwinSathian/humanize-writing-skill
/plugin install humanizing-writing@humanize-writing-skill
```

Neither route needs an account or a review. For claude.ai without a terminal, upload a ZIP of the skill through the Customize > Skills flow.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| humanizing-writing | 100 | Drafts prose that reads as written by a person, applying rules on claims, sentence shape and endings while writing. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Machine-written prose fails in predictable, fixable ways: stock phrases, uniform sentence shapes, and endings that over-explain. This skill encodes those tells as rules a writer applies while drafting, which is cheaper than a separate humanize pass after the fact.

The boundary rules matter as much as the style rules: the skill applies to prose of a paragraph or more for a human reader, stays out of short chat replies, and explicitly does not proofread a person's own writing or evade AI detectors. That scoping keeps it from mangling casual output.

For Hermes agents producing docs, release notes and reports, it is a small, auditable addition: a single SKILL.md whose behavior was tested blind across three Claude model sizes, with evidence grades for what is known about GPT and Gemini habits.

## Usage

| You say | What happens |
|---|---|
| "Draft a reply to this email" | Applies the humanizing rules while writing so the prose does not read as machine-written. |
| "Humanize this draft" | Rewrites the draft, fixing only what you asked and leaving your phrasing alone. |
| "Write in my voice" | Uses two or three pasted samples so your habits win over the rules. |
| "Make this less AI-sounding" | Removes stock phrases and applies grounded claims and natural endings. |
| "Switch it off for this one request" | Skips the skill for a single reply. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AshwinSathian/humanize-writing-skill/main/skills/humanizing-writing/SKILL.md | head -8
```

After installing, start a new chat and ask it to use the skill; confirm the steps list reading humanizing-writing.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| humanizing-writing | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners. The Warn cell is Snyk.

## Limitations

- Snapshot data, verified 2027-01-01: 100 combined installs across 1 indexed listing; 3 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- The skill does not change AI-detector scores and does not check facts; read what a draft says about your team or numbers before sending.
- Every blind test used Claude writers and Claude judges; the rules are not verified to change GPT or Gemini output.
- The repository is large (1,922 files) but the skill itself is one folder; benchmarks and reference files make up most of the tree.
- It is a single listing at 100 installs, so it is early and lightly adopted.

## Related

- [Humanize Writing Skill - AI Pattern Removal Setup](/hermes/skills/catalog/shir-danishyar-humanize-setup)
- [Humanizer - Anti-AI-Slop Text Humanizer Setup Guide](/hermes/skills/catalog/humanizer-setup)
- [Ultimate Humanizer - Anti-AI-Slop Skill Setup Guide](/hermes/skills/catalog/ultimate-humanizer-setup)
- [HumanizerAI - AI Detection and Humanization Skills Setup](/hermes/skills/catalog/humanizerai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask the way you always do; the skill stays out of short chat replies where it has nothing to act on.
- Paste two or three samples of your own writing so your voice wins over the rules.
- Switch it off per request by saying so, or everywhere by turning off its switch in Customize > Skills.
- For claude.ai, use the site's own ZIP, not GitHub's green Download ZIP button, or the upload fails on the folder name.
- Read the draft before sending; the skill does not check facts or numbers.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
