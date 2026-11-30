---
title: "Design with Intent - Experience Design Suite Setup"
description: "ghaida/intent: 64.0K combined installs. Eighteen UX and design strategy skills plus six agents covering research through engineering handoff."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/intent-skill-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "ux design", "design strategy", "experience design"]
---

# Design with Intent - Setup Guide

**Source:** [ghaida/intent](https://www.skills.sh/ghaida/intent) via skills.sh - 64.0K combined installs across 23 indexed listings; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [ghaida/intent](https://github.com/ghaida/intent) - 282 stars, CC0-1.0 license, branch main, last pushed 2026-11-18; eighteen skills under skills/ (each with a SKILL.md, several with references/), six agents under agents/, plus a Cursor rules set, a Claude plugin manifest, and an Astro documentation site under docs/.

**Category:** Design - eighteen UX and design strategy skills plus six specialist agents

**Quality Tier:** 🟡 Yellow - four sampled skills carry a Snyk Warn and the other sixteen pass all three auditors

The repository ships Design with Intent, a UX and design strategy system of eighteen discipline skills and six specialist agents. The skills.sh index lists 23 listings, but five of them (systems-architect, strategist, handoff-specialist, flow-designer, creative-director) have no in-tree skill counterpart; the other eighteen map one to one to skills/ entries. The README also documents a catalog of 72+ named UX anti-patterns with severity ratings and regulatory context, plus a separate Astro documentation site under docs/.

## Installation

The README offers three install paths. For any Agent Skills-compatible agent:

```bash
npx skills add ghaida/intent --all
```

As a Claude Code plugin:

```bash
/plugin marketplace add ghaida/intent
```

Then open `/plugin` in Claude Code to install. This registers all eighteen skills as slash commands and all six agents as subagents. A manual zip download is also available from the GitHub releases page.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| storytelling | 4,163 | Give design work narrative structure with four canonical patterns for decks, journeys, and strategy. |
| journey | 3,762 | Design user-facing experiences end to end: task flows, multi-step workflows, navigation, onboarding, checkout, dashboards. |
| intent | 3,742 | Set project context, route to specialized skills, and load foundational UX knowledge and the anti-pattern catalog. |
| organize | 3,735 | Structure information architecture: navigation patterns, taxonomy, labeling, search and browse, wayfinding. |
| evaluate | 3,712 | Run structured UX evaluation with severity-ranked findings, heuristic evaluation, and anti-pattern detection. |
| articulate | 3,674 | Design the words in a product: labels, instructions, errors, empty states, onboarding copy, voice and tone. |
| include | 3,673 | Treat accessibility as a design discipline: WCAG 2.2, screen reader flow, keyboard navigation, inclusive design. |
| fortify | 3,671 | Harden designs for real-world use: state inventories, error recovery, empty and loading states, edge cases. |
| specify | 3,663 | Package an approved design for the build with one entry page stating what is included and what is left. |
| investigate | 3,660 | Plan and conduct user research: interview scripts, surveys, usability tests, diary studies, synthesis. |
| localize | 3,649 | Adapt experiences across cultures and languages, including RTL design, cultural assumptions, and market compliance. |
| blueprint | 3,646 | Map and redesign the systems behind a product: service blueprints, ecosystem maps, process architecture, dependencies. |
| strategize | 3,643 | Frame design problems before solutions: research synthesis, opportunity sizing, hypotheses, scoping, competitive analysis. |
| measure | 3,642 | Define and track UX success: metrics, measurement frameworks, A/B tests, funnel analysis, ethical measurement. |
| philosopher | 3,631 | A cross-cutting brainstorming mode: expansive exploration, beginner's mind, cross-domain pattern recognition. |
| transpose | 3,627 | Rethink an experience for a new platform or context: mobile, TV, kiosk, voice, cross-device continuity. |
| wireframe | 3,321 | Design screen structure at wireframe fidelity: thumbnails, grayscale wireframes, click-through prototypes. |
| present | 1,365 | Build story-first decks for design reviews, research readouts, and pitches in Slides, PowerPoint, Figma, or reveal.js. |

The remaining 5 indexed listings register 1 install each and have no matching skill directory in the current tree: systems-architect, strategist, handoff-specialist, flow-designer and creative-director.

## Why This Matters for Hermes Agents

Intent is a complete design practice encoded as agent skills, so it is a strong reference for how to decompose a craft into named, routed skills. The entry-point skill (intent) holds the routing logic, the anti-pattern catalog, and the core principles, then hands work to specialists, which is exactly the pattern a multi-skill Hermes profile should copy. The anti-pattern catalog of 72+ named deceptive, addictive, and manipulative patterns with severity ratings and regulatory context is independently valuable as a review checklist. The quality loop of strategize, evaluate, fortify, include, and measure shows how assurance can be layered over a design flow, and the specify skill demonstrates a clean handoff discipline where a design is only handed over once readiness and ethical review pass.

## Usage

| You say | What happens |
|---|---|
| "I don't know what problem we're solving" | strategize frames the problem, sizes the opportunity, and scopes the project. |
| "Design the user experience" | journey, organize, wireframe, and articulate shape the flow, structure, screens, and words. |
| "Does this actually work? For everyone?" | evaluate, fortify, include, and measure assess quality, edge cases, accessibility, and outcomes. |
| "Ready to build" | specify checks readiness, runs the ethical review, and hands over the project's artifacts. |
| "I'm stuck" | philosopher switches to expansive brainstorming mode. |
| "What's the story here?" | storytelling applies one of four narrative structures. |

The six agents combine these skills into specialists: Noor (entry point and presentation), Ember (strategy and research), Wren (experience design), Vigil (quality and resilience), Rune (handoff), and Sage (cross-cutting wisdom). In Claude Code they are invokable as subagents by name.

## Verification

Review the entry-point skill and the README before installing:

```bash
curl -sL https://raw.githubusercontent.com/ghaida/intent/main/skills/intent/SKILL.md
curl -sL https://raw.githubusercontent.com/ghaida/intent/main/README.md
```

Confirm the license and the agent layout:

```bash
curl -sL https://raw.githubusercontent.com/ghaida/intent/main/LICENSE
curl -sL https://raw.githubusercontent.com/ghaida/intent/main/agents/noor.md
```

The tree holds 188 files, of which eighteen are skills/*/SKILL.md entry points; the rest are reference documents, Cursor rules, agent definitions, and the Astro site.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| storytelling | Pass | Pass | Pass |
| journey | Pass | Pass | Pass |
| intent | Pass | Pass | Warn |
| organize | Pass | Pass | Pass |
| evaluate | Pass | Pass | Pass |
| articulate | Pass | Pass | Pass |
| include | Pass | Pass | Pass |
| fortify | Pass | Pass | Pass |
| specify | Pass | Pass | Pass |
| investigate | Pass | Pass | Warn |
| localize | Pass | Pass | Pass |
| blueprint | Pass | Pass | Warn |
| strategize | Pass | Pass | Warn |
| measure | Pass | Pass | Pass |
| philosopher | Pass | Pass | Pass |
| transpose | Pass | Pass | Pass |
| wireframe | Pass | Pass | Pass |
| present | Pass | Pass | Pass |
| systems-architect | Pass | Pass | Pass |
| strategist | Pass | Pass | Pass |

Four sampled skills carry a Snyk Warn: intent, investigate, blueprint, and strategize. No Fail appears among the twenty sampled listings; the other sixteen pass all three auditors, which is why the tier above is Yellow rather than Green. The three listings skills.sh did not sample are handoff-specialist, flow-designer, and creative-director.

## Limitations

- Snapshot data, verified 2026-11-29: 63,984 combined installs across 23 indexed listings; 282 GitHub stars; CC0-1.0; last pushed 2026-11-18. Counts drift over time.
- Five indexed listings (systems-architect, strategist, handoff-specialist, flow-designer, creative-director) have no in-tree skill counterpart, so those install counts sit only on skills.sh.
- skills.sh sampled 20 of the 23 listings; four of those carry a Snyk Warn.
- Seventeen of the eighteen in-tree skills sit between 3,321 and 4,163 installs; present is the outlier at 1,365, so the audience skews toward experienced design practitioners rather than a single broad entry point.
- The repository is large (188 files) because it bundles an Astro documentation site, a Cursor rules set, and per-skill reference assets alongside the skills themselves.

## Related

- [UI Designer Skill - Ship-Ready Frontend Interfaces Setup](/hermes/skills/catalog/ui-designer-skill-setup)
- [Interface Design Skill - Non-Templated Product UI Setup](/hermes/skills/catalog/interface-design-skill-setup)
- [Designer Skills - Design Process Suite Setup](/hermes/skills/catalog/designer-skills-setup)
- [Superdesign Skill - Canvas Design & Inspiration Setup](/hermes/skills/catalog/superdesign-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read skills/intent/SKILL.md first; it is the entry point that sets context and routes to the specialists.
- Install as a Claude Code plugin to get every skill as a slash command and every agent as a subagent.
- Chain the agents for larger projects: Ember to frame, Wren to design, Vigil to assure quality, Rune to hand off.
- Review the four Snyk Warn skills (intent, investigate, blueprint, strategize) before relying on them in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
