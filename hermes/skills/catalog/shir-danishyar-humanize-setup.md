---
title: "Humanize Writing Skill - AI Pattern Removal Setup"
description: "shir-danishyar/humanize: 0.2K combined installs across 1 listing; a skill and linter that strip documented AI writing patterns."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shir-danishyar-humanize-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "ai writing", "humanization", "writing quality", "linting"]
---

# Humanize Writing Skill - Setup Guide

**Source:** [shir-danishyar/humanize](https://www.skills.sh/shir-danishyar/humanize) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 26 stars, MIT license, `main` branch, last pushed 2026-09-02, a single skill at the repo root (`SKILL.md`) plus `references/`, `scripts/` and a `commands/` slash command, 26 files.
**Category:** AI-writing-pattern removal (humanization, register awareness, voice calibration, deterministic linting).
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

shir-danishyar/humanize is a single agent skill that makes AI-assisted text read like a person wrote it, plus a deterministic Python linter that scores any text for AI-pattern density. Unlike tools that rewrite finished text, it works in both directions: it shapes prose as it is generated so the patterns never appear, and it cleans existing text when you paste some in. It is plain Markdown in the open Agent Skills format, so it works in Claude Code, Cursor, GitHub Copilot, Codex CLI, Amp and any other harness that reads a `SKILL.md`.

The skill knows a cold email should not be humanized like a formal report, can learn your voice from a few paragraphs of your writing, and ships with a stdlib-only linter you can run in CI. Its pattern catalog is grounded in primary sources: Wikipedia's "Signs of AI writing" page and the corpus studies it cites.

## Installation

Any agent, via the skills CLI, which installs into Claude Code, Cursor, Copilot, Codex and others:

```bash
npx skills add shir-danishyar/humanize
```

Manual, for any harness that reads SKILL.md, clone into wherever the tool looks for skills:

```bash
git clone https://github.com/shir-danishyar/humanize.git
```

Claude Code specifically, as a plugin, run `/plugin marketplace add shir-danishyar/humanize` then `/plugin install humanize-writing@humanize`. The skill is the same three Markdown files regardless of harness; `AGENTS.md` at the repo root tells any agent how to load and apply it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| humanize-writing | 231 | Strip documented AI-writing patterns while writing or on paste, with register awareness, voice calibration and a deterministic linter. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Audience-facing writing that reads as AI-generated undercuts the message, and most tools fix it after the fact by rewriting finished text. This skill shapes prose as it is generated and cleans pasted text, so the patterns never appear in the first place. For a Hermes agent producing emails, posts, articles and reports, that is a process-level fix rather than a post-edit.

The two hard guarantees matter for builders: in both modes the skill never adds a number, name, date or quote the user did not supply, and it never edits quoted third-party text. A made-up statistic is treated as worse than a vague sentence.

The linter is the smoke detector: a stdlib-only Python script that scores AI-pattern density, exits nonzero above a threshold, and drops straight into CI. It flags the mechanically detectable patterns and deliberately skips the judgment calls, which the skill itself handles.

## Usage

| You say | What happens |
|---|---|
| "Write a launch announcement for our new feature" | Applies generation mode and the announcement comes out without the patterns. |
| "Humanize this, keep the quotes and stats exactly" | Runs rewrite mode and removes patterns while preserving quotes, citations and numbers. |
| "Match my voice from these two emails" | Extracts a voice profile and saves it to voice-profile.md for future sessions. |
| "Lint this draft for AI patterns" | Runs scripts/ai_pattern_lint.py and reports density against the threshold. |
| "Clean up this pasted text" | Applies rewrite mode to the pasted draft, prose only. |

## Verification

Confirm the skill file and slash command exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shir-danishyar/humanize/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/shir-danishyar/humanize/main/commands/humanizer.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| humanize-writing | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-28: 231 combined installs across 1 indexed listing; 26 GitHub stars; MIT; last pushed 2026-09-02. Counts drift over time.
- The 39 patterns are statistical signals, not proof; a linter score above threshold means "look closer", not "written by AI".
- The linter checks only mechanically detectable patterns; false ranges, synonym cycling, echo restatement, register mismatches and invented facts remain judgment calls the skill handles.
- Voice calibration requires two to three paragraphs of the user's real writing before it can match their voice.
- The skill is a single markdown file, so behavior is only as current as the installed copy.

## Related

- [Humanizer - Anti-AI-Slop Text Humanizer Setup Guide](/hermes/skills/catalog/humanizer-setup)
- [Ultimate Humanizer - Anti-AI-Slop Skill Setup Guide](/hermes/skills/catalog/ultimate-humanizer-setup)
- [Zero Slop Skills - AI Writing Cleanup Setup](/hermes/skills/catalog/manavmishra-zeroslop-setup)
- [HumanizerAI - AI Detection and Humanization Skills Setup](/hermes/skills/catalog/humanizerai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the skill apply automatically to audience-facing writing; reach for the slash command only for a specific piece of text.
- Run the linter in CI with `python3 scripts/ai_pattern_lint.py --json draft.md` so density gates every merge.
- Give the skill two to three paragraphs of your own writing once; the saved voice-profile.md persists across sessions.
- If you want a bare `/humanizer`, copy `commands/humanizer.md` into your personal commands folder; it works without the plugin.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
