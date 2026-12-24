---
title: "Web Haptics - Mobile Web Feedback Setup"
description: "lochie/web-haptics: 0.9K combined installs across 1 listing; haptic feedback for the mobile web across React, Vue and Svelte."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lochie-web-haptics-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "haptics", "web ui", "mobile web", "interaction"]
---

# Web Haptics - Setup Guide

**Source:** [lochie/web-haptics](https://www.skills.sh/lochie/web-haptics) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 2,877 stars, MIT license, `main` branch, last pushed 2026-12-16, a SKILL.md at the repo root plus the library under `packages/web-haptics/`, 139 files.
**Category:** Web UI haptics and interaction design (mobile-web vibration feedback)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

lochie/web-haptics adds haptic feedback to the mobile web. It is an npm library first, with React, Vue and Svelte bindings, and the repo also ships an agent SKILL.md at the root so coding agents can add haptics to a web app. The library lets a button press or interaction fire a vibration pattern such as "success", giving mobile users tactile confirmation in the browser.

The README covers the React hook, then points to the package README for Vue, Svelte and vanilla examples.

## Installation

The README installs the npm package:

```bash
npm i web-haptics
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add lochie/web-haptics`. The repo also works as an agent skill: the root SKILL.md describes how a coding agent should add haptic feedback to a web app.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web-haptics | 915 | Add haptic feedback (vibration patterns) to mobile-web interfaces in React, Vue or Svelte. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Touch feedback is easy to overlook and hard to get right: the Web Vibration API is small, but choosing when and how strongly to buzz, and wiring it into a framework's event model, is real interaction-design work. This skill gives an agent a ready answer for "add a success buzz to this button" across React, Vue and Svelte, instead of hand-rolling a vibrate call per project.

For builders shipping mobile-first web apps, tactile feedback is one of the details that makes an interface feel native rather than like a webpage. The skill matters because it packages both the API usage and the framework bindings, so a Hermes agent can add consistent haptics without leaving the framework it is already using.

## Usage

| You say | What happens |
|---|---|
| "Add a success haptic to this button" | The agent wires the useWebHaptics hook and triggers the success pattern on click. |
| "Give my form a buzz on invalid input" | The agent adds a haptic trigger to the form's error path. |
| "Add haptics to my Vue app" | The agent uses the Vue binding with the same trigger patterns. |
| "Add haptics to my Svelte app" | The agent uses the Svelte binding from the package README. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lochie/web-haptics/main/SKILL.md | head -12
```

After installing the npm package, confirm it resolves with `npm ls web-haptics`, and note that haptics only fire on devices and browsers that support vibration.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web-haptics | Pass | Pass | Pass |

The single sampled skill carries a clean verdict across all three scanners: 3 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 915 combined installs across 1 indexed listing; 2,877 GitHub stars; MIT; last pushed 2026-12-16. Counts drift over time.
- Feedback depends on the device and browser's vibration support; desktop browsers without the Vibration API will not buzz.
- The README is a library install, not an agent-skill install; the skills.sh listing command is supplied here because the README carries none.
- The Vue, Svelte and vanilla examples live in the package README rather than the top-level README.

## Related

- [UI Craft - Design Engineering System Setup](/hermes/skills/catalog/ui-craft-setup)
- [Design Motion Principles Skill - Motion & Interaction Setup](/hermes/skills/catalog/design-motion-principles-skill-setup)
- [Design Engineering Skills - UI Craft for Agents](/hermes/skills/catalog/agentsorg-design-engineering-setup)
- [IART Web Animation Skills - GSAP and SVG Suite](/hermes/skills/catalog/iart-web-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Trigger haptics on user-initiated events only; browsers require a user gesture for vibration in many cases.
- Pick named patterns like "success" instead of raw durations so the feedback stays consistent across the app.
- Read the package README for the Vue, Svelte and vanilla bindings before wiring a non-React project.
- Keep haptics as an enhancement: the interface must still communicate state visually and in text.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
