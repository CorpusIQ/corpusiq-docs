---
title: "Vedic Astro Skills - Jyotish Analysis Skill Suite Setup"
description: "cnwu16/vedic-astro-skills: 0.9K combined installs across 8 listings; Jyotish skills that cast charts and run natal, career, love and horary analysis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cnwu16-vedic-astro-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "vedic astrology", "jyotish", "chart analysis"]
---

# Vedic Astro Skills - Setup Guide

**Source:** [cnwu16/vedic-astro-skills](https://www.skills.sh/cnwu16/vedic-astro-skills) via skills.sh - 0.9K combined installs across 8 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 1,085 stars, AGPL-3.0 license, `main` branch, last pushed 2026-12-05, eight `vedic-*` skills under `skills/` (mirrored in `claude-code/skills/` and `codex/skills/`), 303 files.
**Category:** Vedic astrology / Jyotish analysis (chart casting, natal, career, love, rectification, synastry, Prashna)
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 20 Pass, 0 Warn, 4 Fail.

The cnwu16/vedic-astro-skills repository is a Vedic/Jyotish astrology analysis toolkit. Eight specialized skills cast a natal chart from birth details and carry it through data validation, full natal analysis, career, relationships, birth-time rectification, two-person synastry and a question-time Prashna chart. All eight share one `structured_data.md` contract so the analysis modules reuse a single verified chart.

The suite ships in three near-identical layouts: `skills/` (the source of truth), `claude-code/skills/` and `codex/skills/` (which adds an `agents/openai.yaml` per skill). It supports Chinese, English and Japanese conversations and reports; the code is AGPL-3.0, and the instruction files carry a separate commercial-use notice.

## Installation

The README installs via git clone plus a sync script; it carries no `npx skills add` line. The skills.sh listing command is `npx skills add cnwu16/vedic-astro-skills`:

```bash
git clone https://github.com/CNWU16/vedic-astro-skills.git
python vedic-astro-skills/skill_sync.py install
```

The script installs all eight skills into `~/.claude/skills/` and `~/.gemini/config/skills/` and runs no git operations. Manual copies for Codex and Claude Code:

```bash
cp -r vedic-astro-skills/codex/skills/vedic-* ~/.codex/skills/
cp -r vedic-astro-skills/claude-code/skills/vedic-* ~/.claude/skills/
```

The calculator needs Python 3.8 to 3.13; run the environment diagnostic first:

```bash
python3 vedic-astro-skills/skills/vedic-calculator/scripts/check_env.py
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vedic-core | 149 | Standard full natal analysis: planet audit, house diagnostics, ten life areas and Q&A. |
| vedic-reader | 138 | Import and validate chart data from PDFs, screenshots, text or software exports. |
| vedic-love | 125 | Relationship patterns, emotional needs, partnership capacity and timing windows. |
| vedic-calculator | 124 | Cast a full natal chart from birth date, time and place into structured_data.md. |
| vedic-career | 121 | Career direction, strengths, role fit and Dasha timing from a verified chart. |
| vedic-rectifier | 118 | Rectify an uncertain birth time from life events, traits and Dasha timelines. |
| vedic-synastry | 85 | Compare two charts for compatibility across romantic, business and family frames. |
| vedic-prashna | 75 | Cast and judge a question-time horary chart for one concrete question. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Vedic astrology output is only as good as the chart underneath it, and hand-waving the calculation step is the classic failure mode. This suite makes the chart the explicit contract: `vedic-calculator` produces a canonical `structured_data.md`, `vedic-reader` runs a 16-point validation pass, and every downstream module reads that same file, so a Hermes agent never mixes a half-checked chart into an analysis.

The modular split matters for token economy. A full natal reading, a career profile and a love reading share one chart but are separate skills, so an agent loads only the module the task needs instead of one giant prompt. The Prashna skill stays fully isolated with its own question-time chart and rule ledger, so a horary question does not contaminate natal analysis.

For builders, the fail-fast design is the notable engineering choice: if a dependency is missing or a validation fails, the calculator stops and reports a fix path rather than emitting a plausible-looking wrong chart. That is a discipline worth mirroring in any agent pipeline that computes before it reasons.

## Usage

| You say | What happens |
|---|---|
| "Cast my chart and run full analysis" | vedic-calculator casts the chart, vedic-reader validates it, then vedic-core runs the natal audit. |
| "Read this JHora PDF chart" | vedic-reader extracts and cross-validates the PDF against a computed chart. |
| "Analyze my career direction" | vedic-career scans role fit, strengths and Dasha timing from the verified chart. |
| "When might a relationship begin?" | vedic-love reads relationship patterns and timing windows. |
| "My birth time may be wrong" | vedic-rectifier scans candidate times against life events and structural evidence. |
| "Compare our two charts" | vedic-synastry runs a neutral sweep, then the chosen relationship frame. |
| "Will this application get approved?" | vedic-prashna casts a question-time chart and judges the specific matter. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cnwu16/vedic-astro-skills/main/skills/vedic-calculator/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cnwu16/vedic-astro-skills/main/skills/vedic-core/SKILL.md | head -8
```

After installing, run the calculator's environment diagnostic and confirm all eight `vedic-*` folders are present in the target skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vedic-core | Pass | Pass | Fail |
| vedic-reader | Pass | Pass | Pass |
| vedic-love | Pass | Pass | Pass |
| vedic-calculator | Pass | Fail | Fail |
| vedic-career | Pass | Pass | Pass |
| vedic-rectifier | Pass | Pass | Pass |
| vedic-synastry | Pass | Pass | Pass |
| vedic-prashna | Pass | Pass | Fail |

The sample covers all 8 indexed listings, with 20 Pass, 0 Warn and 4 Fail across the three scanners. The four Fail cells land in vedic-core and vedic-prashna (Snyk) and vedic-calculator (Socket and Snyk). The calculator also bundles a C extension (pysweph) plus ephemeris files, so review it before running.

## Limitations

- Snapshot data, verified 2026-12-25: 935 combined installs across 8 indexed listings; 1,085 GitHub stars; AGPL-3.0; last pushed 2026-12-05. Counts drift over time.
- The instruction files (SKILL.md, prompts, resources) carry a separate commercial-use notice on top of the AGPL-3.0 code license: personal non-commercial use is fine, but paid third-party services need written authorization.
- The calculator depends on pysweph, a C extension with no Python 3.14 wheels yet, so Python is limited to 3.8 to 3.13.
- Vedic astrology output is for cultural study and personal exploration; it cannot replace medical, legal or financial judgment.
- Four Fail verdicts sit in the security sample, concentrated in the calculator and two analysis skills.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [Agent Stuff - Agent Skill Toolkit for Builders](/hermes/skills/catalog/agent-stuff-setup)
- [AI Skill - Chinese Skill Discovery and Management Setup](/hermes/skills/catalog/1-skill-ai-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install all eight skills; the modules share one `structured_data.md` and call each other by name.
- Run `setup_env.py` rather than a raw pip install so ephemeris files and install order are handled correctly.
- Keep `skills/` as the source of truth; the `claude-code/` and `codex/` trees must stay file-for-file identical to it.
- Route birth details through vedic-calculator when no chart file exists; PDFs and screenshots are optional imports, not prerequisites.
- Prefer the calculator's `dasha_query.py` for progressive timeline reads instead of loading all 729 PD rows at once.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
