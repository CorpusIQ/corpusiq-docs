---
title: "Visual Explainer - HTML Diagrams and Slide Decks Setup"
description: "nicobailon/visual-explainer: 1.1K combined installs across 1 listing; self-contained HTML diagrams, diff reviews and slide decks for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nicobailon-visual-explainer-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "diagrams", "visual explanation", "slide decks"]
---

# Visual Explainer - Setup Guide

**Source:** [nicobailon/visual-explainer](https://www.skills.sh/nicobailon/visual-explainer) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 11,882 stars, MIT license, `main` branch, last pushed 2026-11-25, `plugins/visual-explainer/SKILL.md` with commands, kit, mcp, references and templates, 99 files.
**Category:** Visual explanation / diagram generation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Visual Explainer is an agent skill that turns complex terminal output into self-contained, styled HTML pages: diagrams, architecture overviews, diff and plan reviews, comparison tables, slide decks, animated explainers, and narrated MP4 videos. Where a coding agent defaults to ASCII art and box-drawing tables, this skill generates real typography, dark and light themes, and hand-drawn diagrams that animate and respond to the reader, then opens the result in a browser.

The skill ships a large kit of shared CSS and renderer code, slash commands for each output type, an optional local stdio MCP server, and a best-effort PPTX exporter, but normal use has no build step and no dependency beyond a browser. Output defaults to `~/.agents/diagrams/` and is produced as figure-first pages with four registers (Instrument, Blueprint, Paper, Editorial).

## Installation

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add nicobailon/visual-explainer`.

The README documents per-harness install routes instead. Claude Code uses the marketplace plugin, Pi uses its package installer, and other agents copy the skill directory into their native skills path:

```bash
# Pi
pi install git:github.com/nicobailon/visual-explainer

# Claude Code marketplace
/plugin marketplace add nicobailon/visual-explainer
/plugin install visual-explainer@visual-explainer-marketplace
```

For Antigravity CLI, Codex CLI, OpenCode, and Cursor, clone and copy the canonical directory:

```bash
git clone --depth 1 https://github.com/nicobailon/visual-explainer.git /tmp/visual-explainer
cp -R /tmp/visual-explainer/plugins/visual-explainer ~/.codex/skills/visual-explainer   # example: Codex CLI
rm -rf /tmp/visual-explainer
```

The optional MCP server (`plugins/visual-explainer/mcp/server.mjs`) is local stdio only and exposes prepare and render tools without starting an HTTP listener.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| visual-explainer | 1,065 | Generate self-contained HTML visual explanations for systems, code changes, plans, data, and technical concepts: diagrams, architecture overviews, diff and plan reviews, project recaps, comparison tables, slide decks, animated explainers, and narrated MP4 videos. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The default way a coding agent answers "draw me a diagram" is ASCII art, which collapses past a three-box flowchart, and "compare these requirements" becomes a wall of pipes and dashes that wraps and breaks in the terminal. This skill replaces both with a self-contained HTML page that opens in a browser, with real typography and interactive figures. For a builder whose agent reports to humans, that is a step change in readability.

The skill also handles the cases agents do badly without prompting: state machines drawn from the code itself with the states you forgot and the events that never fire, and tables that auto-render as HTML when an agent is about to dump a complex table to the terminal. Those behaviors are automatic, not opt-in.

The four registers and the theme picker keep the output consistent rather than visually random, and the figure-first layout means the first screen shows the answer as a picture and one sentence. A Hermes agent can reuse this for plan reviews, project recaps, and diff walkthroughs, not just architecture diagrams.

## Usage

| You say | What happens |
|---|---|
| "Draw a diagram of our auth flow" | Generates a hand-drawn SVG diagram page with linked highlighting and opens it in the browser. |
| "Review this diff" | Runs /diff-review to render an architecture comparison with code review in HTML. |
| "Check this plan against the codebase" | Runs /plan-review so each finding shows its evidence and an accept-or-reject fix in the page. |
| "Make a slide deck from this" | Uses /generate-slides (or the --slides flag) to produce a magazine-quality deck. |
| "Draw this state machine from the code" | Runs /state-machine to walk every state and replay the events that never fire. |
| "Verify this document against the code" | Runs /fact-check to check a document's accuracy against actual code. |
| "Compare these two options" | Uses /compare to draw both side by side and return the pick to the agent. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nicobailon/visual-explainer/main/plugins/visual-explainer/SKILL.md | head -12
```

After installing, confirm the `visual-explainer` skill directory is present under your agent's skills path, then read the SKILL.md workflow and design principles before generating output.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| visual-explainer | Pass | Pass | Warn |

The single sampled skill passes the Gen Agent Trust Hub and Socket scanners with one Snyk Warn. The optional MCP server and PPTX and video exporters use small Node dependencies (the video path also needs ffmpeg, Chrome, and playwright-core); treat those optional paths as a larger surface than the core Markdown skill.

## Limitations

- Snapshot data, verified 2026-12-22: 1,065 combined installs across 1 indexed listing; 11,882 GitHub stars; MIT license; last pushed 2026-11-25. Counts drift over time.
- Auto-opening generated pages depends on the harness, browser access, and sandbox rules.
- PPTX export is best-effort and static; the HTML deck remains the source of truth for full fidelity.
- Video export requires ffmpeg, Chrome, and playwright-core installed separately, and narration needs a speech API key.
- The MCP server writes only to its configured output directory and rejects symlinked jail paths, but keep it inside a directory only your user can write.

## Related

- [Guizang PPT Skill - Editorial HTML Slide Decks](/hermes/skills/catalog/guizang-ppt-skill-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)
- [Presentation Skill - Editable PowerPoint Deck Setup](/hermes/skills/catalog/siril9-presentation-skill-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the skill auto-render any table with 4+ rows or 3+ columns instead of pasting it into the terminal.
- Use `--slides` on any scrollable page command to get a deck instead of a long page.
- For portable presentations, add `--pptx` to `/generate-slides` or run the exporter on an existing HTML deck.
- Set `VISUAL_EXPLAINER_WIDTHS=1280` to skip the phone pass when pages are only read on desktop.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
