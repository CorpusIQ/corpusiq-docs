---
title: "Bazi Mingli Skills - Four Pillars of Destiny Setup"
description: "wolke/bazi-mingli: 1.7K combined installs across 1 listing; a Bazi (Four Pillars of Destiny) birth-chart and Chinese astrology skill for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wolke-bazi-mingli-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "chinese astrology", "bazi", "four pillars", "divination"]
---

# Bazi Mingli Skills - Setup Guide

**Source:** [wolke/bazi-mingli](https://www.skills.sh/wolke/bazi-mingli) via skills.sh - 1.7K combined installs across 1 indexed listing; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 71 stars, NOASSERTION license, `main` branch, last pushed 2026-01-23, skill at the repo root (`SKILL.md` with a `references/` folder and a Python calculator), 16 files.
**Category:** Chinese metaphysics and astrology (Bazi / Four Pillars of Destiny birth-chart analysis)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

wolke/bazi-mingli is a single-skill repo for Bazi (Four Pillars of Destiny), a traditional Chinese system of birth-chart analysis. Given a birth year, month, day and hour, the skill computes four pairs of heavenly stems and earthly branches, then interprets them across the Five Elements, Ten Gods, day-master strength and luck cycles. It ships as an AI skill with a set of Chinese-language reference texts and a deterministic Python calculator (`scripts/bazi_calc.py`).

The repo README is written in Chinese and the skill description triggers on both Chinese and English keywords (Bazi, Four Pillars, birth chart, Chinese astrology). An ETHICS.md sets guardrails: neutral and balanced readings, non-absolute language, no analyzing other people's charts without consent, and signposting to professional help when a user is vulnerable.

## Installation

```bash
npx skills add wolke/bazi-mingli
```

This is the skills.sh listing command; the README carries no `npx skills add` line. The README's own install is a manual clone into a skills directory:

```bash
git clone https://github.com/wolke/bazi-mingli.git ~/.claude/skills/bazi-mingli
```

The bundled calculator charts a birth date, or the current time when run with no arguments:

```bash
python scripts/bazi_calc.py
```

The calculator also accepts a birth date and a gender marker; the README (in Chinese) shows the full argument order.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bazi-mingli | 1,690 | Compute and interpret a Bazi (Four Pillars of Destiny) birth chart from a birth date and time, covering the Four Pillars, Five Elements, Ten Gods, day-master strength and luck cycles. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Bazi Mingli is a small, focused example of a niche knowledge skill: one skill, a set of reference texts and a deterministic calculator, with no external API. For Hermes builders it is a clean template for packaging a domain-specific interpretation workflow, where the heavy lifting is a Python script and the skill teaches the agent how to read the output. The calculator keeps the numerics deterministic, so the same birth date always produces the same chart regardless of which model is attached, which is exactly how you make an agent's output reproducible. The bundled ETHICS.md is worth copying as a pattern: it constrains tone, consent and scope for a use case where a model can easily over-claim.

## Usage

| You say | What happens |
|---|---|
| "Chart my Bazi for 15 August 1990 at 2pm" | Runs the calculator for that birth date and returns the Four Pillars with an interpretation. |
| "What are my Five Elements?" | Analyzes the distribution of the Five Elements across the chart. |
| "What do my luck cycles look like?" | Computes the major luck periods and annual cycles for the chart. |
| "Is my day master strong or weak?" | Judges day-master strength, which anchors the rest of the reading. |
| "What is my career outlook?" | Applies the career and wealth reference text to the chart. |
| "Read my chart but keep it neutral" | Follows the ETHICS.md rules: balanced language and non-absolute wording. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/wolke/bazi-mingli/main/SKILL.md | head -8
```

After installing, confirm the skill directory contains SKILL.md, the `references/` folder and the `scripts/bazi_calc.py` calculator.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bazi-mingli | Pass | Pass | Fail |

The single sampled skill passes the Gen Agent Trust Hub and Socket scanners; the one Fail lands in Snyk. There is one indexed listing and it was sampled, so no unsampled listings remain to re-check.

## Limitations

- Snapshot data, verified 2026-12-25: 1,690 combined installs across 1 indexed listing; 71 GitHub stars; NOASSERTION; last pushed 2026-01-23. Counts drift over time.
- GitHub reports the license as NOASSERTION, but the repo ships a LICENSE file under CC BY-NC-SA 4.0 (non-commercial, share-alike); treat the skill and its reference texts accordingly.
- The reference texts and README are written in Chinese; the skill triggers on both Chinese and English keywords, but the interpretation content is Chinese-language.
- The repo has not been pushed since 2026-01-23, so treat it as maintenance-mode community code.
- Readings are for reference and entertainment; the bundled ETHICS.md directs away from replacing professional advice.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [AI Skill - Chinese Skill Discovery and Management Setup](/hermes/skills/catalog/1-skill-ai-skill-setup)
- [Sumeru Writing - Chinese Web Novel Skills Setup](/hermes/skills/catalog/xindoo-sumeru-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the calculator in the loop: it makes the chart deterministic, so the same birth date always yields the same pillars.
- Let ETHICS.md drive the tone; a model reading a chart will happily over-claim without it.
- Ask for a birth date before charting, and decline to analyze a third party without their consent.
- The references are Chinese-language; if your agent is English-only, expect to translate the interpretation layer.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
