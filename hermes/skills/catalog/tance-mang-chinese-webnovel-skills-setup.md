---
title: "Chinese Webnovel Skills - Web Novel Writing Toolkit Setup"
description: "tance-mang/chinese-webnovel-skills: 3.5K combined installs; Chinese web-novel writing skills for hooks, dialogue, world-building and AI-feel cleanup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tance-mang-chinese-webnovel-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "chinese web novel", "web fiction", "writing", "claude code"]
---

# Chinese Webnovel Skills - Setup Guide

**Source:** [tance-mang/chinese-webnovel-skills](https://www.skills.sh/tance-mang/chinese-webnovel-skills) via skills.sh - 3.5K combined installs across 39 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 201 stars, MIT license, `main` branch, last pushed 2026-12-22, one skill per folder under `skills/` (39 `skills/<name>/SKILL.md` entries) plus a `references/` craft library, a Claude Code plugin manifest and a standalone terminal CLI, 132 files.
**Category:** Chinese web-novel writing (hooks, dialogue, satisfaction beats, world-building, continuity, proofreading and submission)
**Quality Tier:** 🟡 Yellow. 20 of 39 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

tance-mang/chinese-webnovel-skills is a Chinese web-novel writing toolkit that ships as a Claude Code plugin (webnovel@webnovel-studio) and a standalone terminal CLI. The 39 indexed listings span the full author pipeline: idea, title, outline, character design, world-building, hooks, expansion, dialogue, satisfaction beats, continuity checking, AI-feel cleanup, proofreading and submission.

The README counts 39 skills and skills.sh indexes 39 listings. Most skills take a platform, channel and genre argument (for example `/webnovel:outline`) and adapt pacing and tropes to the target platform. A `start` entry skill groups the suite into four doors (new, continue, optimize, submit) so new authors do not memorize commands.

## Installation

Install as a Claude Code plugin:

```text
/plugin marketplace add tance-mang/chinese-webnovel-skills
/plugin install webnovel@webnovel-studio
```

Or run the standalone terminal CLI against your own OpenAI-compatible key:

```bash
git clone https://github.com/tance-mang/chinese-webnovel-skills.git
cd chinese-webnovel-skills/cli
pip install openai
python webnovel.py
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add tance-mang/chinese-webnovel-skills`. The plugin installs all 39 skills plus the `/webnovel:*` slash commands. The terminal CLI works with DeepSeek, Kimi, SiliconFlow, OpenRouter and other providers.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deslop | 117 | Stripping the AI feel out of Chinese web-novel prose: stiff, translation-flavored or over-neat writing into colloquial, natural text. |
| hook | 111 | Designing openings, first lines, golden-three-chapter hooks, chapter-end cliffhangers and paid-node suspense. |
| dialogue | 111 | Writing or editing dialogue and memorable lines so each character speaks with a distinct voice and subtext. |
| shuangdian | 110 | Designing satisfaction beats and face-slap arcs: underdog reveals, reversals and revenge, escalating without repeating. |
| review | 110 | Manuscript review and read-through diagnosis: plot holes, foreshadowing recovery, character consistency and satisfaction density. |
| aidetect | 108 | Scoring and locating the AI feel in a draft: an AI-feel index, eight metrics and a deduction list before revision. |
| human | 107 | Adding human texture and an uncontrolled feel to a draft, curing deep AI-ness beyond rhetoric. |
| continuity | 107 | Checking chapter, volume or whole-book continuity: motives, causality, resources, injuries, power levels, timeline and world state. |
| emotion | 105 | Showing emotion instead of telling it, through expression, action, physiology and subtext. |
| deconstruct | 105 | Deconstructing a hit web novel to learn its structure without copying. |
| proofread | 102 | Correcting typos and scanning sensitive or forbidden content before submission, with original-to-suggested replacements. |
| outline | 101 | Designing outlines at three levels (whole-book mainline, volume, chapter) with a foreshadowing ledger. |
| character | 101 | Designing protagonists, villains, side characters and pairings into memorable character cards with growth arcs. |
| start | 99 | The entry skill: groups the suite into four doors (new, continue, optimize, submit) and routes the author to the right skill. |
| world | 98 | Building a strong-setting world first: power system, factions, geography, politics, economy and history, with world-state tracking. |
| expand | 98 | Expanding an outline or chapter outline into publishable prose at the platform's word count and pacing. |

The remaining 23 indexed listings range from 34 to 96 installs.

## Why This Matters for Hermes Agents

Web-novel writing is long-form and hard to keep consistent, and the failure modes are measurable: flat satisfaction density, same-voice dialogue, stale foreshadowing and stiff AI-flavored prose. This suite packages the craft as small, task-scoped skills a Hermes agent can invoke per job, so a draft gets explicit platform pacing and trope structure instead of generic prose.

The pipeline matters for builders: the `start` entry routes the author to the right skill, and the outline, character and world skills feed a persistent project archive so long serials do not drift across sessions. The revision skills (deslop, aidetect, human) run before publishing rather than after a reader notices.

For agents that run a different model, the repository exports standalone instructions and knowledge files under `exports/`, and the terminal CLI works against any OpenAI-compatible endpoint, so the methodology is not locked to Claude Code.

## Usage

| You say | What happens |
|---|---|
| "Help me start a web novel" | Loads start and routes you through the four doors: new, continue, optimize or submit. |
| "Write a hook for my xianxia opening" | Loads hook and returns several opening hooks with the reason each one works. |
| "My chapter reads too much like AI" | Loads deslop and rewrites it into colloquial, natural web-novel prose. |
| "Design my protagonist and villain" | Loads character and produces character cards with growth arcs and speech profiles. |
| "Check my serial for plot holes" | Loads continuity and flags motive, timeline and world-state inconsistencies. |
| "Proofread this before I submit" | Loads proofread and returns a typo and sensitive-content report with replacements. |
| "Turn my outline into 3000 words" | Loads expand and writes publishable prose at the platform's word count and pacing. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tance-mang/chinese-webnovel-skills/main/skills/deslop/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/tance-mang/chinese-webnovel-skills/main/skills/start/SKILL.md | head -8
```

After installing the plugin, restart the session and type `/webnovel:idea` to confirm the skill loaded.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deslop | Pass | Pass | Pass |
| hook | Pass | Pass | Pass |
| dialogue | Pass | Pass | Pass |
| shuangdian | Pass | Pass | Pass |
| review | Pass | Pass | Pass |
| aidetect | Pass | Pass | Pass |
| human | Pass | Pass | Pass |
| continuity | Pass | Pass | Pass |
| emotion | Pass | Pass | Pass |
| deconstruct | Pass | Pass | Warn |
| proofread | Pass | Pass | Pass |
| outline | Pass | Pass | Pass |
| character | Pass | Pass | Pass |
| start | Pass | Pass | Pass |
| world | Pass | Pass | Pass |
| expand | Pass | Pass | Pass |
| name | Pass | Pass | Pass |
| title | Pass | Pass | Pass |
| script | Pass | Pass | Pass |
| memory | Pass | Pass | Pass |

The sample covers 20 of 39 indexed listings, with 59 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn lands in deconstruct (Snyk). The other 19 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 3,453 combined installs across 39 indexed listings; 201 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- Only 20 of the 39 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The skill content and the README are written in Chinese; the descriptions here are translated summaries.
- Install uses the Claude Code plugin marketplace or the terminal CLI; the README carries no `npx skills add` line.
- Several skills depend on one another (start routes to outline, and continuity reads the archive that memory maintains), so partial installs lose the pipeline.

## Related

- [Sumeru Writing - Chinese Web Novel Skills Setup](/hermes/skills/catalog/xindoo-sumeru-setup)
- [Chinese Novelist - AI Fiction Writing Skill Setup](/hermes/skills/catalog/zh30-chinese-novelist-skill-setup)
- [Novel Writer Skills - Chinese Fiction Writing Suite Setup](/hermes/skills/catalog/novel-writer-skills-setup)
- [Technical Writing - Chinese Internal Doc Style Setup](/hermes/skills/catalog/luoling8192-technical-writing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `/webnovel:start` and let the entry skill route you; you do not need to memorize 39 command names.
- Pass a platform, channel and genre argument (for example `/webnovel:outline`) so pacing and tropes match the target site.
- Keep the project archive (memory) up to date from the first outline so long serials do not drift.
- Run deslop and aidetect before publishing, not after a reader reports the prose feels AI-generated.
- The terminal CLI works without Claude Code; point it at any OpenAI-compatible key to use the same methodology.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
