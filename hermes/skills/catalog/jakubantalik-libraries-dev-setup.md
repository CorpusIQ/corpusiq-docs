---
title: "Libraries.dev - UI Effects and On-Device Models Setup"
description: "jakubantalik/libraries.dev: 1.4K combined installs; use the Libraries.dev UI effect libraries and on-device models correctly."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jakubantalik-libraries-dev-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "ui effects", "react", "animation", "ui components"]
---

# Libraries.dev - Setup Guide

**Source:** [jakubantalik/libraries.dev](https://www.skills.sh/jakubantalik/libraries.dev) via skills.sh - 1.4K combined installs across 1 indexed listing; surfaced in the December 11, 2026 morning sweep

**GitHub:** [jakubantalik/libraries.dev](https://github.com/jakubantalik/libraries.dev), 5,428 stars, MIT, branch main, last pushed 2026-12-11, not archived. One skill at skills/libraries-dev/SKILL.md with twelve reference files, one per library and model.

**Category:** UI effects and on-device models for coding agents: animated borders, thinking orbs, gooey menus, voice glow, liquid metal, image reveal and more, plus models for magnetic UI, voice position and mood recognition.

**Quality Tier:** 🟠 Community. The single listing carries a Snyk Fail (Gen Agent Trust Hub and Socket both Pass), so it is Orange.

Libraries.dev is a set of high-craft UI libraries and on-device models aimed squarely at coding agents. Nine libraries provide the effects that make an interface feel alive: a beam of light travelling a card's border, orbs that think while a model works, bot avatars with living faces, shapes that merge like liquid, a glow that rises with your voice, brushed metal that catches the light, and an image loader that dissolves a pixel mosaic into a real photo. Each installs from npm and drops into your app as a single component that wraps the element you already have, tuned by props rather than hand-written WebGL.

The single skill wraps that whole surface for an agent. It tells the agent which library fits a need (an AI thinking state, a glowing input border, a voice assistant's ring, a gooey menu, an animated avatar), then drives the install and usage, including the libraries reveal, libraries review and libraries apply commands. Three on-device models (Magnetic UI, Voice position and Mood recognition) let the interface respond to the person using it, and they ship under a separate model license.

## Installation

The skill installs through skills.sh; each library installs from npm:

```bash
npx skills add jakubantalik/libraries.dev
```

```bash
npm install border-beam
```

Swap border-beam for thinking-orbs, bot-avatars, liquid-gooey, voice-glow, metal-fx or img-fx for the other libraries. The README also documents a copy-prompt flow: each library page has a Copy prompt button that pastes the library's full parameter vocabulary into your coding agent, which then installs and wires it in. Each library is standalone with zero runtime dependencies, except Image, which also needs three as a peer dependency.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| libraries-dev | 1,447 | Using the Libraries.dev UI effect libraries and on-device models correctly and finding where they fit in a project. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

For a builder, Libraries.dev removes the temptation to hand-roll an animated UI effect. The libraries ship as single wrapper components tuned by props, so the agent adds a polished thinking state, border glow, voice visualizer or image reveal instead of writing bespoke WebGL that breaks under maintenance. The skill's value is routing: it maps a need (a loading state, a glowing input, an animated avatar) to the right library and drives the install and usage, including the reveal, review and apply commands. Because each library is a standalone component with zero runtime dependencies, the result stays inside the project's existing toolchain. The one thing to weigh before adopting is the security cell: the single listing carries a Snyk Fail, and the three on-device models sit under a separate commercial license, so check both before production use.

## Usage

| You say | What happens |
|---|---|
| Add a thinking state while the model works | Points to thinking-orbs and its loading states. |
| Put a glowing border around this card | Selects border-beam and installs it. |
| Give my chatbot a voice visualizer | Applies voice-glow around the chat input. |
| Animate this bot avatar | Uses bot-avatars with its shapes and states. |
| Show an image loading reveal | Applies img-fx and its pixel mosaic loader. |
| Make this menu feel liquid | Uses liquid-gooey for the merge and morph. |
| Review my project for Libraries.dev effects | Runs the libraries review pass. |

## Verification

```bash
npx skills add jakubantalik/libraries.dev
curl -sL https://raw.githubusercontent.com/jakubantalik/libraries.dev/main/skills/libraries-dev/SKILL.md | head -12
npx skills list
```

The raw SKILL.md path returns 200 (probed 2026-12-11). The references directory holds twelve files, one per library and model.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| libraries-dev | Pass | Pass | Fail |

The single listing carries a Snyk Fail with Gen Agent Trust Hub and Socket both Pass; review the Snyk report before production use.

## Limitations

- Snapshot data, verified December 11, 2026: 1,447 combined installs across 1 indexed listing; 5,428 GitHub stars; MIT; last pushed 2026-12-11. Counts drift over time.
- The single listing carries a Snyk Fail; the headline is unverified beyond the summary, so review the Snyk report before production use.
- The libraries are MIT, but the three on-device models ship under the separate Libraries.dev Model License: free for development and non-commercial apps, with paid tiers for commercial shipping.
- The README documents the npm install for each library and a copy-prompt flow rather than a skill installer, so the skill is installed through skills.sh.
- The libraries target React 18 or newer; thinking-orbs carries React Native and SwiftUI ports that the README says are not yet published.

## Related

- [Magic UI - Animated React Component Skill Setup](/hermes/skills/catalog/magicuidesign-magicui-setup/)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup/)
- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup/)
- [Unslop - AI-Looking UI Redesign Skill Setup](/hermes/skills/catalog/heydamir-unslop-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask the agent to name the effect (border glow, thinking orbs, gooey menu) before it writes any bespoke CSS or WebGL.
- Use the Copy prompt button on a library page to hand the agent the library's full parameter vocabulary in one paste.
- Pass theme="auto" (the default) and let the library follow the app's light or dark mode instead of pinning one.
- Remember the model license: the effect libraries are MIT, but the on-device models are not; check LICENSE-MODEL.md before shipping a model in a commercial app.
- Start with border-beam or thinking-orbs; they are the smallest, most self-contained additions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
