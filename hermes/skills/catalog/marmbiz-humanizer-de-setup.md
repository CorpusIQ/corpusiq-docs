---
title: "Humanizer DE - German AI Text Humanizer Setup"
description: "marmbiz/humanizer-de: 0.4K combined installs across 2 listings; a German AI-text humanizer for Claude Code and Codex that strips AI phrasing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marmbiz-humanizer-de-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "german", "humanizer", "writing"]
---

# Humanizer DE - Setup Guide

**Source:** [marmbiz/humanizer-de](https://www.skills.sh/marmbiz/humanizer-de) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 257 stars, `main` branch, last pushed 2026-12-03, license NOASSERTION in GitHub metadata but MIT (code) plus CC BY-SA 4.0 (pattern catalog) per NOTICE, one skill at `skills/humanizer-de/SKILL.md`, 186 files.
**Category:** German AI-text humanizer and style editor
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

marmbiz/humanizer-de is a German-language AI-text humanizer for Claude Code, Codex and claude.ai, built by Martin Moeller. It is an edit pass for existing German text, not a text generator: it removes typical AI phrasing and hollow importance claims, varies sentence rhythm, and preserves facts, numbers, names, quotes and the author's voice. A catalog of 72 German AI patterns backs the checks; 19 of them are measured deterministically by local scripts, and the rest are judged by the model in context.

The skill protects existing statements rather than glamming them up, and it reports a null-edit when a full pass finds nothing worth changing. It is explicitly not a detector-bypass tool and makes no claim about authorship scores. It began in early 2026 as a fork of blader/humanizer and was developed further for German text.

## Installation

skills.sh lists `npx skills add marmbiz/humanizer-de`; the README carries no skills CLI command and installs through the Codex or Claude Code plugin marketplace instead.

```bash
# Codex (recommended in the README)
codex plugin marketplace add marmbiz/humanizer-de

# Claude Code, in a running session
/plugin marketplace add https://github.com/marmbiz/humanizer-de.git
/plugin install humanizer-de@humanizer-de
/reload-plugins
```

Or upload humanizer-de.zip from the latest release through claude.ai: Settings, then Capabilities, then Customize, then Skills, then Add, then Upload a skill. The README warns not to auto-install Python, spaCy, Hunspell, LanguageTool or Java; install them separately only with explicit consent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| humanizer-de | 372 | Edit German AI-drafted text: strip AI phrasing, preserve facts and voice, and check 72 German patterns. |
| Humanizer (Deutsch) | 6 | Localized skills.sh listing name for the same humanizer-de skill. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

German AI-drafted text has a recognizable register: mechanical connectors like "Darueber hinaus", importance fluff like "von entscheidender Bedeutung", and hollow abstraction. A Hermes agent that drafts German copy or docs can pass its output through this skill and get a quieter, more natural edit that keeps the underlying claims intact.

The design is worth borrowing even outside German: it splits deterministic measurement (rhythm, register, factual anchors) from contextual model judgment, and it refuses to edit when nothing is wrong. That prevents the over-editing that degrades good prose, and it keeps facts, quotes and code untouched by default.

The local scripts also make the edit reproducible: `scripts/humanizer_audit.py` measures a file offline, so a builder can audit text without sending it to a model first.

## Usage

| You say | What happens |
|---|---|
| "Humanisiere diesen Text im Modus Sachlich" | The skill edits only the flagged passages and reports mode and remaining risks. |
| "Entferne KI-Muster und bewahre die Aussagen" | It strips AI phrasing while keeping facts, numbers and quotes unchanged. |
| "Here is a sample of my writing style" | It builds a voice profile and edits against it. |
| "Gib mir anschliessend den vollstaendigen Text" | It returns the full revised text instead of only before/after pairs. |
| "Measure this file locally" | scripts/humanizer_audit.py reports rhythm, register and findings without a model. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/marmbiz/humanizer-de/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/marmbiz/humanizer-de/main/skills/humanizer-de/SKILL.md | head -8
```

After installing, in a new or reloaded session the answer should begin with "Less machine. More voice." and name the chosen mode.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| humanizer-de | Pass | Pass | Warn |
| Humanizer (Deutsch) | not parsed | not parsed | not parsed |

The sample covers both indexed listings. humanizer-de returns 2 Pass and 1 Warn (Snyk); the second listing, Humanizer (Deutsch), returns not parsed across all three scanners because it is the localized name of the same skill. Treat the single Warn as advisory and re-check the skills.sh page before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 378 combined installs across 2 indexed listings; 257 GitHub stars; MIT plus CC BY-SA 4.0 (per NOTICE; GitHub reports NOASSERTION); last pushed 2026-12-03. Counts drift over time.
- German-only; the pattern catalog and calibration are built for German text, and some thresholds are calibrated against 20 verified German human texts.
- Judgment, legal, technical-documentation, plain-language and literary texts are not covered by the calibration, so the skill holds back on them.
- The skill is not a detector-bypass tool and makes no guarantee about provenance scores; measurement values describe text features, not the actual author.
- Local scripts need Python 3.10 or newer; optional spaCy, Hunspell and LanguageTool add analysis but are not required.

## Related

- [LOGIN Claude Skills - German Marketing and Writing Suite](/hermes/skills/catalog/login-tb-claude-skills-setup)
- [Humanizer - Anti-AI-Slop Text Humanizer Setup Guide](/hermes/skills/catalog/humanizer-setup)
- [Ultimate Humanizer - Anti-AI-Slop Skill Setup Guide](/hermes/skills/catalog/ultimate-humanizer-setup)
- [Humanizer RU - De-AI Writing Skill Setup](/hermes/skills/catalog/thevseprod-humanizer-ru-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Name the audience, context and tone before pasting text; the skill reads them to pick register and edit depth.
- Work in at most two rounds and stop once further changes only smooth rather than clarify.
- Ask for the full revised text explicitly if you want it; the default is before/after pairs plus a short audit.
- For a file, pass it directly and the skill edits it in place and summarizes the changes; a clean file returns a null-edit.
- Use the local scripts (humanizer_audit.py, make doctor) to measure text offline before deciding whether a model pass is worth it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
