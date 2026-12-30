---
title: "Kernel Skills - Cloud Browser Automation Suite Setup"
description: "kernel/skills: 4.8K combined installs across 12 listings; cloud-browser agent skills for the Kernel CLI and TypeScript and Python SDKs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kernel-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "cloud browser", "browser automation", "headless browser"]
---

# Kernel Skills - Setup Guide

**Source:** [kernel/skills](https://www.skills.sh/kernel/skills) via skills.sh - 4.8K combined installs across 12 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 13 stars, MIT license, `main` branch, last pushed 2026-12-26, skills organized as Claude Code and Codex plugins (`plugins/<plugin>/skills/<skill>/SKILL.md`) plus a Grok plugin and a top-level `skills/` dir, 52 files.
**Category:** Cloud browser automation (headless browser control, CLI, SDKs, bot detection, video generation)
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 21 Pass, 9 Warn, 6 Fail.

Kernel Skills is the official skills suite from Kernel, the cloud browser platform, for loading its CLI and SDK skills into coding agents. The indexed listings cover browser automation through the Kernel CLI, the agent-browser and browser-harness integrations, bot detection profiling, site-specific skill creation, and a headless video generation skill that renders smooth MP4s from web scenes.

The suite is notable for spanning the whole cloud browser workflow: managing browsers and profiles, signing in with vault credentials, debugging failed sessions, and building SDK automation in TypeScript or Python. Most skills target one tool each, so an agent loads only what a job needs.

## Installation

The GitHub README documents installation for Claude Code, Codex, Cursor, Grok Build, and any agent. For Claude Code, add the marketplace then install the plugins:

```bash
/plugin marketplace add kernel/skills
/plugin install kernel-cli
/plugin install kernel-sdks
/plugin install generate-video
```

For Codex:

```bash
codex plugin marketplace add kernel/skills
codex plugin add kernel-cli@kernel
codex plugin add kernel-sdks@kernel
codex plugin add generate-video@kernel
```

Any agent can install the whole suite with the skills CLI:

```bash
npx skills add kernel/skills
```

The README also documents a manual path that clones the repository and copies the plugin folders into `~/.claude/skills/`, and notes the Cursor plugin lives in the separate `kernel/cursor-plugin` repository. Before use, install the Kernel CLI with `brew install kernel/tap/kernel` and authenticate with `kernel login` or a `KERNEL_API_KEY`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kernel-agent-browser | 1,793 | Best practices for automating websites with agent-browser pointed at Kernel cloud browsers, including stealth, proxies, profiles, iframes and session cleanup. |
| kernel-cli | 565 | Drive the Kernel CLI to manage cloud browsers, apps, profiles, proxies, login agent connections, API keys and project limits. |
| kernel-typescript-sdk | 471 | Build Kernel browser automation in TypeScript with server-side Playwright or CDP, including profiles, proxies and reliable session cleanup. |
| profile-website-bot-detection | 443 | Profile a website for bot detection vendors with stealth versus non-stealth browsers and check Kernel's config registry for a tested setup. |
| kernel-auth | 424 | Sign in to websites with Kernel vault credentials or a hosted login agent connection and save the signed-in session to a profile. |
| kernel-python-sdk | 417 | Build and debug Python browser automation with the Kernel SDK, covering browser lifecycle, Playwright, CDP, profiles and cleanup. |
| diff-profile-archives | 135 | Compare two Kernel profile snapshots to surface cookie, storage, preference or login differences behind a behavioral bug. |
| debug-browser-session | 134 | Systematically debug a Kernel cloud browser session from its session ID using status, screenshots, VM logs, network state and telemetry. |
| kernel-browser-harness | 133 | Best practices for driving Kernel browsers from browser-use's open-source browser-harness over CDP. |
| generate-video | 118 | Render smooth MP4 videos from web pages by driving headless Chromium over CDP with deterministic frame stepping and ffmpeg. |
| create-agent-site-skill | 104 | Create reusable site-specific skills for automating particular websites with Kernel cloud browsers. |
| kernel-mcp | 32 | Use Kernel cloud browsers through the Kernel MCP server to navigate, sign in, fill forms and check out on websites. |

No indexed listings fall below the table cutoff; all 12 appear above.

## Why This Matters for Hermes Agents

Cloud browsers are the hardest part of agent automation: real sites throw captchas, bot detection, login walls and session crashes. This suite packages the Kernel workflow as task-scoped skills, so a Hermes agent gets the exact command group, credential flow and stop rules instead of inventing them per job. The bot detection skill lets an agent profile a site before committing to a browser path, and the auth skill spells out when a browser is even needed versus a plain API or CLI. The debug skill keeps failed sessions recoverable by reading telemetry that survives session deletion. Builders also get SDK skills for writing their own browser automation in TypeScript or Python with the same lifecycle and cleanup discipline.

## Usage

| You say | What happens |
|---|---|
| "Open this site and check out as a logged-in user" | Loads kernel-cli or kernel-mcp and drives a cloud browser through sign-in, form fill and payment with the vault or login agent connection. |
| "Why did my browser session crash?" | Loads debug-browser-session and walks VM logs, page state and telemetry from the session ID. |
| "Is this site protected by Cloudflare?" | Loads profile-website-bot-detection and compares stealth versus non-stealth browsers to name the anti-bot vendor. |
| "Make a demo video of this dashboard" | Loads generate-video and renders a smooth MP4 by frame-stepping headless Chromium and encoding with ffmpeg. |
| "Build a Python bot for this site" | Loads kernel-python-sdk and scaffolds browser automation with lifecycle and cleanup handling. |
| "Automate my team's internal portal" | Loads create-agent-site-skill and turns the workflow into a reusable site-specific skill. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kernel/skills/main/plugins/kernel-cli/skills/kernel-agent-browser/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/kernel/skills/main/plugins/kernel-cli/skills/kernel-cli/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kernel-agent-browser | Pass | Pass | Fail |
| kernel-cli | Pass | Warn | Fail |
| kernel-typescript-sdk | Pass | Pass | Fail |
| profile-website-bot-detection | Pass | Warn | Warn |
| kernel-auth | Fail | Pass | Fail |
| kernel-python-sdk | Pass | Pass | Fail |
| diff-profile-archives | Pass | Warn | Warn |
| debug-browser-session | Pass | Pass | Warn |
| kernel-browser-harness | Pass | Pass | Pass |
| generate-video | Pass | Pass | Warn |
| create-agent-site-skill | Pass | Pass | Warn |
| kernel-mcp | Pass | Pass | Warn |

The sample covers all 12 indexed listings, with 21 Pass, 9 Warn and 6 Fail across the three scanners. Six Snyk cells fail, concentrated on the SDK and auth skills, and kernel-auth also fails the Gen Agent Trust Hub. Re-check the skills.sh security pages before relying on any of these in production.

## Limitations

- Snapshot data, verified 2026-12-29: 4,769 combined installs across 12 indexed listings; 13 GitHub stars; MIT; last pushed 2026-12-26. Counts drift over time.
- Most browser work needs a Kernel account, plus the Kernel CLI installed and authenticated.
- The kernel-cli plugin bundles several skills, so installing it pulls more than one listing at once.
- generate-video needs Chromium, Node and ffmpeg, and runs without a Kernel account.
- The Cursor plugin lives in a separate repository rather than this one.

## Related

- [Obscura - Headless Browser for AI Agents Setup](/hermes/skills/catalog/h4ckf0r0day-obscura-setup)
- [Browser DevTools Skills - Automation and Debugging Setup](/hermes/skills/catalog/serkan-ozal-browser-devtools-skills-setup)
- [Vibium - Verification Layer for Coding Agents Setup](/hermes/skills/catalog/vibiumdev-vibium-setup)
- [Cua Skills - Computer-Use and Desktop Automation Setup](/hermes/skills/catalog/trycua-cua-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one plugin at a time with `/plugin install <name>`; a short skill list routes more reliably.
- Ask for the result, not the skill name, and let the agent pick the right browser path.
- Pair profile-website-bot-detection with any automation job to choose the browser mode before spending time.
- Keep kernel-mcp connected only when a task needs a real browser session.
- Prefer a dedicated API, CLI or MCP server over a browser when the operation supports it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
