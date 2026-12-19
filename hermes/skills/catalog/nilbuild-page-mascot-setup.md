---
title: "Page Mascot - Cursor-Tracking Character Setup"
description: "nilbuild/page-mascot: 1.6K combined installs across 1 listing; a cursor-tracking chibi mascot that blinks when poked."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nilbuild-page-mascot-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "ui component", "react", "mascot"]
---

# Page Mascot - Setup Guide

**Source:** [nilbuild/page-mascot](https://www.skills.sh/nilbuild/page-mascot) via skills.sh - 1.6K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 1,460 stars, MIT license, `main` branch, last pushed 2026-09-15, one skill at `skills/page-mascot/SKILL.md` with reference docs and build scripts plus 52 character sprite sets (287 files).
**Category:** Frontend UI component and web mascot
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

page-mascot is an interactive character that watches the cursor and blinks when you poke it. The skill puts a cursor-tracking chibi mascot on a page: a character whose head turns toward the pointer and reacts with a click, built from two 3x3 sprite sheets of nine head directions and nine expressions.

The repo ships 52 drawn characters, each drawable in six styles (colour, ink, sketch, riso, paper and pixel). The skill either wires up an existing character's React component, or draws a new one with an image tool, then builds the two sprite sheets into aligned atlases and verifies the character does not jump between them.

## Installation

Install the npm component:

```bash
npm i page-mascot
```

Install the agent skill:

```bash
npx skills add nilbuild/page-mascot --skill page-mascot --global --yes
```

Then ask your agent to place a character, for example `/page-mascot put the fox on my page`. Drawing a new character needs an image tool: Codex has its own, and Claude Code goes through the OpenAI images API with `export OPENAI_API_KEY=sk-...`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| page-mascot | 1,649 | Put a cursor-tracking chibi mascot on a page: 52 drawn characters, two sprite sheets, React component wiring and a no-jump verify step. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A cursor-tracking mascot is a small touch, but it exercises a real skill: turning a visual asset into a pixel-aligned interactive component. The skill builds the character's two sprite sheets into atlases and verifies they do not jump between frames, which is exactly the kind of detail that breaks a hand-built implementation.

For agents the value is the closed loop. The skill can use an existing character or draw a new one from a description or a photo, generate the nine directions and nine expressions, align them, and place the finished component on the page with two props. That removes the guesswork from a fiddly frontend task.

The component also respects accessibility: it switches off tracking without a fine pointer, honours `prefers-reduced-motion`, and exposes a `label` prop for screen readers. Those are conventions worth copying into any interactive component an agent writes.

## Usage

| You say | What happens |
|---|---|
| "Put the fox on my page" | Downloads the fox sprite sheets into `public/mascots` and wires up the Mascot component. |
| "Draw a chibi otter with chocolate-brown fur" | Generates the directions and expressions, builds the sheets and places the component. |
| "Make one that looks like me" | Draws a mascot from an attached photo. |
| "Use the riso style for this fox" | Re-renders the character in the riso style while keeping alignment. |
| "Verify the character does not jump" | Runs the skill's verify step against the built sprite sheets. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nilbuild/page-mascot/main/skills/page-mascot/SKILL.md | head -5
```

After installing, confirm the npm package resolves with `npm ls page-mascot`, then check that the component renders with the `directions` and `reactions` props pointing at the two downloaded sheets.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| page-mascot | Pass | Pass | Warn |

The single sampled skill carries a Pass on the Gen Agent Trust Hub and Socket, and a Warn on Snyk. Drawing a new character calls the OpenAI images API when used through Claude Code, so review the script's image-tool wiring before running it in a shared environment.

## Limitations

- Snapshot data, verified 2026-12-18: 1,649 combined installs across 1 indexed listing; 1,460 GitHub stars; MIT license; last pushed 2026-09-15. Counts drift over time.
- Drawing a new character needs an image tool (Codex's own, or the OpenAI images API for Claude Code), which is an extra dependency beyond the npm package.
- The skill's sprite build uses Python scripts under `skills/page-mascot/scripts/`, so a full new-character workflow needs a Python runtime with the skill's requirements installed.
- The component is a visual flourish, not a functional control; it does not add site logic beyond the cursor and click reaction.
- The single listing has a Snyk Warn verdict; treat the skill as community code pending your own review.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick a character on the demo page first and download its two sheets, then point the component at them with `directions` and `reactions` props.
- Use the skill's verify step after building sheets; it catches the frame-jump that breaks the effect.
- Reuse the reference prompts in `skills/page-mascot/reference/prompts.md` in any chat UI if you want to draw a character outside an agent.
- Set the `label` prop so a screen reader announces the mascot; the component already honours `prefers-reduced-motion`.
- Draw in a consistent style across all nine directions and expressions so the alignment check passes the first time.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
