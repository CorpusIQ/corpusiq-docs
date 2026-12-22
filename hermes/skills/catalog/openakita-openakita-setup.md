---
title: "OpenAkita Skills - Multi-Agent AI Assistant Setup"
description: "openakita/openakita: 6.4K combined installs across 96 listings; an open-source multi-agent AI assistant with 89+ tools and a skill marketplace."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openakita-openakita-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "ai assistant", "automation"]
---

# OpenAkita Skills - Setup Guide

**Source:** [openakita/openakita](https://www.skills.sh/openakita/openakita) via skills.sh - 6.4K combined installs across 96 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 2,042 stars, AGPL-3.0 license, `main` branch, last pushed 2026-09-24, skills vendored under `skills/<name>/SKILL.md` with per-skill `agents/`, `references/` and `scripts/` folders inside a 3,260-file app monorepo.
**Category:** Multi-agent AI assistant / personal automation
**Quality Tier:** 🟡 Yellow. 20 of 96 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

OpenAkita is an open-source, all-in-one multi-agent AI assistant: multiple specialized agents work in parallel, organize into a virtual company, and run tasks across the web, the desktop, files, schedules and six instant-messaging platforms. The skills.sh page for the repo aggregates 96 indexed listings, most of them from skill packs OpenAkita bundles or vendors: the assistant's own skills (smtp-email-sender, skill-creator), the obra/superpowers engineering skills, the openakita/skills ecosystem skills (Tencent, Bilibili, Baidu, Chinese writing), and the jimliu/baoyu-skills image skills.

The assistant is a full product rather than a bare skill pack: 89+ built-in tools, 30+ LLM providers with failover, MCP integration, a six-layer sandbox, and a skill marketplace with one-click install. It ships as a GUI desktop app, a web and mobile client, and a Python CLI.

## Installation

The repo README carries no `npx skills add` line; it installs the assistant itself, and skills are installed through its built-in marketplace:

```bash
pip install openakita[all]    # Install with all optional features
openakita init                # Run setup wizard
openakita                     # Launch interactive CLI
```

The skills.sh listing command is:

```bash
npx skills add openakita/openakita
```

The recommended path is the desktop app from openakita.ai/download; after the onboarding wizard you enter an API key (Anthropic or DeepSeek) and install skills from the in-app Skills panel. A `git clone` plus `pip install -e ".[all]"` works for source installs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| obra/superpowers@brainstorming | 174 | Pre-implementation brainstorming to explore intent, requirements and design before creative work. |
| openakita/skills@tencent-ima | 130 | Tencent IMA notes and knowledge base management: CRUD, file uploads, web links and search. |
| obra/superpowers@systematic-debugging | 126 | Systematic debugging before proposing fixes for bugs, test failures or unexpected behavior. |
| smtp-email-sender | 113 | Send email via SMTP (Gmail, Outlook) with attachments, HTML content and multiple recipients. |
| openakita/skills@bilibili-watcher | 111 | Extract subtitles and transcripts from Bilibili and YouTube videos. |
| obra/superpowers@subagent-driven-development | 111 | Execute implementation plans as independent subagent tasks in the current session. |
| obra/superpowers@writing-skills | 101 | Create, edit and verify skills before deployment. |
| openakita/skills@tencent-news | 99 | Tencent News subscriptions with hot news, briefings, feeds and rankings. |
| obra/superpowers@using-git-worktrees | 98 | Ensure an isolated git worktree exists before feature work or plan execution. |
| obra/superpowers@finishing-a-development-branch | 98 | Decide how to integrate work once implementation is complete and tests pass. |
| jimliu/baoyu-skills@baoyu-image-gen | 93 | AI image generation across OpenAI, Google, Z.AI, MiniMax and other providers. |
| obra/superpowers@writing-plans | 84 | Write implementation plans from a spec before touching code. |
| openakita/skills@chinese-writing | 82 | Enforce modern Chinese writing standards: tone, spacing, punctuation and structure. |
| openakita/skills@file-manager | 78 | File and directory operations: create, read, write, move, search and metadata. |
| openakita/skills@tencent-meeting | 76 | Tencent Meeting lifecycle: create, cancel, attendance, recordings and minutes. |
| openakita/skills@chinese-novelist | 74 | Structured Chinese novel writing with character, plot, dialog and genre guidance. |
| obra/superpowers@test-driven-development | 74 | Test-driven development before writing implementation code. |
| jimliu/baoyu-skills@baoyu-cover-image | 74 | Article cover image generation across palettes, rendering styles and aspects. |
| skill-creator | 74 | Create, edit, optimize and benchmark agent skills, including evals and description tuning. |

The remaining 77 indexed listings range from 47 to 71 installs.

## Why This Matters for Hermes Agents

OpenAkita is the clearest reference for what a bundled-skill distribution looks like at scale: a single skills.sh page that aggregates the host's own skills with vendored third-party packs (obra/superpowers, openakita/skills, jimliu/baoyu-skills). A builder can read the top of the roster and see exactly which third-party skills a product chose to bundle, and at what install volume.

The vendored superpowers skills are worth copying directly: brainstorming, systematic-debugging, test-driven-development and writing-plans encode a disciplined loop of think-then-build that any agent can reuse. The Chinese-ecosystem skills (tencent-ima, tencent-meeting, bilibili-watcher, chinese-writing) show how a vendor wraps local platform APIs as agent skills, each with its own references and scripts folders.

The AGPL-3.0 license and the assistant's six-layer sandbox are the two facts to weigh before adopting: the license is copyleft, and the product's security model (path zoning, confirmation gates, command interception) is designed for its own runtime, not for dropping the skills into a different host.

## Usage

| You say | What happens |
|---|---|
| "Brainstorm a feature before I build it" | Loads the brainstorming skill and walks through intent, requirements and design. |
| "Debug this failing test systematically" | Loads systematic-debugging and proposes a root cause before any fix. |
| "Send this report to the team by email" | Uses smtp-email-sender to compose and send an SMTP email with attachments. |
| "Get the transcript of this Bilibili video" | Uses bilibili-watcher to extract subtitles or a transcript via yt-dlp. |
| "Manage my Tencent IMA knowledge base" | Uses tencent-ima for notes and knowledge base CRUD and search. |
| "Write a Chinese web novel chapter" | Loads chinese-novelist for character, plot and genre guidance. |
| "Generate a cover image for this article" | Uses baoyu-cover-image to produce a cover across palettes and styles. |

## Verification

Confirm the two first-party skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openakita/openakita/main/skills/smtp-email-sender/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/openakita/openakita/main/skills/skill-creator/SKILL.md | head -12
```

Then install the assistant (`pip install openakita[all]`), run `openakita init`, and open the Skills panel to browse and enable skills. Vendored skills live under `skills/<name>/SKILL.md` in the same repo.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| obra/superpowers@brainstorming | not parsed | not parsed | not parsed |
| openakita/skills@tencent-ima | not parsed | not parsed | not parsed |
| obra/superpowers@systematic-debugging | not parsed | not parsed | not parsed |
| smtp-email-sender | Pass | Pass | Pass |
| openakita/skills@bilibili-watcher | not parsed | not parsed | not parsed |
| obra/superpowers@subagent-driven-development | not parsed | not parsed | not parsed |
| obra/superpowers@writing-skills | not parsed | not parsed | not parsed |
| openakita/skills@tencent-news | not parsed | not parsed | not parsed |
| obra/superpowers@using-git-worktrees | not parsed | not parsed | not parsed |
| obra/superpowers@finishing-a-development-branch | not parsed | not parsed | not parsed |
| jimliu/baoyu-skills@baoyu-image-gen | not parsed | not parsed | not parsed |
| obra/superpowers@writing-plans | not parsed | not parsed | not parsed |
| openakita/skills@chinese-writing | not parsed | not parsed | not parsed |
| openakita/skills@file-manager | not parsed | not parsed | not parsed |
| openakita/skills@tencent-meeting | not parsed | not parsed | not parsed |
| openakita/skills@chinese-novelist | not parsed | not parsed | not parsed |
| obra/superpowers@test-driven-development | not parsed | not parsed | not parsed |
| jimliu/baoyu-skills@baoyu-cover-image | not parsed | not parsed | not parsed |
| skill-creator | Pass | Pass | Warn |
| openakita/skills@image-understanding | not parsed | not parsed | not parsed |

The sample covers 20 of 96 indexed listings. Eighteen listings return not parsed on all three scanners; the two that parsed split into 5 Pass and 1 Warn (smtp-email-sender is 3 Pass, skill-creator is Pass, Pass, Warn). The security posture is only partially visible, so treat the vendored third-party skills as community code pending your own review.

## Limitations

- Snapshot data, verified 2026-12-21: 6,381 combined installs across 96 indexed listings; 2,042 GitHub stars; AGPL-3.0 license; last pushed 2026-09-24. Counts drift over time.
- The 96 listings aggregate skills from multiple source repos, not just openakita/openakita: obra/superpowers, openakita/skills and jimliu/baoyu-skills all contribute indexed listings to this page.
- Only 2 of the 20 sampled skills returned parsed security verdicts; the other 18 are not parsed on skills.sh, so the bulk of the roster has no scanner coverage.
- The AGPL-3.0 license is copyleft; bundling or redistributing the skills in a proprietary product carries obligations.
- The README installs the assistant, not a skill pack; the `npx skills add openakita/openakita` command is the skills.sh listing, not a command the README documents.
- The assistant's security model (path zoning, confirmation gates, OS-level sandbox) is designed for its own runtime and does not transfer to a different agent host.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Canghe Skills - AI Content Generation Suite Setup](/hermes/skills/catalog/canghe-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the vendored skill's `skills/<name>/references/` folder before relying on it; several Chinese-platform skills keep API docs there.
- Treat the obra/superpowers and jimliu/baoyu-skills listings as upstream packs; check their own repos for the canonical skill descriptions.
- Install via the desktop app first if you just want the assistant; the CLI `pip install openakita[all]` path is for automation.
- The in-app Skill Marketplace supports GitHub direct install, so you can pull skills from other repos without the skills CLI.
- Remember the license is AGPL-3.0 before redistributing any vendored skill in a closed product.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
