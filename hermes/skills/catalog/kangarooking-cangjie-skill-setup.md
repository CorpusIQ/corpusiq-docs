---
title: "Cangjie Skill - Content Distillation Setup Guide"
description: "Setup guide for kangarooking/cangjie-skill: 2.5K combined installs across 22 indexed listings; distills books, videos, and podcasts into Agent Skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kangarooking-cangjie-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "content distillation", "knowledge extraction", "methodology"]
---

# Cangjie Skill - Setup Guide

**Source:** [kangarooking/cangjie-skill](https://www.skills.sh/kangarooking/cangjie-skill) via skills.sh - 2.5K combined installs across 22 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 13,739 stars, MIT license, `main` branch, last pushed 2026-10-02. The meta-skill definition sits at the repo root as `SKILL.md`; generated skill packs live under `books/<name>-skill/` and `dist/`, with `registry/` entry YAMLs and the RIA-TV++ pipeline documented in `methodology/`.

**Category:** Content distillation pipeline (books, long-form videos, podcasts into callable Agent Skills)

**Quality Tier:** 🟡 Yellow. 20 of 22 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

kangarooking/cangjie-skill is a Chinese-origin content distiller that turns high-value source material - books, long-form videos, podcasts, interviews, and courses - into executable Agent Skills. It runs the seven-stage RIA-TV++ pipeline (Adler whole-content analysis, parallel extraction, triple verification with a promotion gate, RIA++ capability construction, Zettelkasten linking, pressure testing, and deterministic compilation), delivering either a router-style single skill or a compact pack of promoted standalone skills.

The skills.sh index lists 22 skills from this repo, dominated by the naval-almanack distillation of Naval Ravikant's book into 18 standalone capability skills. The two top listings are the cangjie-skill meta-skill itself (1,909 installs) and the book2skill external reference (548); the remaining 20 listings range from 4 to 6 installs each.

## Installation

The repo ships a release archive rather than a package-manager install. Download the refreshed v2.5.0 ZIP, verify the SHA256 checksum, and extract the complete `cangjie-skill/` directory into your agent's skills location:

```bash
curl -fL "https://github.com/kangarooking/cangjie-skill/releases/download/v2.5.0/cangjie-skill-2.5.0.zip" -o cangjie-skill-2.5.0.zip
curl -fL "https://github.com/kangarooking/cangjie-skill/releases/download/v2.5.0/cangjie-skill-2.5.0.zip.sha256" -o cangjie-skill-2.5.0.zip.sha256
shasum -a 256 -c cangjie-skill-2.5.0.zip.sha256
unzip cangjie-skill-2.5.0.zip
```

For the DeepSeek Harness platform, install the adapter package from the release tarball:

```bash
mkdir -p ~/.dsh/packages
curl -fL "https://github.com/kangarooking/cangjie-skill/releases/download/v2.5.0/dsh-cangjie-skill-2.5.0.tgz" -o ~/.dsh/packages/dsh-cangjie-skill-2.5.0.tgz
curl -fL "https://github.com/kangarooking/cangjie-skill/releases/download/v2.5.0/dsh-cangjie-skill-2.5.0.tgz.sha256" -o ~/.dsh/packages/dsh-cangjie-skill-2.5.0.tgz.sha256
(cd ~/.dsh/packages && shasum -a 256 -c dsh-cangjie-skill-2.5.0.tgz.sha256)
dsh plugin --profile web add ~/.dsh/packages/dsh-cangjie-skill-2.5.0.tgz
dsh web
```

The pipeline scripts require Python 3.10+ and PyYAML (`python3 -m pip install pyyaml`); `python3 scripts/cangjie.py doctor` runs a self-check even when PyYAML is missing. After starting a new task, invoke the skill with:

```text
Use cangjie-skill to distill this book into a set of executable Agent Skills: <file path>
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cangjie-skill | 1,909 | Distill high-value content from books, long-form videos, and podcasts into executable Agent Skills via the RIA-TV++ pipeline. |
| book2skill | 548 | External reference for book-to-skill distillation: AI-Agent skills from Chanlun and The Classic of Tea. |
| reading-metaskill | 6 | Build a reading habit: read what you love, skip the finish-line obligation, prefer originals and classics, learn by teaching. |
| wealth-structure | 5 | Build wealth as assets that earn while you sleep, through responsibility, ownership, leverage, and avoiding ruin. |
| self-liberation | 5 | Untangle expectations from contracts; freedom is freedom from forced reactions. |
| naval-almanack | 5 | The Almanack of Naval Ravikant itself: the book, its chapters, and topics without a standalone skill. |
| screen-detox | 4 | Break phone and short-video addiction with a five-step habit-replacement detox. |
| rational-buddhism | 4 | Test every claim yourself, keep what works, discard the rest; keep unfalsifiable claims out of core truths. |
| productize-yourself | 4 | Find an irreplaceable position: specific knowledge times productize (leverage at scale). |
| principal-agent | 4 | See principal vs agent incentives; tie payoff tightly to value created. |
| peer-selection | 4 | Choose peers deliberately: behavior tracks your five closest contacts; go deep only with value-aligned people. |
| monkey-mind-meditation | 4 | Quiet the monkey mind: observe thoughts in debug mode; meditation as inbox zero. |
| long-term-compounding | 4 | Play long-term positive-sum games; wealth, knowledge, reputation, and relationships compound. |
| life-meaning | 4 | Life has no externally assigned meaning; meaning is what you create and will suffer for. |
| judgment-training | 4 | Train judgment: know long-term consequences, rebuild reasoning from first principles, collect mental models. |
| identity-work | 4 | Drop identity to see the truth; update self-image to replace discipline. |
| hourly-rate-time | 4 | Set a high hourly rate for your time; outsource or skip what falls below it. |
| honesty-communication | 4 | Total honesty: think and say the same thing; specific praise, general criticism. |
| happiness-skill | 4 | Happiness is a trainable skill: clear the sense of lack, keep one major desire, live in the present. |
| game-selection | 4 | Recognize which game you are playing: zero-sum status, positive-sum wealth, or solo; return to the inner scorecard. |
| decision-heuristics | 4 | Work through major choice dilemmas, a promoted standalone skill from the naval-almanack pack. |
| acceptance | 4 | Acceptance and internal friction, a naval-almanack capability. |

All 22 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

cangjie-skill addresses a gap most agent setups ignore: you can read, watch, and bookmark high-value material, yet none of it becomes callable in a decision. The RIA-TV++ pipeline turns source text into triggerable, composable, pressure-tested skill packs, so a Hermes agent can invoke distilled methodology in a real scenario instead of a summary gathering dust. For an agent that already reads repositories and docs, it is a ready-made system for converting long-form content - books, interviews, course videos, podcast transcripts - into reusable instructions with trigger conditions and boundaries rather than flat notes.

The naval-almanack pack is the clearest proof: one book becomes 18 standalone capability skills plus a router, each with test prompts and a capability graph. For a builder that is compelling because it demonstrates the whole discipline end to end: extraction, verification, linking, and delivery. The individual skills (wealth-structure, judgment-training, happiness-skill) are self-contained and portable, so they can be adopted even without running the full pipeline. The main caveat is that the pipeline scripts and in-repo descriptions are Chinese-first, so English adopters should expect to translate.

## Usage

| You say | What happens |
|---|---|
| "Distill this book into Agent Skills" | cangjie-skill runs the RIA-TV++ pipeline to extract methodologies into a skill pack. |
| "Help me pick what to read and how" | reading-metaskill advises reading originals and classics and learning by teaching. |
| "How do I actually get rich?" | wealth-structure explains building assets that earn while you sleep via leverage and ownership. |
| "I can't stop scrolling" | screen-detox walks a five-step habit-replacement detox. |
| "Why does everyone seem to compete so hard?" | game-selection helps you recognize zero-sum status games and return to your own scorecard. |
| "Should I trust this guru claim?" | rational-buddhism applies test-it-yourself, keep-what-works skepticism. |
| "Am I charging enough for my time?" | hourly-rate-time sets a high hourly rate and outsources what falls below it. |

## Verification

Confirm the release archive downloaded and its checksum verified, then fetch the meta-skill definition and one generated skill pack to review before installing:

```bash
ls -l cangjie-skill-2.5.0.zip
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/kangarooking/cangjie-skill/main/SKILL.md
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/kangarooking/cangjie-skill/main/books/naval-almanack-skill/wealth-structure/SKILL.md
```

Both raw SKILL.md probes above return 200. Review the fetched SKILL.md before installing; the second shows a generated skill pack's structure.

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cangjie-skill | Pass | Warn | Pass |
| book2skill | Pass | Pass | Pass |
| reading-metaskill | Pass | Pass | Pass |
| wealth-structure | Pass | Pass | Pass |
| self-liberation | Pass | Pass | Pass |
| naval-almanack | Pass | Pass | Pass |
| screen-detox | Pass | Pass | Pass |
| rational-buddhism | Pass | Pass | Pass |
| productize-yourself | Pass | Pass | Pass |
| principal-agent | Pass | Pass | Pass |
| peer-selection | Pass | Pass | Pass |
| monkey-mind-meditation | Pass | Pass | Pass |
| long-term-compounding | Pass | Pass | Pass |
| life-meaning | Pass | Pass | Pass |
| judgment-training | Pass | Pass | Pass |
| identity-work | Pass | Pass | Pass |
| hourly-rate-time | Pass | Pass | Pass |
| honesty-communication | Pass | Pass | Pass |
| happiness-skill | Pass | Pass | Pass |
| game-selection | Pass | Pass | Pass |

## Limitations

- Snapshot data, verified Dec 13, 2026: 2,542 combined installs across 22 indexed listings; 13,739 GitHub stars; MIT; last pushed 2026-10-02. Counts drift over time.
- The security verdicts cover 20 of the 22 indexed listings; decision-heuristics and acceptance have no published verdicts here.
- cangjie-skill carries a Socket Warn; the other 19 sampled listings pass all three scanners.
- This is a Chinese-origin project: the author and the in-repo SKILL.md descriptions are written in Chinese, so the Use For column above is an English translation of those descriptions.
- The top listing is the meta-skill itself: cangjie-skill is the RIA-TV++ pipeline that generates the other skills, not a single distilled book.

## Related

- [Agent Skill Creator - Skill Generation and Templating Setup](/hermes/skills/catalog/agent-skill-creator-setup)
- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the naval-almanack pack: it demonstrates the full pipeline and its 18 capability skills are individually portable.
- Run `python3 scripts/cangjie.py doctor` first to confirm the Python 3.10+ and PyYAML prerequisites before distilling anything.
- Pair cangjie-skill with the video-downloader skill to pull transcripts from long videos, then feed the text into the pipeline.
- Existing v2.5.0 users must re-download the refreshed ZIP; check BUILD_INFO.json for the source commit and refresh date.
- Use single mode for one router-style skill and pack mode for a router plus promoted standalone skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
