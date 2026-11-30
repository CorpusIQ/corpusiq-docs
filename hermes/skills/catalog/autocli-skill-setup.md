---
title: "AutoCLI Skill - Social and Web CLI Automation"
description: "nashsu/autocli-skill: 3.0K combined installs. CLI automation across 55+ social and web platforms via a reused Chrome login, no API keys."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/autocli-skill-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "web automation", "browser automation", "social platforms"]
---

# AutoCLI Skill - Setup Guide

**Source:** [nashsu/autocli-skill](https://www.skills.sh/nashsu/autocli-skill) via skills.sh - 3.0K combined installs across 2 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** [nashsu/autocli-skill](https://github.com/nashsu/autocli-skill), 938 stars, no license, branch main, last pushed 2026-04-20, not archived. The repo is two files at the root: README.md and SKILL.md.

**Category:** Web Automation - reach many social and web platforms through a CLI reusing an existing Chrome login session, no API keys.

**Quality Tier:** 🟠 both sampled listings fail Gen Agent Trust Hub and Snyk, while Socket warns.

nashsu publishes two listings under the autocli-skill source: the autocli skill and the opencli-rs CLI. The skill wraps AutoCLI, a Rust CLI that turns 55+ major platforms into command-line interfaces by reusing an existing Chrome login session, with no API keys and no re-authentication.

The platform coverage spans social feeds (Twitter/X, Reddit, Bilibili, Weibo, Instagram, TikTok, Facebook), content search (YouTube, Zhihu, Douban, Wikipedia), finance (Yahoo Finance, Xueqiu), and desktop apps (Cursor, Notion, ChatGPT, Discord). Public-mode platforms call their APIs directly, browser-mode platforms need Chrome plus the autocli extension, and desktop-mode targets need the app running.

## Installation

Before installing, have Chrome open and logged in to your target platforms, and install the autocli Chrome extension from GitHub Releases. Then install the skill, either by asking the agent or manually:

```bash
npx skills add https://github.com/nashsu/AutoCLI-skill
```

Or ask the agent to install it for you:

```
Help me install this skill: https://github.com/nashsu/AutoCLI-skill
```

Restart Claude Code to activate the skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| autocli | 1,992 | Reaching 55+ social, web and desktop platforms from the CLI by reusing a Chrome login session |
| opencli-rs | 983 | The Rust rewrite of opencli, a faster CLI core with no runtime dependencies |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The interesting design choice here is what the skill does not do: it does not hold API keys or re-authenticate against every platform. It drives an already-open Chrome session, so the agent inherits whatever login state the human already has. For a Hermes agent builder this is a pragmatic model for reaching sites that have no official API or whose API requires credentials you do not want to hand to a model. The tradeoff is worth spelling out: the agent can act with the user's live, logged-in identity, so scope and safety decisions sit with the operator, not the skill.

The breadth is the second draw. A single 4.7MB Rust binary with zero runtime dependencies exposes 55+ platforms through one uniform CLI, so the same skill covers social feeds, search, finance and desktop apps without a per-platform integration. The public, browser and desktop mode split is also useful: read-only public platforms run without a browser, while write actions such as posting a tweet or commenting on Reddit go through the logged-in session.

## Usage

| You say | What happens |
|---|---|
| "Search YouTube for LLM tutorials" | autocli runs the youtube search command and returns results in a table |
| "Get the top 20 stories on HackerNews" | autocli fetches the HackerNews top list through the public API |
| "What's trending on Twitter right now?" | autocli drives the Chrome session to read the Twitter timeline |
| "Post a tweet: Just discovered Claude Code skills!" | autocli posts to Twitter/X through the logged-in Chrome session |
| "Check AAPL stock price" | autocli runs the Yahoo Finance quote command and returns the current price |
| "What's hot on Bilibili?" | autocli reads Bilibili hot topics through the browser |
| "Search Reddit r/MachineLearning for transformer papers" | autocli queries the subreddit and returns matching posts |

## Verification

Confirm the skill body resolves on the main branch before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/nashsu/autocli-skill/main/SKILL.md
```

The repo is two files at the root, README.md and SKILL.md. Once the CLI is installed, run `autocli doctor` from the troubleshooting section to check browser connectivity.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| autocli | Fail | Warn | Fail |
| opencli-rs | Fail | Warn | Fail |

Across the two sampled skills the three scanners returned 0 Pass, 2 Warn and 4 Fail.

## Limitations

- Snapshot data, verified 2026-11-30: 2,975 combined installs across 2 indexed listings; 938 GitHub stars; no license; last pushed 2026-04-20. Counts drift over time.
- The README lists Apache 2.0 under a License heading, but the repo carries no LICENSE file and skills.sh records no license. Confirm terms before redistributing.
- Browser-mode platforms require Chrome open with the autocli extension loaded and a logged-in session; desktop-mode targets require the app to be running.
- Both sampled skills fail Gen Agent Trust Hub and Snyk on skills.sh, so review the skill body and its security page before production use.
- The skill drives your live Chrome session, so it can act with your logged-in identity on any platform where you are authenticated.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Agent Toolkit - 44 Skills for Coding Agents Setup](/hermes/skills/catalog/agent-toolkit-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Playwright Skill - Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Log in to each target site in Chrome before running browser-mode commands, or the session will not be recognized.
- Keep the autocli Chrome extension loaded and run autocli doctor when browser commands time out.
- Prefer public-mode platforms such as HackerNews, BBC and Wikipedia when you do not want the agent driving a logged-in session.
- The CLI is a single 4.7MB Rust binary with no runtime dependencies, so installs are fast and portable.
- Re-check the skills.sh security pages before production use; the verdicts above are a snapshot from 2026-11-30.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
