---
title: "Zi Wei Dou Shu - Purple Star Astrology Skill"
description: "wolke/ziwei-doushu: 0.6K combined installs across 1 listing; Zi Wei Dou Shu (Purple Star Astrology) chart casting and reading for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wolke-ziwei-doushu-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "zi wei dou shu", "astrology", "divination"]
---

# Zi Wei Dou Shu - Setup Guide

**Source:** [wolke/ziwei-doushu](https://www.skills.sh/wolke/ziwei-doushu) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 26 stars, NOASSERTION license (GitHub metadata), `main` branch, last pushed 2026-01-23, one skill at the repo root (SKILL.md with references/ and scripts/), 17 files.
**Category:** Traditional Chinese astrology (Zi Wei Dou Shu / Purple Star Astrology chart casting and reading)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

wolke/ziwei-doushu is a single skill that teaches an agent to cast and read Zi Wei Dou Shu (Purple Star Astrology) birth charts. The skill lays out the twelve palaces, the fourteen main stars, auxiliary and malefic stars, and the four transformations, then walks a step-by-step reading process from the ming gong (self palace) through major-limit and annual cycles.

The skill ships eleven reference files covering the palaces, main stars, auxiliary and malefic stars, transformations, chart patterns, major limits and annual cycles, plus marriage, career and wealth, and health readings, and a `ziwei_calc.py` chart calculation script. An ETHICS.md file sets boundaries: neutral presentation, reference-only status, no death prediction and no reading of a third party's chart without consent.

## Installation

`npx skills add wolke/ziwei-doushu` is the skills.sh listing command; the README carries no skills CLI line (it documents a manual git clone into the Claude Code skills directory instead):

```bash
npx skills add wolke/ziwei-doushu
```

For a manual install, the README describes cloning the repo into the Claude Code skills directory (`~/.claude/skills/ziwei-doushu`), after which the skill activates on keywords such as ziwei, dou shu or birth chart.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ziwei-doushu | 584 | Cast and read Purple Star Astrology birth charts: twelve palaces, fourteen main stars, four transformations and major-limit and annual cycles, plus marriage, career, wealth and health readings. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Divination and chart reading are a real request class for personal assistants, and the failure modes are predictable: a model invents star positions it cannot compute, or it reads a third party's chart without consent. This skill gives a Hermes agent the structure to ask for full birth information first, run an actual chart calculation script, and stay inside explicit ethics boundaries.

The reference files mean the agent answers from a fixed corpus rather than from memory, and the reading process (self palace first, then major limits, then the focused question) produces a consistent answer shape. The ethics file is the most reusable part for any agent that handles fortune-telling requests.

## Usage

| You say | What happens |
|---|---|
| "Cast my birth chart" | The skill asks for birth date, time, sex and place, then runs the chart. |
| "Read my career palace" | The skill reads the shiye (career) reference against the chart. |
| "What does my marriage look like?" | The skill reads the hunyin (marriage) reference for the chart. |
| "Forecast my year" | The skill computes the annual cycle for the current year. |
| "What is my self palace?" | The skill analyzes the ming gong and its main stars. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wolke/ziwei-doushu/main/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and note that the skill activates on the keywords ziwei, dou shu and birth chart.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ziwei-doushu | Pass | Pass | Pass |

The single sampled listing passes all three scanners (3 Pass, 0 Warn, 0 Fail), so no security findings are recorded for this skill as sampled.

## Limitations

- Snapshot data, verified 2026-12-25: 584 combined installs across 1 indexed listing; 26 GitHub stars; NOASSERTION; last pushed 2026-01-23. Counts drift over time.
- GitHub metadata reports NOASSERTION, but the LICENSE file states CC BY-NC-SA 4.0 (non-commercial); treat it as non-commercial and re-verify before any commercial use.
- The skill and its references are written in Traditional Chinese; the descriptions here are English summaries.
- The chart depends heavily on the exact birth hour; an uncertain hour changes the whole reading.
- This is a single skill, not a suite; the last push predates the snapshot by several months.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [AI Skill - Chinese Skill Discovery and Management Setup](/hermes/skills/catalog/1-skill-ai-skill-setup)
- [Superpowers ZH - Chinese AI Coding Skills Setup](/hermes/skills/catalog/jnmetacode-superpowers-zh-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the full birth information up front; the exact hour changes the chart, so flag uncertainty.
- Read ETHICS.md before the first use and route requests for a third party's chart back to consent.
- Keep the response neutral and probabilistic; the skill's ethics file bans absolute predictions.
- Use the references for domain detail rather than generating star meanings from memory.
- Treat the CC BY-NC-SA license as non-commercial until you confirm your use case.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
