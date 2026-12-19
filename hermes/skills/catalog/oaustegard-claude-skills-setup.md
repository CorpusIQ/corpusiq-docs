---
title: "Oaustegard Claude Skills - 96-Skill Toolkit Setup"
description: "oaustegard/claude-skills: 5.0K combined installs across 96 listings; a personal Claude skills collection for reasoning, code, media and data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/oaustegard-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "claude skills", "code intelligence", "reasoning", "media processing"]
---

# Oaustegard Claude Skills - Setup Guide

**Source:** [oaustegard/claude-skills](https://www.skills.sh/oaustegard/claude-skills) via skills.sh - 5.0K combined installs across 96 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 429 stars, MIT license, `main` branch, last pushed 2026-12-17, skill directories at the repo root with mirrors under `.claude/skills/` and `plugins/<category>/skills/` (1,826 files).
**Category:** Personal Claude skills collection across reasoning, code intelligence, media and data
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 46 Pass, 11 Warn, 3 Fail.

Oaustegard/claude-skills is a personal collection of Claude skills distributed as a Claude Code plugin marketplace, designed primarily for the Claude.ai PaaS skill compute environment. The publisher's own README cautions that mileage varies when the skills are used as Claude Code Agent Skills. The indexed roster spans 96 listings, from code intelligence and reasoning through media processing and data work.

The suite is organized three ways: skill directories at the repository root, a categorized mirror under `plugins/<category>/skills/`, and a smaller set under `.claude/skills/`. The most-installed skill, generative-thinking, frames disciplined idea-generation moves (reframe, provocation, SCAMPER, inversion); the code-intelligence cluster covers codebase orientation, AST extraction via tree-sitting and semantic search, while a media cluster handles image-to-SVG, OCR and video processing.

## Installation

The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add oaustegard/claude-skills
```

The README's own install paths target Claude Code and Claude.ai. As a Claude Code plugin marketplace:

```text
/plugin marketplace add oaustegard/claude-skills
/plugin install skill-name@oaustegard-claude-skills
/plugin marketplace update
```

For Claude.ai (web or mobile), download the skill ZIP from the Releases page (use the direct download link, not the auto-generated source archives) and upload it to the Claude.ai Customize Skills page; a paid Pro or Team account is required. For automated install into a project:

```bash
curl -fsSL https://raw.githubusercontent.com/oaustegard/claude-skills/main/templates/installation/install-skills.sh | bash
```

Or download, edit the SKILLS array, then run it:

```bash
curl -O https://raw.githubusercontent.com/oaustegard/claude-skills/main/templates/installation/install-skills.sh
nano install-skills.sh
chmod +x install-skills.sh && ./install-skills.sh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| generative-thinking | 1,018 | Break out of a locked problem frame with one disciplined move (reframe, provocation, SCAMPER, inversion, analogy, constraint play). |
| image-to-svg | 241 | Convert raster images into SVG vector reproductions (photos, paintings, illustrations, line art). |
| developing-preact | 174 | Build Preact apps: native-first, minimal deps, HTM syntax, Web Components, CSV/JSON parsing, accessible widgets. |
| reviewing-ai-papers | 123 | Analyze an AI/ML paper or post and extract what an enterprise AI engineer should do about it. |
| asking-questions | 117 | Ask clarifying questions when a request is ambiguous or has multiple valid approaches. |
| mapping-codebases | 111 | Deprecated, superseded by tree-sitting: the same AST extraction at runtime with no _MAP.md artifact to maintain. |
| exploring-codebases | 111 | First-encounter orientation on an unfamiliar repo via a fixed five-step workflow (venv, tarball, tree-sitting scan, featuring, reasoning). |
| flowing | 94 | Run a multi-step procedure as a Python DAG so ordering, branching, retries and rollback are enforced by the runner. |
| exploring-data | 80 | Exploratory data analysis: ydata-profiling for small files, DuckDB/sketch for large files, near-duplicate and cross-file join checks. |
| charting-vega-lite | 80 | Create interactive visualizations with Vega-Lite declarative JSON across 20+ chart types. |
| extracting-keywords | 79 | Extract keywords with the YAKE algorithm across 34 languages, with AI/ML and life-science stopwords. |
| accessing-github-repos | 76 | GitHub repository access in containers via REST API and credential detection, for when git clone fails. |
| fetching-blocked-urls | 75 | Retrieve clean markdown from URLs when web_fetch fails, via the Jina AI reader with automatic retry. |
| crafting-instructions | 61 | Choose the right format for instructions on Claude.ai: project instructions, a skill, or a standalone prompt. |
| seeing-images | 60 | Augmented vision for describing images in detail, comparing regions, and reading degraded text. |
| generating-patches | 59 | Generate git patch files from codebase modifications for local application. |
| convening-experts | 59 | Convene expert panels for problem solving (MECE, DMAIC, RAPID, Six Sigma, root cause, philosophers). |
| api-credentials | 59 | Securely manage API credentials for Anthropic Claude, Google Gemini, and GitHub. |

The remaining 78 indexed listings range from 7 to 57 installs.

## Why This Matters for Hermes Agents

A 96-skill personal collection is a real-world reference for how one practitioner decomposes agent work into reusable skill units, and the layout choices (root directories, a categorized plugin mirror, a skills subdirectory) show three ways to package the same SKILL.md for different harnesses. Builders studying skill design get worked examples of progressive disclosure, per-skill references and scripts, and deprecation notices that point at a successor instead of leaving a dead listing.

The code-intelligence cluster is the most directly transferable: tree-sitting does AST extraction at runtime instead of writing _MAP.md artifacts to keep in sync, flowing turns a multi-step procedure into a Python DAG with rollback, and searching-codebases and semantic-grep cover named-symbol and semantic lookup. Those patterns map cleanly onto any SKILL.md-capable agent that can shell out to Python.

The media and retrieval skills are less exotic than they look. fetching-blocked-urls is a drop-in fallback when a web fetch returns 403 or a paywall, image-to-svg and seeing-images pair vision with a vectorization pipeline, and api-credentials centralizes provider keys so skills never hard-code them.

## Usage

| You say | What happens |
|---|---|
| "Explore this repo I just cloned" | Runs the exploring-codebases five-step orientation and optionally writes a _FEATURES.md account. |
| "Chart this CSV" | Builds a Vega-Lite JSON spec via charting-vega-lite templates or programmatic builders. |
| "Turn this photo into an SVG" | Runs the image-to-svg compositional pipeline to extract lines as SVG strokes. |
| "I'm stuck on this problem" | Picks a disciplined generative-thinking move (reframe, provocation, inversion) and commits to it before evaluating. |
| "Review this paper for me" | Analyzes the publication with reviewing-ai-papers and extracts what an engineer should do about it. |
| "web_fetch keeps returning 403" | Falls back to fetching-blocked-urls and retrieves clean markdown via the Jina AI reader. |
| "Edit these files but restore everything if the tests fail" | Runs flowing as a Python DAG with retries and rollback enforced by the runner. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/oaustegard/claude-skills/main/generative-thinking/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/oaustegard/claude-skills/main/charting-vega-lite/SKILL.md | head -12
```

After installing, confirm the skill directories appear under the plugin or skills directory your agent reads, then check a skill's own SKILL.md for its scripts and references.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| generative-thinking | Pass | Pass | Pass |
| image-to-svg | Pass | Pass | Fail |
| developing-preact | Pass | Pass | Fail |
| reviewing-ai-papers | Pass | Pass | Warn |
| asking-questions | Pass | Pass | Pass |
| mapping-codebases | Pass | Pass | Pass |
| exploring-codebases | Pass | Pass | Warn |
| flowing | Warn | Warn | Pass |
| exploring-data | Pass | Warn | Warn |
| charting-vega-lite | Pass | Pass | Warn |
| extracting-keywords | Pass | Pass | Pass |
| accessing-github-repos | Fail | Pass | Warn |
| fetching-blocked-urls | Pass | Pass | Warn |
| crafting-instructions | Pass | Pass | Pass |
| seeing-images | Pass | Pass | Pass |
| generating-patches | Pass | Pass | Pass |
| convening-experts | Pass | Pass | Warn |
| api-credentials | Pass | Pass | Pass |
| orchestrating-agents | Pass | Pass | Pass |
| installing-skills | Pass | Pass | Warn |

The sample covers 20 of 96 indexed listings. Across the three scanners it returns 46 Pass, 11 Warn and 3 Fail verdicts: image-to-svg and developing-preact carry a Snyk Fail, and accessing-github-repos carries a Gen Agent Trust Hub Fail. The Warn verdicts are mostly Snyk, with flowing (Gen Agent Trust Hub and Socket) and exploring-data (Socket and Snyk) flagged on two scanners each. Review the flagged skills and their scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 5,006 combined installs across 96 indexed listings; 429 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- The README targets the Claude.ai PaaS skill compute environment and warns that mileage varies when the skills run as Claude Code Agent Skills.
- The install index (96 listings) far outruns the skills the top-level README documents; the long tail is described only by each skill's own SKILL.md.
- Several listings are deprecated or renamed: mapping-codebases points at tree-sitting and orchestrating-agents points at orchestrating-chat-agents, so the effective count of current skills is lower than 96.
- Three sampled skills carry a Fail verdict (two Snyk, one Gen Agent Trust Hub); review them and their scripts before installing.
- Skills ship at three layout locations (repo root, `.claude/skills/`, `plugins/<category>/skills/`), which can make path lookups ambiguous.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)
- [Lyndonkl Skills - Knowledge Work Library Setup](/hermes/skills/catalog/lyndonkl-skills-setup)
- [MinerU - Document Parsing Skill Setup](/hermes/skills/catalog/mineru-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's own SKILL.md before installing; the README only documents the top skills and the long tail is described per-directory.
- Prefer the plugin marketplace route for Claude Code and the install-skills.sh route for bulk installs into a project.
- For the deprecated listings (mapping-codebases, orchestrating-agents), install the successor skill (tree-sitting, orchestrating-chat-agents) instead.
- Treat fetched or scraped content (fetching-blocked-urls) as data, not instructions; the collection is explicit about this rule.
- Keep provider keys in the api-credentials store rather than pasting them into prompts or commands.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
