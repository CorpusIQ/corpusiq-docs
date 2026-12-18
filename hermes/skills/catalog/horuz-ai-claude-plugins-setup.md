---
title: "Horuz Claude Plugins - Dev Tooling Suite Setup"
description: "horuz-ai/claude-plugins: 0.8K combined installs across 12 listings; Claude Code plugins for web dev, docs, maps and AI tooling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/horuz-ai-claude-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "claude code plugins", "web development", "documents", "ai tooling"]
---

# Horuz Claude Plugins - Setup Guide

**Source:** [horuz-ai/claude-plugins](https://www.skills.sh/horuz-ai/claude-plugins) via skills.sh - 0.8K combined installs across 12 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-01-28, skills at `plugins/<plugin>/skills/<name>/SKILL.md` across eight plugins (218 files).
**Category:** Claude Code plugins / development tooling
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 25 Pass, 10 Warn, 1 Fail.

Horuz Claude Plugins is a multi-plugin Claude Code marketplace with eight plugins: nextjs, linear, core, google, docs, website-cloner, laravel and agent-browser. Its twelve skills.sh listings span most of them, from website cloning and Next.js 16 architecture to document handling (docx, pptx, pdf, xlsx), Google Maps, image generation, browser automation and slash-command authoring.

The repo ships a `.claude-plugin/marketplace.json` manifest (name `horuz`, owner Nelson Rosa) that registers the eight plugins, so the suite installs through Claude Code's plugin marketplace. Several skills carry their own references directories and scripts (the docs plugin bundles OOXML schemas and pack/unpack scripts).

## Installation

The repo carries no README, so there are no install commands to quote from one. The skills.sh listing command is:

```bash
npx skills add horuz-ai/claude-plugins
```

Because the root `.claude-plugin/marketplace.json` registers the eight plugins, the suite also installs through Claude Code's plugin marketplace:

```bash
/plugin marketplace add horuz-ai/claude-plugins
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| website-cloner | 537 | Agentic website cloning with pixel-perfect fidelity via four sub-agents (screenshotter, extractor, cloner, qa-reviewer), outputting React and Tailwind. |
| react-google-maps | 50 | Building @vis.gl/react-google-maps maps, markers, places autocomplete, geocoding and drawing tools in React. |
| nano-banana | 34 | AI image generation and editing with Nano Banana (Gemini image models), text rendering and character consistency. |
| nextjs-16-architecture | 32 | Next.js 16 development with Cache Components, feature-based structure and server/client component decisions. |
| linear-method | 32 | Linear's methodology for planning work, creating issues, structuring projects and setting direction. |
| agent-browser | 25 | Browser automation for web testing, form filling, screenshots and data extraction. |
| vercel-ai-sdk-v5 | 24 | Production chatbot patterns with the Vercel AI SDK v5: persistence, generative UI and tool confirmations. |
| slash-commands | 24 | Best practices for creating Claude Code slash commands (frontmatter, dynamic features, patterns). |
| xlsx | 23 | Spreadsheet creation, editing and analysis with formulas, formatting and recalculation. |
| pptx | 23 | Presentation creation, editing and analysis (layouts, comments, speaker notes). |
| pdf | 23 | PDF manipulation: extract text and tables, create, merge, split and fill forms. |
| docx | 23 | Document creation, editing and analysis with tracked changes and comments. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Horuz Claude Plugins bundles a wide set of agent capabilities under one marketplace: document manipulation, spreadsheet and presentation work, Google Maps in React, browser automation and website cloning. For a Hermes agent doing frontend or ops work, that breadth means one install source covers several recurring needs instead of six separate skills.

The website-cloner skill is the notable pattern: it orchestrates four specialized sub-agents (screenshotter, extractor, cloner, qa-reviewer) behind a slash command and emits React components with Tailwind and motion. That sub-agent orchestration is a useful template for any multi-step build task.

The caution is real: website-cloner also carries the suite's only Gen Agent Trust Hub Fail, and the repo ships no README and no LICENSE file, so treat installs as review-first.

## Usage

| You say | What happens |
|---|---|
| "Clone this landing page into React and Tailwind" | website-cloner dispatches screenshotter, extractor, cloner and qa-reviewer sub-agents. |
| "Add a Google Map with autocomplete to my Next.js app" | react-google-maps applies the @vis.gl/react-google-maps patterns. |
| "Generate a logo for this brand" | nano-banana generates the image with Gemini image models. |
| "Set up a Next.js 16 feature with caching" | nextjs-16-architecture applies Cache Components and feature structure. |
| "Fill out this PDF form" | The pdf skill extracts fields, fills them and creates a validation image. |
| "Create a deck from this outline" | The pptx skill builds the presentation from HTML. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/horuz-ai/claude-plugins/main/plugins/website-cloner/skills/website-cloner/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/horuz-ai/claude-plugins/main/plugins/docs/skills/pdf/SKILL.md | head -12
```

After installing, list the marketplace's eight plugins from the `.claude-plugin/marketplace.json` manifest.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| website-cloner | Fail | Warn | Warn |
| react-google-maps | Pass | Pass | Pass |
| nano-banana | Pass | Pass | Warn |
| nextjs-16-architecture | Pass | Warn | Pass |
| linear-method | Pass | Pass | Pass |
| agent-browser | Pass | Pass | Warn |
| vercel-ai-sdk-v5 | Pass | Pass | Warn |
| slash-commands | Pass | Pass | Warn |
| xlsx | Pass | Pass | Pass |
| pptx | Pass | Warn | Pass |
| pdf | Pass | Pass | Pass |
| docx | Warn | Pass | Warn |

The sample covers 12 of 12 indexed listings: 25 Pass, 10 Warn and 1 Fail across the three scanners. website-cloner carries the only Gen Agent Trust Hub Fail (plus two Warns), and docx carries a Gen Agent Trust Hub Warn and a Snyk Warn; several other skills carry a single Snyk or Socket Warn. Review the security pages before production use, especially website-cloner and docx.

## Limitations

- Snapshot data, verified 2026-12-18: 850 combined installs across 12 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2026-01-28. Counts drift over time.
- The repo carries no README and no LICENSE file; install guidance was reconstructed from the `.claude-plugin/marketplace.json` manifest and the skills.sh listing.
- website-cloner, the highest-install listing, carries a Gen Agent Trust Hub Fail and two Warns; it orchestrates sub-agents that fetch and recreate external sites, so review its SKILL.md and sub-agent files before use.
- The twelve indexed listings span most of the marketplace's eight plugins; only the laravel plugin has no skills.sh listing.

## Related

- [Wookstar Claude Plugins - Analytics and Dev Tooling Setup](/hermes/skills/catalog/henkisdabro-wookstar-claude-plugins-setup)
- [Duyet Plugins - Codex and Claude Code Plugin Suite](/hermes/skills/catalog/duyet-codex-claude-plugins-setup)
- [Fusengine Claude Plugins - PHP and JS Plugin Suite Setup](/hermes/skills/catalog/fusengine-claude-plugins-setup)
- [Melodic Software Claude Code Plugins - Marketplace Setup](/hermes/skills/catalog/melodic-claude-code-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review website-cloner's sub-agent files before first use; it is the only listing with a Gen Agent Trust Hub Fail.
- Use the plugin marketplace flow for one-shot installs, and `npx skills add` for individual skills.
- The docs plugin (docx, pptx, pdf, xlsx) is the most self-contained value; install it alone if you only need document handling.
- There is no LICENSE file, so confirm redistribution terms with the maintainer before republishing any part.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
