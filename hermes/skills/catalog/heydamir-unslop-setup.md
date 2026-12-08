---
title: "Unslop - AI-Looking UI Redesign Skill Setup"
description: "heydamir/unslop: 9.2K combined installs across 1 indexed listing; a Claude skill that turns vibecoded, AI-looking UI into a designed interface."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/heydamir-unslop-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "redesign", "frontend"]
---

# Unslop - Setup Guide

**Source:** [heydamir/unslop](https://www.skills.sh/heydamir/unslop) via skills.sh - 9.2K combined installs across 1 indexed listing; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [heydamir/unslop](https://github.com/heydamir/unslop), 27,600 stars, CC-BY-4.0 license, branch main, last pushed 2026-12-04, not archived. One skill at skills/unslop/SKILL.md; the repo also ships a .claude-plugin/ manifest, a references/ directory (tokens, visuals, signs, effects, cjk, rtl), scripts/ for snapshots and story videos, examples/, and tests.

**Category:** UI redesign and de-slopping for AI-generated frontends.

**Quality Tier:** 🟡 Yellow. 2 Pass, 1 Warn, 0 Fail across 1 sampled skill; unslop carries a Snyk Warn.

unslop is a single-skill repo by Damir Sokolovsky (@heydamir), the author of the Unslopping series on X. The skill turns vibecoded, AI-looking UI into a designed interface with its own character: it first finds the slop (purple gradients, glows, emoji labels, shouty copy, uneven spacing), then sets a direction from the product itself, and fixes the screen pass by pass in the order of spacing, color, icons, copy, type, layout, details, visuals, and motion. It works in whatever the screen is built with (Next.js, React, Vue, Svelte, Tailwind, or plain HTML and CSS) and on dashboards, apps, and landing pages.

It runs as a skill for Claude Code, Codex, and Google Antigravity, and supports a live-site mode where the only input is a URL. When a hero needs a real scene or object, it can generate one through an image service (fal, Replicate, OpenAI images, or Higgsfield) connected as an MCP server, asking before every paid generation. It can also produce a square story video of the screen unslopping itself.

## Installation

For Claude Code, install it as a plugin in every project:

```bash
claude plugin install unslop --marketplace heydamir/unslop
```

On an older Claude Code without --marketplace, the same in two steps:

```bash
claude plugin marketplace add heydamir/unslop
claude plugin install unslop@heydamir
```

For a single project only, run the install from that project's root folder and add --scope local. To turn it on for the whole team, add --scope project instead and commit .claude/settings.json. Each teammate then runs this once in their own copy:

```bash
claude plugin marketplace add heydamir/unslop
claude plugin install unslop@heydamir --scope project
```

Then start a new Claude Code session, or run /reload-plugins in one that is already open.

For Codex, ask it to install the skill from the repo:

```
$skill-installer install https://github.com/heydamir/unslop/tree/main/skills/unslop
```

Or copy it by hand into ~/.agents/skills/ (or .agents/skills/ inside a single project):

```bash
git clone https://github.com/heydamir/unslop
mkdir -p ~/.agents/skills && cp -r unslop/skills/unslop ~/.agents/skills/
```

For Google Antigravity, copy the skill into your skills folder:

```bash
git clone https://github.com/heydamir/unslop
mkdir -p ~/.gemini/config/skills && cp -r unslop/skills/unslop ~/.gemini/config/skills/
```

To snapshot a live site or create a story video, install Playwright and Chromium from the project directory where you run the skill:

```bash
npm install -D playwright
npx playwright install chromium
```

Story videos also require ffmpeg on your PATH.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unslop | 9,168 | Turns vibecoded, AI-looking UI into a designed interface, pass by pass. |

## Why This Matters for Hermes Agents

unslop is a worked example of turning a craft discipline into a review skill: instead of a vague "make it look better", it encodes a concrete sequence of passes (spacing, color, icons, copy, type, layout, details, visuals, motion) that an agent can follow in order. The direction-from-product step is the transferable idea: the skill derives character, world, and signature details from what the product actually is, which prevents the generic templated redesign most agents produce. The live-site mode shows how a review skill can operate on a deployed URL with no code access, which is the shape you want for auditing pages you do not own. It also models a useful safety pattern: it audits and proposes a direction before editing, declines to redesign a screen that is already good, and asks before every paid image generation. For builders, the repo is a compact reference for packaging a single, well-scoped skill with references, scripts, and examples.

## Usage

| You say | What happens |
|---|---|
| /unslop this dashboard | Audits the screen, lists every slop sign, and proposes a direction before editing. |
| /unslop the hero of https://example.com | Runs the skill on a live site using only the URL. |
| /unslop my landing page and make the story video | Fixes the page and renders a sub-10s square before/after video. |
| Clean up the spacing and copy on this screen | Applies the spacing pass, then the copy pass. |
| This screen is already good, what should I refine? | Tells you it is good and suggests small refinements instead of redesigning. |
| Generate a real hero visual for this section | Generates one via an image service after asking before the paid call. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/heydamir/unslop/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/heydamir/unslop/main/skills/unslop/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/heydamir/unslop
```

The README, the unslop SKILL.md, and the skills.sh source page all resolve (the two raw files and the source page return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unslop | Pass | Pass | Warn |

unslop carries a Snyk Warn; 1 of 1 listing was sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 9,168 combined installs across 1 indexed listing; 27,600 GitHub stars; CC-BY-4.0 license; last pushed 2026-12-04. Counts drift over time.
- Live-site snapshot and story-video modes need Playwright plus Chromium (and ffmpeg for video), which are not bundled with the skill.
- Image generation calls an external service (fal, Replicate, OpenAI images, or Higgsfield) as an MCP server; the skill asks before every paid generation.
- A single sampled security verdict with a Snyk Warn; the skill is one author's work and lightly reviewed.
- The whole value rides on one SKILL.md, so there is no broader suite to fall back on.

## Related

- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)
- [Color Expert - Color Science for Design Agents](/hermes/skills/catalog/meodai-color-expert-setup)
- [Inclusive Design Skills - Accessibility Design Setup](/hermes/skills/catalog/inclusive-design-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use --scope project and commit .claude/settings.json for a team install so each teammate only runs the marketplace-add once.
- If another skill already owns the name unslop, invoke /unslop:unslop to reach this one.
- Delete any manual copy in ~/.claude/skills/ or a project's .claude/skills/ before installing the plugin, or the old copy keeps winning.
- Try the two vibecoded screens in examples/ first to see the pass-by-pass output before pointing it at your own UI.
- Install Playwright and ffmpeg in the project directory before using snapshot or story-video mode.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
