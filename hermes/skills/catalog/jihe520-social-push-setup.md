---
title: "Social Push - Social Media Automation Skill Setup"
description: "jihe520/social-push: 0.6K combined installs across 2 listings; one-shot publishing to Xiaohongshu, X, Zhihu, Weibo, WeChat and Juejin."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jihe520-social-push-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "browser automation", "publishing"]
---

# Social Push - Setup Guide

**Source:** [jihe520/social-push](https://www.skills.sh/jihe520/social-push) via skills.sh - 0.6K combined installs across 2 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 554 stars, no LICENSE file, `main` branch, last pushed 2026-06-28, two skills under `skills/` (each with a `SKILL.md`, references and templates), 23 files.
**Category:** Social media publishing automation (Xiaohongshu, X/Twitter, Zhihu, Weibo, WeChat, Juejin)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 2 Pass, 4 Warn, 0 Fail.

jihe520/social-push is a social media publishing skill for AI coding assistants, built on agent-browser to automate posting to Chinese and global social platforms. It wraps a second indexed skill, agent-browser, a browser automation CLI that drives pages without hardcoded selectors by parsing interaction references to keep token usage low.

Publishing is deliberately conservative: the skill stages drafts and waits for user confirmation rather than auto-posting, and it saves login state so a session persists across runs. The README is bilingual (Chinese and English), and the skill supports Xiaohongshu image posts and articles, X/Twitter tweets, Zhihu ideas, Weibo posts, WeChat Official Account articles, Juejin articles and Linux.do posts.

## Installation

Install the prerequisites, then the skill itself:

```bash
npm install -g agent-browser
npx skills add https://github.com/vercel-labs/agent-browser --skill agent-browser
agent-browser install
```

```bash
npx skills add jihe520/social-push
```

Allow remote debugging in Chrome (`chrome://inspect/#remote-debugging`, toggle "Allow remote debugging for this browser instance"), or manually copy the `skills/social-push` directory into your project. Some platforms require a one-time manual login before the saved state can be reused.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| social-push | 389 | One-shot publishing: draft and stage posts to Xiaohongshu, X, Zhihu, Weibo, WeChat and Juejin, then let the user confirm before anything goes live. |
| agent-browser | 191 | Browser automation CLI: navigate pages, fill forms, click buttons, take screenshots, extract data and test web apps. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Social publishing is where brittle automation fails first: platforms change their markup constantly, and selector-based scripts break on the next redesign. social-push sidesteps this by pairing agent-browser's reference parsing with AI-driven element understanding, so the agent adapts to page changes instead of needing hardcoded selectors.

The staging model matters for production use: the skill saves drafts and requires confirmation, so a Hermes agent cannot silently post on a user's behalf. Login state is saved once and reused, which keeps repeated posting cheap and avoids re-authenticating per run.

Markdown-as-configuration is the extensibility hook: adding a new platform means writing a Markdown workflow file, not a script, so builders can grow the supported platform set without touching the core. For agents that already run browser automation, the bundled agent-browser skill is useful on its own.

## Usage

| You say | What happens |
|---|---|
| "Post this article to Xiaohongshu" | Loads social-push, drafts the post and stages it for confirmation. |
| "Send this as a tweet on X" | Loads social-push and stages a tweet for the X platform. |
| "Open this site and fill out the form" | Loads agent-browser and drives the page to fill and submit the form. |
| "Take a screenshot of this page" | Loads agent-browser and captures the current page. |
| "Draft a WeChat Official Account article" | Loads social-push and stages an article draft. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jihe520/social-push/main/skills/social-push/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jihe520/social-push/main/skills/agent-browser/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read the `# Rules` section of social-push's `SKILL.md` for the configurable parameters.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| social-push | Warn | Pass | Pass |
| agent-browser | Warn | Warn | Warn |

The sample covers 2 of 2 indexed listings, with 2 Pass, 4 Warn and 0 Fail across the three scanners. agent-browser carries a Warn in all three scanners, and social-push carries a Gen Agent Trust Hub Warn, so review both skills.sh security pages before production use. The repo has no LICENSE file.

## Limitations

- Snapshot data, verified 2026-12-26: 580 combined installs across 2 indexed listings; 554 GitHub stars; no LICENSE file; last pushed 2026-06-28. Counts drift over time.
- Publishing depends on agent-browser plus Chromium, and some platforms need a one-time manual login before automation can reuse the saved state.
- The skill stages drafts only; it does not auto-publish, which is by design but limits unattended posting.
- The repo has no LICENSE file, so redistribution terms are unclear.
- The README is bilingual, with the fuller platform list and login guidance in the Chinese section.

## Related

- [Playwright Social Media Automation - API-First, Browser](/hermes/skills/catalog/playwright-social-media-automation-setup)
- [OmniSocials Agent Skills - Social Media Publishing Setup](/hermes/skills/catalog/omnisocials-omnisocials-agent-skills-setup)
- [Upload-Post Skill - Social Media Uploads Setup](/hermes/skills/catalog/upload-post-upload-post-skill-setup)
- [Social AI Team - Social Media Skills Setup](/hermes/skills/catalog/stevenflanagan1-social-ai-team-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the draft before anything publishes; the skill is built to wait for you.
- Connect your own daily-use browser (the default auto-connect) so login state stays stable and safe.
- Use `--headed` to watch the browser while debugging a new platform workflow.
- Add a platform by writing one Markdown workflow in `references/`, not a script.
- Run `agent-browser --help` in the shell for fast hints on available commands.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
