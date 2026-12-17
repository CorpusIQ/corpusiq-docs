---
title: "Midjourney Prompt Learning - Prompt Engineering Setup"
description: "justinperea/midjourney-cc-skill: 0.4K combined installs across 1 listing; Midjourney prompt learning loop with pattern extraction and scoring."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/justinperea-midjourney-cc-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "midjourney", "prompt engineering", "image generation"]
---

# Midjourney Prompt Learning - Setup Guide

**Source:** [justinperea/midjourney-cc-skill](https://www.skills.sh/justinperea/midjourney-cc-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 19 stars, MIT license, `main` branch, last pushed 2026-02-09, a single SKILL.md at the repo root with rules/, knowledge/ and .claude/commands/ trees.
**Category:** Midjourney prompt engineering / image generation
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

justinperea/midjourney-cc-skill is a Claude Code skill that teaches itself Midjourney prompt engineering. It ships a structured understanding of Midjourney V7 built from the official docs (parameters, prompt syntax, `--sref` and `--oref` reference systems, style codes), then learns by doing: each session feeds a generate-score-iterate loop that extracts patterns from successes and failures, ranks keywords by effectiveness, and catalogs failure modes into a SQLite database.

The README reports 19 sessions, 93 iterations, 94 patterns and 124 tracked keywords, and documents a three-level setup from copy-paste prompting to full browser automation. Note the README carries no `npx skills` line, so the skills.sh listing command is the install path for agents.

## Installation

The README has no `npx skills` install line. Install the skill through the skills.sh listing command:

```bash
npx skills add justinperea/midjourney-cc-skill
```

The core rules work standalone. For the persistent learning loop (Level 2), add the sqlite-simple MCP server (`@anthropic-ai/sqlite-simple-mcp`) and initialize the database:

```bash
sqlite3 mydatabase.db < schema.sql
```

For hands-free iteration (Level 3), add the Playwright MCP server (`@playwright/mcp`) in headed mode and log in manually on first use so cookies persist. Prerequisites: the Claude Code CLI, a Midjourney subscription, Node.js (for MCP servers) and the SQLite3 CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| midjourney-prompt-engineering | 395 | Teach an agent Midjourney prompt engineering through a generate-score-iterate learning loop with pattern extraction into a SQLite knowledge base. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Midjourney prompts are hard to get right because visual quality spans many dimensions that interact: subject, lighting, color, material, composition, mood and rendering style. This skill encodes that structure up front and then compounds it, so each session starts with what prior sessions learned instead of from scratch.

For Hermes agents the value is a reusable prompt-construction capability backed by persistent memory. Patterns carry problem/solution pairs with evidence chains, keywords are ranked by measured effectiveness, and known failure modes are checked before a prompt is written. The skill also catalogs Midjourney style codes and weighted blends, giving an agent three tools for prompt construction: words, patterns and codes.

The automation tier is optional: prompt-only and learning modes work without a browser, while the full loop submits to midjourney.com, scores all four outputs on seven dimensions and picks the next action.

## Usage

| You say | What happens |
|---|---|
| `/new-session` | Starts a session with full knowledge application before any generation. |
| `/apply-knowledge <desc>` | Returns a pattern-informed prompt for the description. |
| `/log-iteration` | Logs a generation attempt with scoring and gap analysis. |
| `/reflect` | Runs cross-session pattern analysis and knowledge extraction. |
| `/research [focus]` | Researches community techniques for a specific challenge. |
| `/discover-styles` | Browses and catalogs Midjourney style codes from the Style Explorer. |
| `/validate-pattern [id]` | Marks a pattern as validated or contradicted. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `main` branch and carries the `midjourney-prompt-engineering` name:

```bash
curl -fsSL https://raw.githubusercontent.com/justinperea/midjourney-cc-skill/main/SKILL.md | head -12
```

The repo also ships nine slash commands under .claude/commands/, static knowledge files (V7 parameters, translation tables, prompt templates) and a rules/ tree compiled into AGENTS.md by scripts/build.sh.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| midjourney-prompt-engineering | Fail | Pass | Warn |

The sample covers 1 of 1 indexed listings. The skill carries a Fail on the Gen Agent Trust Hub and a Warn on Snyk; Socket passes. Re-check the Gen Agent Trust Hub page on skills.sh before production use.

## Limitations

- Snapshot data, verified 2026-12-16: 395 combined installs across 1 indexed listing; 19 GitHub stars; MIT license; last pushed 2026-02-09. Counts drift over time.
- The README has no `npx skills` line; the install path is the skills.sh listing command above.
- Full automation requires a Playwright MCP server with a manual first login, and a Midjourney subscription.
- Learned patterns carry per-pattern confidence and evidence; several are low-confidence from a single session.
- The Gen Agent Trust Hub verdict is Fail, so review the skills.sh security page before production use.

## Related

- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)
- [Higgsfield Skills - AI Video & Image Generation](/hermes/skills/catalog/higgsfield-skills-setup)
- [Pexo Video Skills - AI Video Generation Suite Setup](/hermes/skills/catalog/pexo-video-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at Level 2 (SQLite MCP) so pattern tracking persists across sessions; the core rules alone work but forget between runs.
- Use `/discover-styles` and weighted blends like `--sref 4255542556::2 3738472169::1` to build a reusable style-code palette.
- When a reference image pushes Midjourney toward the wrong look, use your own best generated output as `--sref` instead.
- Heavy `--no` lists and `--style raw` keep abstract and animation sources clean.
- Run `./scripts/build.sh` after editing rules/ to regenerate the compiled AGENTS.md reference.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
