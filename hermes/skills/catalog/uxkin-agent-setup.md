---
title: "UXKIN Skills - Real UI References for AI Agents"
description: "uxkin/agent: 1.1K combined installs across 7 listings; real UI references, DESIGN.md and no-slop skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uxkin-agent-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "design systems", "ios"]
---

# UXKIN - Setup Guide

**Source:** [uxkin/agent](https://www.skills.sh/uxkin/agent) via skills.sh - 1.1K combined installs across 7 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 37 stars, MIT license, `main` branch, last pushed 2026-12-22, mixed layout: five skills under `.agents/skills/<name>/SKILL.md` and two under `skills/<name>/SKILL.md`, 72 files.
**Category:** UI/UX design references for coding agents
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 14 Pass, 7 Warn, 0 Fail.

UXKIN gives AI coding agents real UI references to work from instead of AI defaults: a hosted library of 500,000+ real screens, 15k+ website design systems each with a DESIGN.md, and 30k+ UI elements served through an MCP server. The repository ships seven free skills, five under `.agents/skills/` and two under `skills/`, all MIT licensed and usable without an account, plus optional MCP access that requires a UXKIN plan to search.

The skills split between process and reference. `build-ui`, `no-ui-slop`, `ui-from-screenshot`, `ui-states`, and `ios-screens` govern how the agent builds and checks a screen; `design-md` documents a project's real design system; and `uxkin-research` searches the reference library before design decisions. The hosted library is a separate service from the repository.

## Installation

Install all seven skills:

```bash
npx skills add uxkin/agent
```

The five `.agents/skills` entries install with that command; `no-ui-slop` and `uxkin-research` also ship in the Claude, Cursor, and Codex plugins. To search real screens and design systems, connect the hosted MCP server at `https://uxkin.com/mcp` (Streamable HTTP) and sign in with a UXKIN account; searching requires a paid plan.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| no-ui-slop | 178 | Build UI that fits the product instead of generic AI defaults, working from the existing design system and designing every state. |
| ios-screens | 159 | Build native-feeling iPhone screens in SwiftUI, UIKit, React Native, Expo, or Flutter following Apple conventions. |
| ui-from-screenshot | 155 | Turn a screenshot, mockup, or design image into working UI that matches it, built with the project's own components. |
| design-md | 155 | Write or update a DESIGN.md with the colors, type scale, spacing, corners, shadows, and components a project really uses. |
| build-ui | 150 | A step-by-step workflow for UI work that ends with a checked, working result, rendered at phone and desktop sizes. |
| ui-states | 147 | Design and build the states AI-built UI forgets: first use, empty, loading, error, offline, no results, permissions. |
| uxkin-research | 146 | Research how real products handle a screen, flow, or style before designing it. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

A coding agent asked for a settings screen or paywall fills every gap with the most common choices: the same gradients, card grids, and vague copy as everyone else. UXKIN's premise is that the agent should work from how real, shipped products handle the same screen, and from the actual colors, type, and components of real websites. For a builder shipping agent-generated UI, that is a concrete antidote to the generic look.

The seven skills work on their own with no account, which keeps the core value free. The reference layer, `uxkin-research` plus the MCP tools, is what elevates a guess into an evidence-backed decision, and it is gated behind a plan rather than bundled into the skill. An agent can therefore ship the discipline today and add the reference lookups when a plan is justified.

The checklist skills map to the parts of UI work agents skip: rendering at phone and desktop sizes, designing every state, and comparing the result against a screenshot. Those are review behaviors a Hermes agent can apply to its own output, not just to greenfield builds.

## Usage

| You say | What happens |
|---|---|
| "Make this screen look less generic" | Uses no-ui-slop to work from the existing design system and design every state. |
| "Build an iPhone settings screen" | Uses ios-screens to apply navigation, Dynamic Type, dark mode, and 44pt targets. |
| "Turn this screenshot into a working screen" | Uses ui-from-screenshot to measure the image, build with existing components, and compare side by side. |
| "Write a DESIGN.md for this project" | Uses design-md to extract the real colors, type scale, and components and document them. |
| "Add loading and error states to this page" | Uses ui-states to cover the states the screen currently omits. |
| "How do real apps handle subscription cancellation?" | Uses uxkin-research to search real journeys and report what they share. |
| "Build a dashboard end to end" | Uses build-ui to plan, render at phone and desktop sizes, fix, and re-check. |

## Verification

Confirm the skill files exist on the `main` branch before installing. Note the split layout:

```bash
curl -fsSL https://raw.githubusercontent.com/uxkin/agent/main/skills/no-ui-slop/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/uxkin/agent/main/.agents/skills/build-ui/SKILL.md | head -12
```

After installing, confirm the seven skill directories are present under your agent's skills folder, then read each `SKILL.md` frontmatter to verify its trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| no-ui-slop | Pass | Pass | Warn |
| ios-screens | Pass | Pass | Warn |
| ui-from-screenshot | Pass | Pass | Warn |
| design-md | Pass | Pass | Warn |
| build-ui | Pass | Pass | Warn |
| ui-states | Pass | Pass | Warn |
| uxkin-research | Pass | Pass | Warn |

All seven sampled skills pass the Gen Agent Trust Hub and Socket scanners, and every one carries a Snyk Warn. The uniform Snyk Warn is likely a shared dependency or packaging signal rather than a per-skill finding, but confirm the current pages before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 1,090 combined installs across 7 indexed listings; 37 GitHub stars; MIT license; last pushed 2026-12-22. Counts drift over time.
- The real-reference library (screens, journeys, design systems) is a hosted service, not part of the repository; the MIT license covers only the code and text here.
- Searching the reference library requires a paid UXKIN plan; the skills themselves work with no account.
- The split layout means five skills live under `.agents/skills/` and two under `skills/`; keep both paths in mind when copying manually.
- The MCP server receives only the search text, result limit, and sign-in, but review the privacy policy before connecting it to sensitive work.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [ImageGen Skills - Design Images for Coding Agents](/hermes/skills/catalog/imagegen-skills-setup)
- [CC Polymath - Atomic Skills Discovery Setup Guide](/hermes/skills/catalog/rand-cc-polymath-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load no-ui-slop as a standing rule for every UI task, not just design-specific requests.
- Use ui-from-screenshot's side-by-side comparison step; the image-to-code gap is where fidelity breaks.
- Keep a DESIGN.md in each project; it stops agents from inventing new styles per screen.
- Treat the MCP search as optional until a paid plan is justified; the skills deliver value without it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
