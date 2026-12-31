---
title: "AutoByteus Skills - Agent Team Skill Suite Setup"
description: "autobyteus/autobyteus-skills: 0.6K combined installs across 22 listings; reusable agent-team skills from deep research to browser automation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/autobyteus-autobyteus-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "agent teams", "browser automation", "deep research"]
---

# AutoByteus Skills - Setup Guide

**Source:** [autobyteus/autobyteus-skills](https://www.skills.sh/autobyteus/autobyteus-skills) via skills.sh - 0.6K combined installs across 22 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 37 stars, no LICENSE file, `main` branch, last pushed 2026-12-13, one skill per top-level folder (`<skill>/SKILL.md` with references, stages and scripts), 391 files.
**Category:** Agent team skills (browser automation, deep research, content, fine-tuning, prototyping)
**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 49 Pass, 9 Warn, 2 Fail.

autobyteus/autobyteus-skills is the reusable skill library behind AutoByteus, a human-guided, self-improving agent team orchestration platform. Each skill is a folder with a SKILL.md, so Codex and other agents that read skills can use it too; the indexed listings span deep research, browser automation, content management, fine-tuning and product prototyping.

The suite mixes lightweight prompt skills (reflection, content management, Tailscale sharing) with heavier bash-first tools that bundle a CLI and an MCP adapter (browser-automation, video-audio-editing). Several indexed listings have no matching directory in the current tree, and the repo's video-audio-editing skill is not indexed by skills.sh.

## Installation

Each skill is a folder with a `SKILL.md`, so Codex and other agents that read skills can use it directly. The README carries no install command; `npx skills add autobyteus/autobyteus-skills` is the skills.sh listing command.

On the AutoByteus platform the skills ship with agent teams through the desktop app, iPhone/Android apps, or a Docker server from the autobyteus-workspace repository. The browser-automation and video-audio-editing skills bundle a self-provisioning `uv` launcher; video-audio-editing needs `ffmpeg` on PATH.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| infographic-powerpoint-deck | 298 | Create image-based PowerPoint decks by turning article content into a per-slide message plan, generating 16:9 slide images with text baked in, and assembling an images-only .pptx. |
| product-ui-prototyping | 139 | Design and validate product UI behavior as visual state prototypes before coding. |
| software-engineering-workflow-skill | 73 | Run a staged software-engineering delivery loop from bootstrap through implementation to docs sync and handoff (deprecated and frozen 2026-10-25). |
| deep-research-article | 32 | Do deep research and synthesize it into one logically structured article with thesis, argument, evidence, objections and takeaways. |
| computer-use-playbook | 28 | Indexed listing with no matching directory in the current tree; not described in the repository. |
| ux-journey-definition | 22 | Define a practical, story-first product experience before UI prototyping: what users see, what they can do, and how screens transition. |
| emotion-metaphor-image-prompting | 5 | Craft and refine image prompts that turn feelings, idioms and social dynamics into concrete visual metaphors. |
| llm-fine-tuning-skill | 3 | Run a staged LLM fine-tuning workflow from bootstrap through training and validation to handoff. |
| bilingual-author-style-writer | 3 | Write and revise publish-ready Chinese (WeChat) and English (Medium) articles in configurable author styles. |
| web-ui-automation | 2 | Automate web application interfaces by translating browser coordinates into native mouse and keyboard input. |
| tailscale-serve-sharing | 2 | Share a page or server with the user's own devices through Tailscale Serve, tailnet only. |
| skill-optimizer | 2 | Review and improve existing skills in priority order: structure, architecture, grounding, clarity and economy. |
| shell-first-operating-practice | 2 | Foundational shell-first execution practice for agents: orient, inspect, search, edit, execute, automate and verify. |
| reflection | 2 | Learn from past work by tracing feedback to its cause and writing lessons that later runs read. |
| product-prototyping | 2 | Define, build and evolve runnable browser-based product prototypes with Vue 3, Vite, TypeScript and Tailwind. |
| deep-research | 2 | Answer a research question in depth from primary sources and write a sourced brief with confidence and gaps. |
| content-management | 2 | Write, update and restructure content so it stays easy to read and find as it grows. |
| browser-automation | 2 | Operate a local Chrome/Chromium session through the bundled browser CLI for navigation, DOM inspection, screenshots and recordings. |

The remaining 4 indexed listings each sit at 1 install.

## Why This Matters for Hermes Agents

Agent teams that span research, design, engineering and operations need skills that are individually loadable but mutually consistent. This suite packages each capability as its own SKILL.md folder, so a Hermes agent can pull just the browser-automation or deep-research skill for a job instead of loading a monolithic prompt.

The browser and video-audio skills are notable because they bundle a real CLI with tests and a retained thin MCP adapter, which means the capability is executable rather than advisory. The reflection skill closes the loop by writing lessons that later runs read, turning feedback into persistent behavior.

The fine-tuning and software-engineering skills are stage-gated, durable workflows that produce artifacts and support re-entry, which matters for long multi-agent deliveries. The software-engineering-workflow-skill is deprecated and frozen (2026-10-25), so treat it as historical rather than current practice.

## Usage

| You say | What happens |
|---|---|
| "Research this topic and give me a sourced brief" | Loads deep-research and writes findings with sources, dates, confidence and open gaps. |
| "Turn my article into a slide deck" | Loads infographic-powerpoint-deck and produces a 16:9 images-only .pptx with style packs. |
| "Inspect that signed-in page and screenshot it" | Loads browser-automation and drives a live Chrome session with explicit tab IDs and DOM snapshots. |
| "Record what I keep correcting you on" | Loads reflection and writes lessons into the reflections folder for later runs. |
| "Share this dev server with my phone" | Loads tailscale-serve-sharing and adds one Tailscale Serve entry on a free port, tailnet only. |
| "Prototype this product flow before we build it" | Loads product-ui-prototyping and produces state-by-state visual prototypes with a viewer handoff. |
| "Review this skill for redundancy" | Loads skill-optimizer and audits structure, grounding, clarity and economy in priority order. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/autobyteus/autobyteus-skills/main/browser-automation/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/autobyteus/autobyteus-skills/main/deep-research-article/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| infographic-powerpoint-deck | Pass | Pass | Pass |
| product-ui-prototyping | Pass | Warn | Pass |
| software-engineering-workflow-skill | Pass | Pass | Pass |
| deep-research-article | Pass | Pass | Warn |
| computer-use-playbook | Pass | Pass | Warn |
| ux-journey-definition | Pass | Pass | Pass |
| emotion-metaphor-image-prompting | Pass | Pass | Pass |
| llm-fine-tuning-skill | Pass | Pass | Warn |
| bilingual-author-style-writer | Pass | Pass | Pass |
| web-ui-automation | Pass | Pass | Warn |
| tailscale-serve-sharing | Pass | Pass | Warn |
| skill-optimizer | Pass | Pass | Pass |
| shell-first-operating-practice | Pass | Pass | Fail |
| reflection | Pass | Pass | Pass |
| product-prototyping | Pass | Pass | Pass |
| deep-research | Pass | Pass | Warn |
| content-management | Pass | Pass | Pass |
| browser-automation | Pass | Pass | Fail |
| autobyteus-sandboxes | Pass | Pass | Warn |
| autobyteus-computers | Pass | Pass | Warn |

The sample covers 20 of 22 indexed listings, with 49 Pass, 9 Warn and 2 Fail across the three scanners. The two Fail cells land in shell-first-operating-practice and browser-automation (both Snyk); the 9 Warn cells are all Snyk except one Socket (product-ui-prototyping). The other 2 listings were not sampled, and the repository ships no LICENSE file, so check the security pages and terms before relying on it.

## Limitations

- Snapshot data, verified 2026-12-31: 625 combined installs across 22 indexed listings; 37 GitHub stars; no LICENSE file; last pushed 2026-12-13. Counts drift over time.
- Four indexed listings (computer-use-playbook, autobyteus-sandboxes, bilingual-style-article-writer, deep-learning-experiment-workflow-skill) have no matching directory in the current tree.
- The repo's video-audio-editing skill (a bash-first ffmpeg CLI with an MCP adapter) is not indexed by skills.sh, so the listing and the tree do not line up one-to-one.
- The software-engineering-workflow-skill is deprecated and frozen (2026-10-25); current practice lives in the separate autobyteus-agents repository.
- The repository has no top-level LICENSE file; the video-audio-editing subfolder ships its own LICENSE, but repo-wide redistribution terms are unclear.

## Related

- [Agent Workbench Skills - Multi-Agent Orchestration Setup](/hermes/skills/catalog/onsager-ai-agent-workbench-setup)
- [Synapse A2A Skills - Multi-Agent Orchestration Setup](/hermes/skills/catalog/s-hiraoku-synapse-a2a-setup)
- [Paperclip Skills - AI Agent Orchestration Setup](/hermes/skills/catalog/paperclipai-paperclip-setup)
- [DeerFlow Skills - Deep Research Agent Setup](/hermes/skills/catalog/deer-flow-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill folder at a time so a short skill list loads faster and routes more reliably.
- Prefer the bundled CLIs (browser-automation, video-audio-editing) over generic web tools when you need a live, authenticated session or a deterministic edit.
- Treat software-engineering-workflow-skill as historical; for current engineering work use the software engineering team package in autobyteus-agents.
- Confirm the security pages on skills.sh for any listing outside the 20 sampled above before production use.
- The browser and video-audio skills are bash-first and bundle a `uv` launcher; keep `ffmpeg` on PATH for video-audio-editing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
