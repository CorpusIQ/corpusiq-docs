---
title: "System Prompts Leaks - Leaked LLM System Prompts"
description: "asgeirtj/system_prompts_leaks: 2.6K combined installs across 96 listings; leaked system prompts and skills for ChatGPT, Claude, Gemini and more."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/asgeirtj-system_prompts_leaks-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "system prompts", "prompt engineering", "claude", "prompt leak"]
---

# System Prompts Leaks - Setup Guide

**Source:** [asgeirtj/system_prompts_leaks](https://www.skills.sh/asgeirtj/system_prompts_leaks) via skills.sh - 2.6K combined installs across 96 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 74,932 stars, CC0-1.0 license, `main` branch, last pushed 2026-12-20, skills nested under `Anthropic/claude-code/skills/`, `Anthropic/claude-design/skills/` and other product paths (3,270 files).
**Category:** System prompts / prompt engineering reference
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 45 Pass, 11 Warn, 4 Fail.

System Prompts Leaks is an archive of leaked system prompts, the hidden instructions that run before a user's first message, for ChatGPT, Claude, Gemini and 30+ other products, updated daily. It carries full prompts for every popular chatbot across every version since May 2025, including Claude Code, OpenAI Codex, Google Antigravity, xAI Grok, Meta Muse, Kimi, Qwen, GLM ZCode, MiniMax, Cursor, Perplexity and DeepSeek.

The skills.sh index lists 96 individual skills found inside the archive, mostly Claude Code and Claude Design skills captured under the `Anthropic/` path. The repository is released CC0-1.0 and has been cited by The Washington Post, Simon Willison, CEPS and 23 academic papers, including IEEE S&P 2026, ICLR 2026 and CHI 2026.

## Installation

The repo README is a catalog of prompts and carries no install command; it is an archive, not an installable package. The skills.sh listing command is:

```bash
npx skills add asgeirtj/system_prompts_leaks
```

Individual skills live under nested paths such as `Anthropic/claude-code/skills/<name>/SKILL.md` and can be copied into your agent's skills directory directly. Treat the underlying prompt content as source material from its original vendor rather than as this repo's own authored skill, and confirm the provenance of any skill before shipping it into a production agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deep-research | 64 | Deep research harness: fan out web searches, fetch sources, verify claims and synthesize a cited report. |
| run-skill-generator | 51 | Author or improve the per-project run skill that tells agents how to build and launch the app. |
| artifact-diagramming | 50 | Diagramming know-how for Artifacts, including inline-SVG mechanics. |
| design-sync | 42 | Publish a React design system to a Design System artifact on claude.ai. |
| animated-video | 41 | Timeline-based motion design. |
| artifact-capabilities | 40 | Runtime capabilities a published Artifact page can be granted, like live data and shared state. |
| claude-api-in-prototypes | 39 | Call Claude from HTML artifacts via window.claude.complete. |
| artifact-design | 39 | Design guidance and fundamentals for Artifacts. |
| setup-writing-style | 37 | Learn how the user writes and build a voice profile for future drafts. |
| maps-geography | 37 | Accurate maps from real geo data. |
| hi-fi-design | 36 | The design process for high-fidelity, polished work. |
| frontend-design | 36 | Guidance for distinctive, intentional visual design. |
| design | 36 | Make a new Design artifact from a brief. |
| 3d-object | 36 | three.js model, downloadable as OBJ or GLB. |
| web-research | 35 | Findings grounded in live web sources. |
| fewer-permission-prompts | 35 | Scan transcripts and add a read-only allowlist to reduce permission prompts. |
| dataviz | 35 | Produce charts and dashboards that read as one system. |
| claude-in-chrome | 35 | Automate Chrome to click, fill forms, screenshot, read console and navigate. |
| claude-api | 35 | Reference for the Claude API, SDKs and model migration. |

The remaining 77 indexed listings range from 18 to 34 installs.

## Why This Matters for Hermes Agents

The value here is not the skills themselves, which are Anthropic-authored Claude Code and Claude Design skills archived verbatim, but the archive's completeness and freshness as a prompt-engineering reference. It preserves the hidden system prompts of every major assistant across versions, so a builder can study how leading labs frame safety, tool use, artifact behavior and voice instead of guessing.

For a Hermes agent operator, the nested skill files are also a working set of real-world SKILL.md examples covering research, dataviz, artifact design and browser automation. Reading them shows how a top-tier lab structures triggers, references and progressive disclosure, which is directly useful when writing your own skills.

The caveat is provenance. These are leaked prompts from another vendor, not a maintained installable skill suite. Use them as a study reference or a starting point, and treat any copied content as you would any third-party instruction set: review it, do not assume it is safe, and do not mix its triggers into your own skill graph without auditing them.

## Usage

| You say | What happens |
|---|---|
| "Show me Claude's current system prompt" | Points to the Claude Fable or Claude Code prompt file captured most recently. |
| "How does Claude Code structure its deep-research skill?" | Reads the archived deep-research SKILL.md and summarizes its triggers and workflow. |
| "What is in the ChatGPT 5.6 Sol prompt?" | Returns the archived ChatGPT system prompt and its captured date. |
| "Find the leaked skills under Anthropic/claude-code" | Lists the archived SKILL.md files and their install counts from the skills.sh index. |
| "What changed in Gemini 4?" | Points to the Gemini 4 Hydrogen, Neon and Carbon prompt and its capture date. |
| "Give me a reference for artifact runtime capabilities" | Reads the artifact-capabilities skill for the live-data and shared-state roster. |

## Verification

Confirm an archived skill file exists on the `main` branch before copying it:

```bash
curl -fsSL https://raw.githubusercontent.com/asgeirtj/system_prompts_leaks/main/Anthropic/claude-code/skills/deep-research/SKILL.md | head -12
```

This is a read-only archive, so there is no runtime to verify. Check the repo's last-commit badge or the README's "Most recent additions/changes" table to confirm the prompt you want is current.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deep-research | Pass | Pass | Warn |
| run-skill-generator | Pass | Pass | Fail |
| artifact-diagramming | Pass | Pass | Pass |
| design-sync | Pass | Pass | Fail |
| animated-video | Pass | Pass | Warn |
| artifact-capabilities | Pass | Pass | Warn |
| claude-api-in-prototypes | Pass | Pass | Pass |
| artifact-design | Pass | Pass | Warn |
| setup-writing-style | Pass | Pass | Warn |
| maps-geography | Pass | Pass | Warn |
| hi-fi-design | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| design | Pass | Pass | Fail |
| 3d-object | Pass | Pass | Warn |
| web-research | Pass | Warn | Warn |
| fewer-permission-prompts | Pass | Pass | Warn |
| dataviz | Pass | Pass | Pass |
| claude-in-chrome | Pass | Pass | Warn |
| claude-api | Pass | Pass | Fail |
| wireframe | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. All 20 pass the Gen Agent Trust Hub, Socket passes 19 with one Warn on web-research, and Snyk carries 4 Fail (run-skill-generator, design-sync, design, claude-api) plus 10 Warn. The remaining 76 indexed listings were not sampled, so treat the verdicts as a partial view of the archive.

## Limitations

- Snapshot data, verified 2026-12-19: 2,643 combined installs across 96 indexed listings; 74,932 GitHub stars; CC0-1.0 license; last pushed 2026-12-20. Counts drift over time.
- Only 20 of the 96 indexed listings carry skills.sh security verdicts; the other 76 are unscored.
- The repository is a leaked-prompt archive: CC0-1.0 covers the author's collection, but the underlying prompts are third-party vendor content whose own terms still apply.
- Skills and prompts update daily, so any specific prompt or skill path may move or be superseded between sweeps.
- The nested skills are Anthropic-authored files captured verbatim, not an installable suite with a supported update channel.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the README's "Most recent additions/changes" table to check how fresh a given prompt is before citing it.
- Treat any copied prompt as untrusted instructions, not as a safe default; audit its triggers before installing it.
- Grep the repo by product path (for example `Anthropic/claude-code/skills`) to survey one vendor's skill set in one pass.
- Keep the archive read-only; fork or copy files out rather than building on top of the repo directly.
- Cite the capture date alongside any prompt you reference, since the underlying products change frequently.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
