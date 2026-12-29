---
title: "AI Daily Digest - Tech News Digest Skill Setup"
description: "vigorx777/ai-daily-digest: 0.6K combined installs across 1 listing; a daily curated tech news digest skill from 90 Karpathy-recommended blogs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vigorx777-ai-daily-digest-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "tech news", "rss", "digest"]
---

# AI Daily Digest - Setup Guide

**Source:** [vigorx777/ai-daily-digest](https://www.skills.sh/vigorx777/ai-daily-digest) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 1,659 stars, no LICENSE file, `main` branch, last pushed 2026-02-15, a single skill with SKILL.md at the root plus a scripts/digest.ts entry point and an assets/ folder, 5 files.
**Category:** Tech news aggregation (daily digest of 90 Karpathy-recommended tech blogs with AI scoring and classification)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

AI Daily Digest scrapes the latest articles from the 90 top Hacker News-favorite tech blogs that Andrej Karpathy recommends (Simon Willison, Paul Graham, Dan Abramov, Gwern and others), then scores, classifies and summarizes them with AI into a structured daily Markdown digest. It defaults to Gemini and falls back to any OpenAI-compatible API.

The whole tool is a single zero-dependency TypeScript file that runs on Bun, so it needs no npm install. A five-step pipeline (RSS fetch, time filter, AI scoring and classification, AI summary and translation, trend summary) produces a digest with top reads, a category breakdown and macro trend notes.

## Installation

The README carries no `npx skills add` line; `npx skills add vigorx777/ai-daily-digest` is the skills.sh listing command. As an OpenCode skill, run `/digest` in the agent for an interactive guided flow, or run the script directly:

```bash
export GEMINI_API_KEY="your-key"
export OPENAI_API_KEY="your-openai-compatible-key"  # optional fallback
npx -y bun scripts/digest.ts --hours 48 --top-n 15 --lang zh --output ./digest.md
```

Configuration is saved to `~/.hn-daily-digest/config.json` after the first run.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ai-daily-digest | 648 | Scrape 90 tech blogs and generate a daily curated digest with AI scoring, classification, summaries and trend notes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A daily digest skill is a practical signal-over-noise tool: it turns 90 RSS feeds into a short, ranked, bilingual read, so an agent (or a person) skims one Markdown file instead of ninety sites. The AI scoring runs on relevance, quality and recency, and the summaries are structured so a 30-second scan decides whether an article is worth the full read.

The zero-dependency design matters to builders: the entire implementation is one TypeScript file on the Bun runtime, so there is nothing to install beyond a key, and the Gemini-first with OpenAI-compatible fallback means the digest keeps working if one provider fails. Provider switching is a documented, small edit to two spots in the script.

## Usage

| You say | What happens |
|---|---|
| "Run my daily digest" | Loads ai-daily-digest and starts the interactive /digest flow for time range, count and language. |
| "Summarize the last 48 hours of tech" | Runs the script for a 48-hour window and writes a ranked Markdown digest. |
| "Use DeepSeek instead of Gemini" | Swaps the OpenAI-compatible endpoint and key so scoring runs on DeepSeek. |
| "Show me trends in today's reading" | Emits the macro trend summary section with the top categories and topics. |
| "Export in English" | Reruns with the English output option and bilingual titles. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vigorx777/ai-daily-digest/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ai-daily-digest | Pass | Pass | Fail |

The single sampled listing passes Gen Agent Trust Hub and Socket, with one Snyk Fail. Re-check the skills.sh security page for this skill before production use.

## Limitations

- Snapshot data, verified 2026-12-28: 648 combined installs across 1 indexed listing; 1,659 GitHub stars; no LICENSE file; last pushed 2026-02-15. Counts drift over time.
- The repository carries no LICENSE file, so treat the code as source without an explicit reuse grant.
- The digest needs at least one AI API key (Gemini or an OpenAI-compatible provider) and network access to the RSS sources.
- The default output language is Chinese; English is an option, not the default.
- The skill has not been pushed since early 2026, so blog source lists and provider endpoints may have drifted.

## Related

- [News Aggregator Skill - Multi-Source News Digest](/hermes/skills/catalog/news-aggregator-skill-setup)
- [Blogwatcher - RSS/Atom Feed Monitoring for Hermes](/hermes/skills/catalog/blogwatcher-setup)
- [Karpathy Guidelines - Coding Discipline Skill](/hermes/skills/catalog/karpathy-guidelines-setup)
- [LearnPrompt Karpathy Skills - Agent Methods Suite Setup](/hermes/skills/catalog/learnprompt-andrej-karpathy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set both GEMINI_API_KEY and an OpenAI-compatible key so the digest degrades gracefully instead of failing.
- Run with `--top-n` and `--hours` tuned to your cadence; a short window with fewer picks reads faster.
- Ask the agent to switch providers only by editing the two documented spots in scripts/digest.ts.
- Keep the config file in place so subsequent runs are one command, not a questionnaire.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
