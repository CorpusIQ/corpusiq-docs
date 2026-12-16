---
title: "Leon van Zyl Skills - App Start, Review and Deploy Setup"
description: "leonvanzyl/skills: 1.1K combined installs across 12 listings; web app start, review, and deploy skills plus brand and video helpers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/leonvanzyl-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "web app", "full stack", "video editing"]
---

# Leon van Zyl Skills - Setup Guide

**Source:** [leonvanzyl/skills](https://www.skills.sh/leonvanzyl/skills) via skills.sh - 1.1K combined installs across 12 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 135 stars, no LICENSE file, `main` branch, last pushed 2026-11-26, skills grouped under `skills/` by category (`apps/`, `factories/`, `games/`, `video-editing/`).
**Category:** Full-stack web app delivery / video editing
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 22 Pass, 12 Warn, 2 Fail.

`leonvanzyl/skills` takes a web app from idea to production in three steps: start it, review it, deploy it. Around that core trio sit helper skills for brand kits, a GitHub issue to PR software factory, a browser game pipeline, and several video-editing and YouTube packaging skills.

The three-step core scaffolds a full-stack Next.js app (sign-in, database, landing page, dashboard and legal pages), reviews it against the OWASP Top 10 plus SEO and AI discoverability, and deploys it to Vercel with prerequisites provisioned. Each skill carries a `references/` folder so every component of the stack can be customized.

## Installation

The README installs every skill in the repo with one command:

```bash
npx skills add leonvanzyl/skills
```

Browse first with `npx skills add leonvanzyl/skills --list`, or install a single skill with `npx skills add leonvanzyl/skills --skill <skill-name>`. You can also paste a plain-language instruction into your agent: "Please install the start, review, and deploy an app skills by running `npx skills add leonvanzyl/skills`."

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| start-an-app | 273 | Interview the user about what they want to build, then scaffold a working full-stack web app with sign-in, database, landing page, dashboard and legal pages. |
| review-an-app | 197 | Review an existing web app against the OWASP Top 10, SEO and AI discoverability, and drift between what the app claims and what it does. |
| deploy-an-app | 192 | Put a Next.js app into production on Vercel, provisioning database, storage, jobs and payments and proving the live site works. |
| create-brand-kit | 183 | Run a critique-driven brand-identity process from any starting point through to a complete brand kit and design system. |
| create-upstash-software-factory | 68 | Set up a software factory that turns labelled GitHub issues into reviewed pull requests using coding agents in Upstash Box sandboxes. |
| davinci-resolve-pro-edit | 37 | Professionally edit a long-form YouTube recording in DaVinci Resolve end to end, with hooks, graphics and B-roll. |
| create-video-shorts | 37 | Turn talking-head recordings into finished 9:16 shorts (YouTube Shorts, Reels, TikTok) with captions, graphics, SFX and publishing packages. |
| davinci-resolve-video-edit | 31 | Cut a DaVinci Resolve timeline into a clean foundation edit, removing bad takes, retakes, filler words and noises. |
| build-a-game | 23 | Take a one-line game idea to a finished, polished 3D browser game live on the web through a 10-step pipeline. |
| create-youtube-thumbnails | 22 | No counterpart in the current skills/ tree; the indexed listing has no SKILL.md in the repo. |
| agent-music-video | 22 | Turn a story or product launch into a song and a beat-synced music video delivered as a YouTube-ready package. |
| package-youtube-videos | 4 | Package a YouTube video the way a packaging strategist would, delivering titles, thumbnails and a review page. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

A full-stack app has a lifecycle: start it, review it, deploy it. Naming those three phases as skills means an agent runs a known sequence with handoffs instead of improvising a stack, a security pass and a deploy each time.

The review and deploy skills encode a prove-it discipline: the review checks the app as it stands against the OWASP Top 10 and re-verifies uncertain findings with a command, and the deploy ends by checking the live site rather than taking the deploy's word for it. That is exactly the verification behavior Hermes agents are expected to show.

The customization model is also notable: every component of the stack lives in a references/ file, so switching auth providers or deploy targets is a file edit rather than a rewrite.

## Usage

| You say | What happens |
|---|---|
| "Use the start-an-app skill. I want to build..." | start-an-app interviews you, picks a stack and scaffolds a working Next.js app. |
| "Use the review-an-app skill on this project" | review-an-app reports security, SEO/AI discoverability and drift issues in the app as it stands. |
| "Use the deploy-an-app skill to take this app live" | deploy-an-app provisions prerequisites, sets env vars and deploys to Vercel, then checks the live site. |
| "Use the create-brand-kit skill for my app" | create-brand-kit produces a logomark, wordmark, design system, icons and a guidelines page. |
| "Use the build-a-game skill. I have a game idea..." | build-a-game runs the 10-step pipeline from idea to a deployed 3D browser game. |
| "Make shorts from this recording" | create-video-shorts cuts and packages 9:16 shorts with captions, graphics and publishing copy. |

## Verification

Probe the skills before installing. The core app skills and README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/leonvanzyl/skills/main/skills/apps/start-an-app/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/leonvanzyl/skills/main/skills/apps/review-an-app/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/leonvanzyl/skills/main/skills/apps/deploy-an-app/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/leonvanzyl/skills/main/README.md | head -20
```

Skills live under `skills/<category>/<name>/SKILL.md` with `apps/`, `factories/`, `games/` and `video-editing/` categories. Confirm the skill you want exists in the current tree before wiring it in; one listing (create-youtube-thumbnails) has no counterpart in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| start-an-app | Pass | Warn | Warn |
| review-an-app | Pass | Pass | Pass |
| deploy-an-app | Pass | Pass | Pass |
| create-brand-kit | Pass | Warn | Warn |
| create-upstash-software-factory | Pass | Warn | Warn |
| davinci-resolve-pro-edit | Warn | Warn | Pass |
| create-video-shorts | Fail | Warn | Pass |
| davinci-resolve-video-edit | Pass | Pass | Pass |
| build-a-game | Pass | Pass | Warn |
| create-youtube-thumbnails | Pass | Pass | Warn |
| agent-music-video | Pass | Warn | Pass |
| package-youtube-videos | Pass | Pass | Fail |

The sample covers 12 of 12 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,089 combined installs across 12 indexed listings; 135 GitHub stars; no LICENSE file; last pushed 2026-11-26. Counts drift over time.
- The repo has no LICENSE file, so treat it as source-available rather than under a stated open-source license.
- One indexed listing (create-youtube-thumbnails, 22 installs) has no counterpart in the current skills/ tree, so its SKILL.md cannot be reviewed before install.
- The security sample shows two scanner Fail results (create-video-shorts on the Gen Agent Trust Hub, package-youtube-videos on Snyk), so review those two before production use.
- Several video-editing skills are heavy: create-video-shorts and davinci-resolve-pro-edit ship fonts, model files and sound libraries and depend on local GPU tooling.
- The three-step core targets Next.js and Vercel by default; swap providers via each skill's references/ folder.

## Related

- [PinMe Skills - One-Command Frontend Deploy Setup](/hermes/skills/catalog/glitternetwork-pinme-setup)
- [AI Toolkit - Full-Stack Engineering Skill Suite Setup](/hermes/skills/catalog/c0x12c-ai-toolkit-setup)
- [React Native Community Skills - Upgrade and Strict API Setup](/hermes/skills/catalog/react-native-community-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the three steps in order: start-an-app, review-an-app, deploy-an-app.
- Each skill has a references/ folder; customize auth, database or deploy target by editing the matching file.
- Ask your agent to install via plain language if you prefer not to run the CLI: paste the README's install sentence into the agent.
- Review create-video-shorts and package-youtube-videos against the scanner Fail results before using them in production.
- Since the repo has no LICENSE file, review it before using it in client or commercial work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
