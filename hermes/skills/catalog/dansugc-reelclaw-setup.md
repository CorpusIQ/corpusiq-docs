---
title: "DansUGC ReelClaw - UGC Reel Production Setup"
description: "dansugc/reelclaw: 0.4K combined installs across 1 listing; UGC reel production engine for short-form video ads."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dansugc-reelclaw-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "ugc", "video ads", "short-form"]
---

# DansUGC ReelClaw - Setup Guide

**Source:** [dansugc/reelclaw](https://www.skills.sh/dansugc/reelclaw) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 157 stars, no LICENSE file, `main` branch, last pushed 2026-12-14, one skill at `plugins/reelclaw/skills/reelclaw/SKILL.md` with `references/` and an `agents/openai.yaml` (15 files).
**Category:** Video / short-form ad production
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

DansUGC ReelClaw makes short-form UGC ads (TikTok, Reels, Shorts) for the product in the current repo. The agent reads the repo to understand the product, finds the demo video, writes TikTok-native hooks, and pairs them with real human creator reactions from the DansUGC library or the user's own footage. It then edits and renders every reel locally with the open-source reelclaw engine (7 templates, TikTok Sans, safe-zone captions), inspects the rendered frames with `reelclaw qa`, and fixes what is off before handing over the file.

ReelClaw 3.0 is built on the reelclaw engine: each repo gets one `./reelclaw-studio/` project with templates, cached media and the `reelclaw-playbook` skill, and this plugin adds the DansUGC layer on top (sign-in, credits, real-creator clips, viral formats, trending music, research and posting). There are no API keys: you log in once with a DansUGC account over OAuth, and editing and rendering stay local and free.

## Installation

Claude Code:

```bash
/plugin marketplace add dansugc/reelclaw
/plugin install reelclaw@dansugc
```

OpenAI Codex:

```bash
codex plugin marketplace add dansugc/reelclaw
codex plugin add reelclaw@dansugc
codex mcp login dansugc
```

Any other agent (Cursor, OpenCode, Gemini CLI and more): add a remote MCP server named dansugc at https://dansugc.com/mcp, then install the skill:

```bash
npx skills add dansugc/reelclaw/plugins/reelclaw/skills/reelclaw -a <agent> -y
```

Sign in once with your DansUGC account (OAuth, browser login). Editing and rendering need Node 22+ and ffmpeg.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| reelclaw | 444 | UGC ad production: TikTok/Reels/Shorts ads from the repo with creator reactions, 7 templates, local render and frame-by-frame QA. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Short-form ad production normally means handing footage and copy to an editor or an external service. ReelClaw keeps the whole loop in the agent and on your machine: read the repo, write the hooks, pick footage, render, inspect, fix, deliver. The agent never leaves your toolchain, and the render engine is deterministic enough to re-cut on a plain-language request like "move the caption up" or "cut on her reaction".

The QA discipline is the part worth copying. The skill renders a draft, runs `reelclaw qa`, inspects every listed frame (hook timing, safe zone, font, cut, audio) and fixes what is off in at most three passes. That is a worked example of an agent verifying its own media output before delivery, which is exactly the bar a Hermes agent should hold for any generated artifact.

The privacy model is also agent-friendly: DansUGC never receives your code, demo or renders; it only sees search queries, the short product description and the purchases you approve.

## Usage

| You say | What happens |
|---|---|
| "Make 3 UGC ads for this app" | The agent reads the repo, writes the brief and hooks, quotes footage, renders and runs QA. |
| "Use the demo in ./demo.mp4" | It uses your demo video as the app footage in the reel. |
| "Move the caption up" | It edits the HyperFrames composition and re-renders locally. |
| "5 more hook variations" | It runs one `reelclaw batch` over the cached media. |
| "Check the render frame by frame" | `reelclaw qa` lists warnings, black or frozen frames and silent audio. |
| "Which formats went viral in my niche?" | It asks DansUGC for viral-format suggestions and maps the pick to a template. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dansugc/reelclaw/main/plugins/reelclaw/skills/reelclaw/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| reelclaw | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. The skill is Pass on the Gen Agent Trust Hub and Socket and carries a Warn on Snyk; there are no Fails.

## Limitations

- Snapshot data, verified 2026-12-18: 444 combined installs across 1 indexed listing; 157 GitHub stars; no LICENSE file; last pushed 2026-12-14. Counts drift over time.
- The repo carries no LICENSE file, so the plugin and skill have no stated license; treat it as community code pending your own review.
- Editing and rendering need Node 22+ and ffmpeg, and the first render downloads headless Chrome (and the first engine add pulls the templates and dependencies), so allow a few minutes once.
- The DansUGC MCP server is OAuth-only; DansUGC API keys do not work on MCP and are for the REST API only.
- Library clips cost credits (11 per clip at snapshot, images 8); editing and rendering are free, and the agent quotes a price and waits for an explicit yes before buying.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Video Use - Edit Videos With Coding Agents](/hermes/skills/catalog/video-use-setup)
- [Claude Animation Skills - 16 Motion Styles Setup](/hermes/skills/catalog/claude-animation-skills-setup)
- [RunComfy Agent Skills](/hermes/skills/catalog/runcomfy-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always render with `--draft` and run `reelclaw qa` before a delivery render; the QA pass catches hook timing, safe-zone and font problems early.
- Keep hook variants as one `reelclaw batch` so the cached media is reused and each variant costs only one render.
- Run `npx reelclaw doctor` inside `reelclaw-studio/` when Node, ffmpeg or Chrome problems appear; it prints what is missing and the install line.
- Edit the plain HyperFrames composition (`reelclaw-studio/reels/<name>.html`) directly for anything the templates do not cover, then re-render.
- The MCP server is OAuth-only; if an old install used an API key, remove the header and re-authenticate rather than debugging a 401.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
