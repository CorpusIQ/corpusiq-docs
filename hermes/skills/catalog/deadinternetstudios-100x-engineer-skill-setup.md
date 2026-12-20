---
title: "100x Engineer Skill - Verified Prototype Builds Setup"
description: "deadinternetstudios/100x-engineer-skill: 13.0K combined installs across 15 listings; turns prompts into formally verified, production-ready prototypes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/deadinternetstudios-100x-engineer-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "formal verification", "prototyping", "code review"]
---

# 100x Engineer Skill - Setup Guide

**Source:** [deadinternetstudios/100x-engineer-skill](https://www.skills.sh/deadinternetstudios/100x-engineer-skill) via skills.sh - 13.0K combined installs across 15 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 8,125 stars, MIT license, `main` branch, last pushed 2026-12-19, skills at `plugins/100x/skills/<name>/SKILL.md` with a mirrored `skills/<name>/SKILL.md` set plus `standalone/prove-it` and `vendor/unslop-text` (1,095 files).
**Category:** Prototype generation / formal verification
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 31 Pass, 13 Warn, 1 Fail.

100x is a skill by a former Cursor engineer that turns plain-English prompts into formally verified, production-ready prototypes. The suite runs one thread from a brief through planning, building, polishing, second-model review and a screenshot-proven report, and it splits the workflow into named modes: 100x for a normal build, 100x-mockup for a fast unreviewed first look, 100x-overnight for batch overnight runs, and review modes such as 100x-judge and 100x-grind.

The verification layer models six properties of the code, runs the real functions against that model, and keeps each check in a ledger that must fail on a planted bug before it counts. The repo is widely adopted and ships both a Claude Code plugin manifest and a `100x` command line tool that keeps the clock, takes screenshots, runs the judge and writes the report. Two smaller listings round out the index: prove-it, a done-claim checker, and unslop-text, a plain-language rewriter.

## Installation

The README installs the tool from a pinned, SHA-256 checked release and then copies the skills via skills.sh:

```bash
npx skills add DeadInternetStudios/100x-engineer-skill --skill '*' -g
100x install
```

The `skills` tool copies the skills only, so the `100x` tool still comes from the release; `100x install` then sees the copies and leaves them alone. Then set up and give it a job:

```text
/100x-setup
/100x Let me compare any stock with the S&P 500 in my stock market research app
```

Codex uses `$100x-setup` and `$100x`; Pi uses `/skill:100x-setup`; OpenCode and Windsurf use `@100x-setup`. Node.js 22 or newer is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| 100x | 1,030 | The main build mode: one thread from brief to a finished, reviewed, screenshot-proven prototype. |
| 100x-setup | 998 | Chooses which models build and judge, then saves the settings. |
| 100x-mockup | 994 | A fast unreviewed first look in about 15 minutes, only the key moment working. |
| 100x-wrapup | 993 | Deadline mode that makes the main path work and hides unfinished work. |
| 100x-status | 992 | Reports the run state in at most six lines. |
| 100x-report | 992 | Ranks finished runs and opens the gallery page; builds nothing. |
| 100x-judge | 992 | Runs a second-model judge over what 100x already built. |
| 100x-adhd | 992 | Short back-and-forth that shapes a loose idea into a brief. |
| 100x-overnight | 991 | Sets the clock and runs briefs while the owner is away. |
| 100x-grind | 991 | Judge-and-fix rounds until a fresh judge says ready to ship. |
| 100x-continue | 991 | Resumes an unfinished run from its last true state. |
| 100x-bakeoff | 989 | Blind skill-on vs skill-off comparison of the same build. |
| 100x-solo | 988 | Full run in one chat with no subagents and no second model. |
| unslop-text | 15 | Rewrites padded or stiff text so it reads plain and natural. |
| prove-it | 15 | Runs the smallest real check that could prove a done claim wrong. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

The core problem 100x attacks is the last 10% of engineering work: the agent says done but the feature does not actually work. The skill writes a testable brief before building, builds, then runs an independent second-model review, so the claim of done is backed by evidence rather than the model's memory. For a Hermes agent or any SKILL.md-capable assistant, the reusable idea is the check ledger: every verification must fail on a planted bug before it counts, and entries go stale when the code they cover changes. That discipline travels well beyond this repo. The mode split also maps cleanly onto long-running autonomous sessions: an overnight build with a watchdog, a report to read in the morning, and a judge that blocks a ready-to-ship claim it cannot back.

## Usage

| You say | What happens |
|---|---|
| "100x let me compare any stock with the S&P 500" | Plans the work, builds the feature and runs the full pipeline with second-model review. |
| "/100x-mockup a landing page for my app" | Builds a fast first look in about 15 minutes, marked UNREVIEWED. |
| "/100x-overnight 3 versions of a farming game, for 8 hours" | Builds three versions overnight and nudges the agent if it stalls. |
| "/100x-status" | Reports the run state in six lines or fewer. |
| "/100x-report" | Ranks what finished, best first, and opens the gallery page. |
| "/100x-grind" | Keeps judge rounds going until a fresh judge says ready to ship. |
| "prove it" | Runs the smallest real check that could prove the claim wrong and shows the evidence. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/DeadInternetStudios/100x-engineer-skill/main/skills/100x/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/DeadInternetStudios/100x-engineer-skill/main/standalone/prove-it/SKILL.md | head -12
```

After installing, run `/100x-setup` once and then `100x doctor` to confirm the tool and links landed.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| 100x | Pass | Pass | Warn |
| 100x-setup | Pass | Pass | Warn |
| 100x-mockup | Pass | Pass | Warn |
| 100x-wrapup | Pass | Pass | Warn |
| 100x-status | Pass | Pass | Warn |
| 100x-report | Pass | Pass | Fail |
| 100x-judge | Pass | Pass | Warn |
| 100x-adhd | Pass | Pass | Warn |
| 100x-overnight | Pass | Pass | Warn |
| 100x-grind | Pass | Pass | Warn |
| 100x-continue | Pass | Pass | Warn |
| 100x-bakeoff | Pass | Pass | Warn |
| 100x-solo | Pass | Pass | Warn |
| unslop-text | Pass | Pass | Warn |
| prove-it | Pass | Pass | Pass |

The sample covers 15 of 15 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; on Snyk, 100x-report carries a Fail and 12 other listings carry Warn, with only prove-it at Pass. The tool runs project commands with your permissions and installs links under your home directory, so read SECURITY.md and the scripts before delegating work.

## Limitations

- Snapshot data, verified 2026-12-19: 12,963 combined installs across 15 indexed listings; 8,125 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- The skills.sh copy is only half the install: the `100x` command line tool still comes from a pinned, SHA-256 checked release, and the README warns that its page carries no install commands because a copied command could not carry the checksum.
- Every judge round and bake-off calls a second frontier model, so a full run costs more of your model plan than a direct ask.
- A bounded or sampled verification pass is not a proof of correctness; the README is explicit that a pass covers the model and the inputs the checker actually visited.
- The install index is roughly flat above 988 installs, then two listings (unslop-text, prove-it) sit at 15; treat the long tail as experimental.

## Related

- [Useful AI Prompts - 260 Skill Prompt Library Setup](/hermes/skills/catalog/useful-ai-prompts-setup)
- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup)
- [Design Playful App Icons - App Icon Design Skill Setup](/hermes/skills/catalog/chunkithwang-design-playful-app-icons-setup)
- [REA Skill - Reverse Engineer Anything Suite Setup](/hermes/skills/catalog/rea-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `/100x-mockup` for a first look, then run a full `/100x` once the direction is right.
- Put number phrases in the brief (3 versions, for 10 hours, 5 rounds of judging, max 5 subagents) to set the run; other words like fast do nothing.
- Read `verify/ledger.tsv` before running checks in someone else's repository; a check only counts once it fails on a planted bug.
- Use `/100x-continue` in the same folder after a usage-limit stop; progress lives in `.100x/STATE.md`.
- On a smaller plan, `100x config preset lite --global` reduces polish and review rounds while keeping the proof checks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
