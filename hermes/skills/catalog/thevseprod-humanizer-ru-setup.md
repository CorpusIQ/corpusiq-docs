---
title: "Humanizer RU - De-AI Writing Skill Setup"
description: "thevseprod/humanizer-ru: 0.1K combined installs across 1 listing; rule-based de-AI writing skill that strips AI tells from Russian and English text."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thevseprod-humanizer-ru-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "humanizer", "russian", "de-ai"]
---

# Humanizer RU - Setup Guide

**Source:** [thevseprod/humanizer-ru](https://www.skills.sh/thevseprod/humanizer-ru) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 62 stars, MIT license, `main` branch, last pushed 2026-10-19, `SKILL.md` at the repo root plus `humanizer.ru.md` and `humanizer.en.md` rule files, `commands/` and a `.claude-plugin/` folder, 12 files.
**Category:** Writing and content (AI text humanization)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

humanizer-ru makes neural-network text read as if a person wrote it. Built for Russian first, with an English rule set inside, it hunts the specific tells that give away a Russian-language LLM: the long em dash, officialese, marketing filler and ChatGPT cliches. It does not swap synonyms for the sake of it; it rewrites machine patterns and then runs a second pass that checks nothing still smells like a bot, no fact went missing, and the text did not lose the author's voice.

There is no code to run: it is a markdown rule file you paste into any LLM, plus a skill that installs into Claude Code, Cursor, Codex and other agents with one command. It also knows what to leave alone, treating a repeated term, a long sentence and the author's asides as human writing rather than machine tells, and returns text untouched when there is nothing to clean.

## Installation

Install the skill globally for all projects, or into every agent at once:

```bash
npx skills add thevseprod/humanizer-ru -g
```

Without `-g` the skill lands in the current folder only; add `--agent '*'` to install into every agent at once, and run `npx skills update humanizer-ru` to update later. As a Claude Code plugin:

```bash
/plugin marketplace add thevseprod/humanizer-ru
/plugin install humanizer-ru@humanizer-ru
```

The plugin ships two commands: `/humanizer-ru:humanize` cleans a text or file, and `/humanizer-ru:audit` checks only without changing anything. To use it with no install at all, open `humanizer.ru.md` (or `humanizer.en.md`) in the repo, copy the rules, and paste them as the first message to any chat model, then send the text to humanize as the second message.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| humanizer-ru | 117 | Strip AI tells such as em dashes, filler and buzzwords from Russian and English text without changing the facts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most humanizer tools are English-only and miss what gives away a Russian-language LLM, which is exactly the gap this skill fills. For a Hermes agent writing or editing Russian copy, that means the most common machine tells, the long em dash, officialese and stock phrases, actually get caught instead of surviving the cleanup.

The second-pass design is the part worth copying into any agent writing workflow: after rewriting, it rechecks three things, that nothing still smells like a bot, that no fact went missing, and that the author's voice survived. A de-AI pass that silently drops a number or a claim is worse than no pass at all, and this skill treats fact preservation as a hard constraint.

It is also honest about scope: it does not try to fool AI detectors and does not claim to tell who wrote a text. It optimizes for a human reader who does not stumble, which is a cleaner target for builders than chasing detector scores that change every month.

## Usage

| You say | What happens |
|---|---|
| "Humanize this Russian text" | Rewrites the machine tells while keeping every fact, figure and personal detail. |
| "Strip the AI smell from my email" | Removes filler, officialese and the em-dash habit, leaving the message intact. |
| "Check but don't change anything" | Runs the audit mode and reports what still reads as machine text. |
| "Clean my commit and PR text" | Applies the rules to text the agent wrote for people before posting. |
| "Match my writing style" | Calibrates on 5-10 of your own samples and holds to your manner on every edit. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/thevseprod/humanizer-ru/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read the SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| humanizer-ru | Pass | Pass | Pass |

The single sampled skill carries Pass on all three scanners. The skill is a markdown rule file with no executable code, which keeps its attack surface minimal; the only bundled script, `build_single.py`, rebuilds `SKILL.md` from the two rule files.

## Limitations

- Snapshot data, verified 2026-12-27: 117 combined installs across 1 indexed listing; 62 GitHub stars; MIT; last pushed 2026-10-19. Counts drift over time.
- It optimizes for a human reader, not AI detectors, and does not tell who wrote a text; it is not a detector bypass.
- The rules are tuned for Russian first, with the English set secondary, so non-Russian languages may get less coverage.
- It is a rules file, not a model: it cleans the tells it knows and returns the text untouched when there is nothing to clean.
- Only one skill is indexed and sampled, so the security picture is a single Pass across all three scanners.

## Related

- [Ultimate Humanizer - Anti-AI-Slop Skill Setup Guide](/hermes/skills/catalog/ultimate-humanizer-setup)
- [HumanizerAI - AI Detection and Humanization Skills Setup](/hermes/skills/catalog/humanizerai-agent-skills-setup)
- [Sepia - De-AI Writing Skills for Any Agent](/hermes/skills/catalog/sepia-writing-skills-setup)
- [IM NOT AI - Korean AI Text Humanizer Setup](/hermes/skills/catalog/epoko77-ai-im-not-ai-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the no-install copy-paste path first: paste the rule file as the first message in any chat, then send the text to clean.
- Keep `-g` for a global install so the skill applies across projects instead of one folder.
- Calibrate on 5-10 of your own writing samples to hold the author's manner on every edit.
- Run the audit command when you only want a check and no rewrite, so nothing changes by surprise.
- Treat fact preservation as the pass condition: after any cleanup, verify numbers and claims survived.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
