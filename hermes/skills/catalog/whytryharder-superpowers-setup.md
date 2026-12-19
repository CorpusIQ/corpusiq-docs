---
title: "Superpowers Skills - AI Media and Agent Tools Setup"
description: "whytryharder/superpowers: 658.9K combined installs across 96 listings; AI image, video and avatar generation plus web search via inference.sh."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/whytryharder-superpowers-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "video generation", "browser automation"]
---

# Superpowers Skills - Setup Guide

**Source:** [whytryharder/superpowers](https://www.skills.sh/whytryharder/superpowers) via skills.sh - 658.9K combined installs across 96 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-17, 96 skills spread across `tools/`, `guides/`, `sdk/` and `ui/` directories plus a `.claude-plugin/plugin.json` and `skills.sh.json` (146 files).
**Category:** AI media generation and agent tools
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 38 Pass, 13 Warn, 9 Fail.

whytryharder/superpowers carries the inference.sh skills suite, a large collection of agent skills for AI image, video and avatar generation, LLM calls, web search, browser automation, cloud sandboxes and Python execution. The skills are driven by the inference.sh `belt` CLI and cover a wide surface of media and data work from one installation.

The suite is organized into tools (image, video, audio, LLM, social, utilities, 3D), SDKs (JavaScript, Python), UI components and writing/design/product guides. The README identifies the project as "inference.sh skills" and documents installs under the `inference-sh/skills` name; this listing tracks the same tree as `whytryharder/superpowers`.

## Installation

The README documents the original `inference-sh/skills` install paths. The skills.sh listing command for this source is:

```bash
npx skills add whytryharder/superpowers
```

The README's own install options are a Claude Code plugin (`/plugin install inference-sh`), a whole-suite add (`npx skills add inference-sh/skills`), per-skill adds such as `npx skills add inference-sh/skills@flux-image`, and a manual copy of `tools/* ui/* sdk/* guides/*` into `~/.claude/skills/`. The underlying CLI is inference.sh's `belt`, initialized with `belt login`; run `belt app list` to browse available apps.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ai-image-generation | 99,116 | Generate and edit images with GPT-Image-2.6, FLUX, Gemini, Grok, Seedream and 50+ models via the inference.sh CLI. |
| twitter-automation | 99,115 | Automate Twitter/X posting, likes, retweets, DMs and follows via the inference.sh CLI. |
| ai-avatar-video | 98,976 | Create AI avatar and talking head videos with P-Video-Avatar, OmniHuman, Fabric and ElevenLabs TTS. |
| ai-video-generation | 98,945 | Generate videos with Veo, Seedance, Kling, HappyHorse, Runway and 40+ models via the inference.sh CLI. |
| cloud-sandbox | 55,098 | Spin up isolated Ubuntu 24.04 cloud sandboxes to run untrusted or long-running code off your machine. |
| agent-browser | 24,448 | Browser automation for agents: navigate, click, fill forms, screenshot and record video via inference.sh. |
| web-search | 16,071 | Web search and content extraction with Tavily and Exa via the inference.sh CLI. |
| agent-tools | 16,056 | Run AI apps (image, video, LLM, search, 3D, Twitter) via the inference.sh CLI. |
| python-executor | 15,884 | Execute Python in a sandboxed environment with NumPy, Pandas, Playwright, OpenCV and 100+ libraries. |
| infsh-cli | 15,866 | Run AI apps via the inference.sh CLI: image, video, LLM, search, 3D and Twitter automation. |
| remotion-render | 15,757 | Render React/Remotion TSX components to MP4 video via inference.sh. |
| app-store-screenshots | 8,120 | App Store and Google Play screenshot creation with exact platform specs. |
| storyboard-creation | 8,113 | Film and video storyboarding with shot vocabulary, continuity rules and panel layout. |
| youtube-thumbnail-design | 8,091 | YouTube thumbnail design with dimensions, contrast rules and mobile preview optimization. |
| video-ad-specs | 8,068 | Video ad creation with platform specs for TikTok, Instagram, YouTube, Facebook and LinkedIn. |
| character-design-sheet | 8,042 | Character consistency across AI images with reference sheets and LoRA techniques. |

The remaining 80 indexed listings range from 18 to 8,021 installs.

## Why This Matters for Hermes Agents

Media generation, web research and browser automation are three of the most common things a builder asks an agent to do, and this suite bundles all three behind one CLI. Instead of wiring separate image, video and search APIs, a single install exposes a consistent workflow: pick the app, run it through `belt`, and read back the result.

The breadth is the point. Image skills cover FLUX, GPT-Image, Gemini and 50+ models; video skills cover Veo, Seedance, Kling, Runway and more; the utility skills add a headless browser, a cloud sandbox and a Python executor for the code the agent needs to run. For an agent that has to produce assets, research pages and then act on them, that is a complete loop.

The cloud-sandbox and python-executor skills are the practical highlights for agent work: they move untrusted or long-running code off the local machine into an isolated Ubuntu VM with Python 3.12 and 100+ pre-installed libraries. That turns a fragile local setup into a reproducible remote one.

## Usage

| You say | What happens |
|---|---|
| "Generate three product mockups in different styles" | Uses `ai-image-generation` to run FLUX, GPT-Image or Gemini and returns the images. |
| "Post this thread to X and reply to new mentions" | Uses `twitter-automation` for posting, likes, retweets, DMs and follows. |
| "Create a talking-head explainer video" | Uses `ai-avatar-video` with P-Video-Avatar or OmniHuman plus ElevenLabs TTS. |
| "Render this React component to an MP4" | Uses `remotion-render` to compile TSX into a video with configurable resolution and FPS. |
| "Open this site, fill the form and screenshot it" | Uses `agent-browser` to navigate, click, type and capture via inference.sh. |
| "Run this untrusted script somewhere safe" | Uses `cloud-sandbox` or `python-executor` to execute it in an isolated environment. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/whytryharder/superpowers/main/tools/image/ai-image-generation/SKILL.md | head -5
curl -fsSL https://raw.githubusercontent.com/whytryharder/superpowers/main/tools/utilities/cloud-sandbox/SKILL.md | head -5
```

After installing, run `belt login` and `belt app list` to confirm the CLI is authenticated and can reach the apps the skills call.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ai-image-generation | Pass | Pass | Fail |
| twitter-automation | Pass | Pass | Warn |
| ai-avatar-video | Pass | Pass | Warn |
| ai-video-generation | Pass | Pass | Pass |
| cloud-sandbox | Pass | Pass | Fail |
| agent-browser | Pass | Warn | Warn |
| web-search | Pass | Pass | Warn |
| agent-tools | Fail | Pass | Warn |
| python-executor | Warn | Warn | Warn |
| infsh-cli | Fail | Pass | Warn |
| remotion-render | Pass | Warn | Warn |
| app-store-screenshots | Pass | Pass | Pass |
| storyboard-creation | Pass | Pass | Fail |
| youtube-thumbnail-design | Pass | Pass | Fail |
| video-ad-specs | Pass | Pass | Fail |
| character-design-sheet | Pass | Pass | Pass |
| competitor-teardown | Pass | Pass | Warn |
| product-photography | Pass | Pass | Fail |
| landing-page-design | Pass | Pass | Fail |
| image-to-video | Pass | Pass | Pass |

The sample covers 20 of 96 listings: 38 Pass, 13 Warn and 9 Fail verdicts. The Fail verdicts are two Gen Agent Trust Hub Fails (agent-tools and infsh-cli) and seven Snyk Fails (ai-image-generation, cloud-sandbox, storyboard-creation, youtube-thumbnail-design, video-ad-specs, product-photography and landing-page-design). The skills run remote inference.sh apps and send credentials to those hosts, so read the scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 658,913 combined installs across 96 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- The README carries a MIT license badge but the tree has no LICENSE file, so treat the licensing as unresolved pending your own review.
- The README installs under the original `inference-sh/skills` name; the skills.sh listing tracks it as `whytryharder/superpowers`.
- The skills run against the inference.sh platform and its `belt` CLI, so they need an account and quota; without authentication they can only explain the setup.
- Only 20 of 96 listings have skills.sh security verdicts; the other 76 are unverified by the scanners.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [AgentKit Samples - Volcengine AgentKit Suite Setup](/hermes/skills/catalog/agentkit-samples-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `belt login` first, then `belt app list` to browse the apps before asking the skill to run one.
- Install only what you need with the per-skill form (for example `npx skills add inference-sh/skills@flux-image`) instead of the whole suite.
- Use `cloud-sandbox` to run untrusted or long-running code off your machine rather than on it.
- Keep credentials out of prompts and let `belt login` handle authentication.
- The manual install path copies the full suite; use it only when you want every directory under `tools/`, `ui/`, `sdk/` and `guides/`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
