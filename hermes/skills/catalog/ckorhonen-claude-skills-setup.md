---
title: "Ckorhonen Claude Skills - Multi-Domain Agent Suite Setup"
description: "ckorhonen/claude-skills: 6.0K combined installs across 63 listings; curated skills for Claude Code and Codex across development, design, AI and security."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ckorhonen-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "codex", "multi-domain"]
---

# Ckorhonen Claude Skills - Setup Guide

**Source:** [ckorhonen/claude-skills](https://www.skills.sh/ckorhonen/claude-skills) via skills.sh - 6.0K combined installs across 63 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 50 stars, MIT, `main` branch, last pushed 2026-12-01, skills in `skills/<name>/SKILL.md` with per-skill references and scripts, 411 files.
**Category:** Multi-domain agent skills (development, design, AI, security, marketing)
**Quality Tier:** 🟠 Orange. 20 of 63 sampled skills, 3 scanners each: 47 Pass, 11 Warn, 2 Fail.

ckorhonen/claude-skills is a curated personal collection of skills for Claude Code and Codex that extend agent capabilities with specialized knowledge and workflows. It is the broad companion to two tighter packs from the same author (swe-skills and hone-skills, both at cdd.dev/skills), covering development and testing, visual and design, marketing, AI and LLM work, security, infrastructure, graphics, media, Web3, game development, research and meta skill management.

The suite is notable for breadth over depth: video editing with ffmpeg, threat modeling, headless browser automation, CoreML optimization, TUI design, direct mail and App Store copy, plus a skill-finder that installs skills on demand from the claude-plugins.dev registry. Skills originate in part from Impeccable Design and app-store-connect-cli-skills, with attribution in the README.

## Installation

Install any skill with skills.sh:

```bash
npx skills add ckorhonen/claude-skills
npx skills add ckorhonen/claude-skills --skill <skill-name>
```

Or copy a skill folder manually to the agent's skills directory:

```bash
cp -r skills/<skill-name> ~/.claude/skills/
cp -r skills/<skill-name> ~/.codex/skills/
```

The README recommends skills.sh for interactive browsing and selection.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-editor | 241 | ffmpeg editing guidance: transcoding, remuxing, encoding settings, color spaces and quality optimization. |
| skill-finder | 196 | Proactively discover, install and create skills from the claude-plugins.dev registry when a task needs specialized expertise. |
| tui-designer | 156 | Design retro and cyberpunk terminal UIs: CRT effects, neon glow, scanlines, Tuimorphic React, SwiftUI Metal shaders. |
| practical-typography | 149 | Typography guidance based on Butterick's Practical Typography for print and web layout, spacing and font choices. |
| app-marketing-copy | 128 | App Store and Google Play listings: ASO keywords, titles, descriptions, release notes, screenshot captions and promo prompts. |
| security-threat-model | 119 | Repository-grounded threat modeling: trust boundaries, assets, abuse paths and mitigations (STRIDE, PASTA, attacker-goal). |
| ui-design | 117 | Opinionated constraints for better interfaces: Tailwind, motion/react, Radix/Base UI and accessibility. |
| gsplat-optimizer | 113 | Optimize 3D Gaussian Splat scenes for real-time rendering on iOS, macOS and visionOS with Metal. |
| gemini-visual | 111 | UI analysis, design comparison, accessibility audits, color extraction and screenshot-to-code via Gemini multimodal models. |
| markdown-fetch | 107 | Fetch web content as clean Markdown with roughly 80% fewer tokens than raw HTML. |
| freshdesk-api | 106 | Freshdesk helpdesk API for integrations, ticket and contact management, and support automation. |
| direct-mail-strategist | 104 | Direct mail marketing strategy: copywriting, mailer design and measurement with incremental lift analysis. |
| content-trend-researcher | 104 | Research content trends and generate data-driven article outlines from Google Trends, Reddit, LinkedIn, X, Substack and more. |
| brainstorming | 103 | Explore intent, requirements and design through structured dialogue before implementation. |
| systematic-debugging | 103 | Step-by-step debugging for bugs, test failures and unexpected behavior before proposing a fix. |
| llm-advisor | 102 | Consult other LLMs for second opinions on complex bugs, planning and architecture decisions. |
| agent-browser | 102 | Headless browser automation via the agent-browser CLI, with element refs optimized for agent reasoning. |

The remaining 46 indexed listings range from 1 to 101 installs.

## Why This Matters for Hermes Agents

The suite reads as a grab bag of production-agent needs: a way to get a second opinion from another model (llm-advisor), a way to reach the live web as Markdown (markdown-fetch), a way to drive a browser without brittle selectors (agent-browser), and a disciplined debugging and threat-modeling practice. An agent can pull one of these without inheriting the whole collection.

The meta skills are the real differentiator: skill-finder grows the agent's own capability on demand, and continuous-learning watches for repeating patterns and scaffolds new skills. That turns the repo from a static library into a self-extending one.

## Usage

| You say | What happens |
|---|---|
| "Help me debug this test failure" | Runs the systematic step-by-step debugging process before proposing a fix. |
| "Find me a skill for this niche task" | Searches the claude-plugins.dev registry and installs or creates a matching skill. |
| "Threat model this service" | Enumerates trust boundaries, assets, abuse paths and mitigations into a Markdown model. |
| "Get a second opinion on this design" | Consults other LLMs and returns their independent assessments. |
| "Scrape this product catalog" | Drives a headless browser with accessibility trees and element refs. |
| "Review my App Store listing" | Writes ASO keywords, titles, descriptions and screenshot captions. |
| "Give me a retro terminal dashboard" | Builds a Tuimorphic React or SwiftUI Metal interface with CRT effects. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ckorhonen/claude-skills/main/skills/skill-finder/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ckorhonen/claude-skills/main/skills/video-editor/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-editor | Pass | Pass | Pass |
| skill-finder | Fail | Warn | Fail |
| tui-designer | Pass | Pass | Pass |
| practical-typography | Pass | Pass | Pass |
| app-marketing-copy | Pass | Pass | Pass |
| security-threat-model | Pass | Pass | Pass |
| ui-design | Pass | Pass | Pass |
| gsplat-optimizer | Pass | Pass | Pass |
| gemini-visual | Pass | Pass | Warn |
| markdown-fetch | Pass | Warn | Warn |
| freshdesk-api | Pass | Pass | Warn |
| direct-mail-strategist | Pass | Pass | Pass |
| content-trend-researcher | Pass | Pass | Warn |
| brainstorming | Pass | Pass | Pass |
| systematic-debugging | Pass | Pass | Pass |
| llm-advisor | Pass | Pass | Pass |
| agent-browser | Pass | Pass | Warn |
| nano-banana | Warn | Warn | Warn |
| gemini-image-generator | Pass | Pass | Warn |
| autoresearch | Pass | Pass | Pass |

The sample covers 20 of 63 indexed listings. skill-finder carries a Fail on Gen Agent Trust Hub and Snyk plus a Warn on Socket, and nano-banana carries three Warns; the remaining Warns are isolated Snyk or Socket cells. Because skill-finder auto-installs skills from a community registry, treat it with extra care before relying on it in production.

## Limitations

- Snapshot data, verified 2026-12-23: 5,950 combined installs across 63 indexed listings; 50 GitHub stars; MIT; last pushed 2026-12-01. Counts drift over time.
- The sample covers 20 of 63 listings; the other 43 indexed listings carry no skills.sh security verdict.
- The install index outruns the tree: typescript-circular-dependency, nextjs-server-side-error-debugging and prisma-connection-pool-exhaustion live under continuous-learning/examples, and build-macos-apps has no matching directory in the current tree.
- Several skills depend on external services and keys (Gemini, Freshdesk, Poplar, OpenSea, Paperclip, Poke), so they only function with the matching account or token.
- The collection is a personal curation; individual skills vary in maintenance and documentation depth.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Agentara Skills - AI Builder Skill Suite Setup](/hermes/skills/catalog/agentara-skills-setup)
- [Apple Skills - iOS and macOS Development Suite Setup](/hermes/skills/catalog/apple-skills-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install single skills with `--skill <skill-name>` rather than pulling all 63 into every project.
- Reach for llm-advisor when you have been stuck on a bug for a while; it is designed for second opinions, not first attempts.
- Treat skill-finder's auto-install as an opt-in: review any registry skill it pulls before it runs.
- Use markdown-fetch instead of a raw page fetch when a URL needs reading; it returns far fewer tokens.
- Start with the Development and Testing section, which holds the most battle-tested skills in the collection.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
