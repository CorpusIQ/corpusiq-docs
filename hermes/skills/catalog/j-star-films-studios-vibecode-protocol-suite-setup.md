---
title: "VibeCode Protocol Suite - Takomi Skills and Workflows Setup"
description: "j-star-films-studios/vibecode-protocol-suite: 2.1K combined installs across 93 listings; protocols, workflows and skills for AI-driven development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/j-star-films-studios-vibecode-protocol-suite-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "orchestration", "workflow", "video", "marketing"]
---

# VibeCode Protocol Suite - Setup Guide

**Source:** [j-star-films-studios/vibecode-protocol-suite](https://www.skills.sh/j-star-films-studios/vibecode-protocol-suite) via skills.sh - 2.1K combined installs across 93 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 28 stars, ISC license, `main` branch, last pushed 2026-12-25, skills nested under `assets/.agent/skills/<suite>/<name>/SKILL.md`, 2,240 files.
**Category:** Multi-suite developer workflow and orchestration toolkit (frontend/UI, video and motion, marketing and SEO, office docs, security, Convex, agent engineering).
**Quality Tier:** 🟠 Orange. 20 of 93 sampled skills, 3 scanners each: 39 Pass, 10 Warn, 11 Fail.

The repository publishes Takomi, a workflow system that packages 160-plus skills across 31 suites as an npm CLI (`takomi`), with plugins for Codex and Pi and skills synced to Claude Code, Codex, Cursor and other harnesses. skills.sh indexes 93 of its listings, from marketing and video skills to office documents, security auditing and the Convex suite.

The top indexed skills are a thin layer over a long tail: google-trends (157), zack-production-suite (111) and youtube-pipeline (101) lead, while most of the 93 listings sit below 30 installs. The suite vendors many well-known upstream skills (Anthropic Office Suite, Remotion, HyperFrames, Convex, Google Stitch), so an agent can pull individual capabilities without adopting the whole orchestration system.

## Installation

Install the CLI globally and run setup:

```bash
npm install -g takomi
takomi setup
```

`takomi setup` scans the machine, lets you pick Pi extensions and IDE skills, previews the install plan, and writes one state file at `~/.takomi/state.json`. Add more skills with `takomi skills` (interactive) or via the external skills CLI with `npx -y skills add https://github.com/JStaRFilms/VibeCode-Protocol-Suite`. The skills.sh listing command is `npx skills add j-star-films-studios/vibecode-protocol-suite`. For a single repository, drop project-local skills with `takomi project init --skills core --yes`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-trends | 157 | Automated Google Trends research via a Node.js CLI; searches YouTube, Web, Images and News for rising or breakout queries. |
| zack-production-suite | 111 | Single entry point for planning and producing Zack D Films-style 3D animated myth-busting shorts, routing each stage to the right internal skill. |
| youtube-pipeline | 101 | Complete YouTube production pipeline from ideation to distribution across Strategy, Packaging, Scripting, Shorts, Production and Repurposing phases. |
| ui-ux-pro-max | 50 | A design guide for web and mobile apps with 50-plus styles, 97 color palettes, 57 font pairings, 99 UX guidelines and 25 chart types. |
| security-audit | 44 | Audits code for security vulnerabilities, verifies auth and payment boundaries, scans for secret leaks and runs pre-deployment checks. |
| stitch | 40 | Google Stitch design platform bundle: design system extraction, prompt enhancement, iterative site building, React conversion and shadcn/ui integration. |
| nextjs-standards | 39 | Coding standards, verification protocols and templates for Next.js App Router projects; auto-loads on Next.js detection. |
| ai-product-photography | 39 | Generates professional AI product photography and commercial images with FLUX, Imagen 3, Grok and Seedream. |
| ai-social-media-content | 37 | Creates AI social content for TikTok, Instagram, YouTube and X with images, video, reels, captions and hashtags. |
| remotion | 33 | Builds videos programmatically in React and TypeScript with Remotion, scaffolding projects and sequencing scenes. |
| component-analysis | 32 | Analyzes a React or TypeScript component for compliance with coding guidelines and suggests improvements. |
| prompt-engineering | 31 | Prompt engineering for LLMs, image and video models: chain-of-thought, few-shot, system prompts and negative prompts. |
| audit-website | 31 | Audits websites for SEO, performance, security and technical issues with 230-plus rules via the squirrelscan CLI. |
| git-worktree | 30 | Manages git worktrees for parallel agent development: create, sync and remove isolated dev environments. |
| agent-recovery | 30 | Recovers an agent stuck in loops, repeating errors or losing context, with session migration and state reset. |

The remaining 78 indexed listings range from 1 to 29 installs.

## Why This Matters for Hermes Agents

The suite's value to a Hermes agent is breadth under one install command: it vendors well-known upstream skills (Anthropic Office Suite, Remotion, HyperFrames, Convex, Google Stitch, Context7) so an agent can pull a single proven capability instead of assembling it from scratch. The orchestration layer adds a lifecycle of modes and workflows with verification gates, useful for builders who want repeatable multi-step project work rather than one-shot prompts.

The install-count curve is a practical signal: the three highest skills are marketing and content tools, while engineering standards and security skills sit mid-range. The long tail, with most listings under 30 installs, means an agent should read a skill's own SKILL.md before depending on it.

For builders running several harnesses, the single `~/.takomi/` store synced to Claude Code, Codex, Cursor and others removes the per-IDE drift problem that otherwise causes an agent to see different skill sets in different shells.

## Usage

| You say | What happens |
|---|---|
| "Plan a new project from scratch" | Runs the genesis workflow to produce a PRD, issues and guidelines. |
| "Research what is trending on YouTube" | Loads google-trends and pulls rising or breakout queries for topic validation. |
| "Make a product demo video in React" | Loads remotion and scaffolds a programmatic video composition. |
| "Audit my site before launch" | Loads audit-website and returns an LLM-optimized health report. |
| "Write a slide deck" | Loads pptx and generates or edits a PowerPoint deck from code. |
| "Recover a stuck agent session" | Loads agent-recovery and migrates state to a fresh session. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/j-star-films-studios/vibecode-protocol-suite/main/assets/.agent/skills/marketing-growth/google-trends/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/j-star-films-studios/vibecode-protocol-suite/main/assets/.agent/skills/security-audit/SKILL.md | head -8
```

After installing, run `takomi skills` to confirm a skill is present, or read its SKILL.md frontmatter for the trigger wording. Listing names can differ from folder names: the indexed zack-production-suite lives at `assets/.agent/skills/zack-d-films-production-suite/SKILL.md`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-trends | Pass | Pass | Warn |
| zack-production-suite | Pass | Pass | Fail |
| youtube-pipeline | Pass | Pass | Warn |
| ui-ux-pro-max | Pass | Pass | Warn |
| security-audit | Pass | Pass | Fail |
| stitch | Pass | Pass | Warn |
| nextjs-standards | Pass | Pass | Warn |
| ai-product-photography | Fail | Pass | Fail |
| ai-social-media-content | Fail | Pass | Warn |
| remotion | Pass | Pass | Fail |
| component-analysis | Pass | Pass | Pass |
| prompt-engineering | Fail | Pass | Warn |
| audit-website | Pass | Pass | Fail |
| git-worktree | Pass | Pass | Pass |
| agent-recovery | Pass | Pass | Fail |
| sync-docs | Pass | Pass | Pass |
| spawn-task | Pass | Pass | Warn |
| seo-ready | Pass | Pass | Pass |
| xlsx | Fail | Pass | Pass |
| twitter-automation | Fail | Warn | Warn |

The sample covers 20 of 93 indexed listings, with 39 Pass, 10 Warn and 11 Fail across the three scanners. Fail cells land in zack-production-suite, security-audit, ai-product-photography, remotion, audit-website and agent-recovery (Snyk) and in ai-product-photography, ai-social-media-content, prompt-engineering, xlsx and twitter-automation (Gen Agent Trust Hub). The other 73 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 2,100 combined installs across 93 indexed listings; 28 GitHub stars; ISC; last pushed 2026-12-25. Counts drift over time.
- Only 20 of the 93 indexed listings carry a sampled security verdict; the rest are unreviewed here.
- The install index can outrun the tree: some indexed names do not match their folder names (zack-production-suite vs zack-d-films-production-suite).
- Most listings sit below 30 installs, so individual skills may lag upstream or change without a tagged release.
- The suite republishes many upstream projects; verify license and provenance per skill before redistribution.

## Related

- [IBL AI Base - Vibe Coding App Skill Suite Setup](/hermes/skills/catalog/iblai-base-setup)
- [Vibe Coding CN - AI Pair Programming Skills Setup](/hermes/skills/catalog/2025emma-vibe-coding-cn-setup)
- [Youtuber Skills - YouTube Creator Workflow Setup](/hermes/skills/catalog/ravsau-youtuber-skills-setup)
- [Code Virtuoso - Skills, Agents and Playbooks for Coding](/hermes/skills/catalog/krzysztofsurdy-code-virtuoso-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one suite at a time with `takomi skills add <name>`; a short skill list routes more reliably.
- Run `takomi doctor --fix` after setup to catch drift between the store and the harnesses.
- Review the install plan from `takomi setup` before running non-interactively with `--yes`.
- For Convex work, install only the Convex sub-skills you need rather than the whole suite.
- Re-check upstream skills (Anthropic, Remotion, Convex) against their own repos, since this suite republishes them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
