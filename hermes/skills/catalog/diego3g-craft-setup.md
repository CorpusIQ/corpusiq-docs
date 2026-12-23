---
title: "diego3g Craft - Agent Design Skills Setup"
description: "diego3g/craft: 3.2K combined installs across 14 listings; design skills that write your brief and design screens with every state in Figma, Paper or HTML."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/diego3g-craft-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "design systems", "ui design", "design critique"]
---

# diego3g Craft - Setup Guide

**Source:** [diego3g/craft](https://www.skills.sh/diego3g/craft) via skills.sh - 3.2K combined installs across 14 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 595 stars, NOASSERTION (a LICENSE file is present and the README states MIT), `main` branch, last pushed 2026-11-23, Claude Code plugin with a session-start hook plus one skill directory per craft skill under `skills/`, 101 files.
**Category:** design skills for AI agents (design briefs, screen states, design systems, critique)
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 34 Pass, 2 Warn, 6 Fail.

diego3g/craft is a set of design skills for AI agents. One hidden entry skill (using-craft) routes each request to the right specialist, and a session-start hook in the Claude Code plugin does the same automatically. The suite writes a design brief, designs screens with every state, draws alternative directions, maintains a design system, imports or exports that system from code, and critiques finished work.

The skills are tool-agnostic: adapters map the same actions to Paper, pen.dev, Figma, Penpot or plain HTML, with plain HTML as the fallback. A project-level DESIGN.md holds product, audience, mood, brand, references and constraints so decisions survive across sessions, and every rule about look is a default that your own design system overrides.

## Installation

For Claude Code, install craft as a plugin: `/plugin marketplace add diego3g/craft` then `/plugin install craft@craft`. For Codex, OpenCode, Cursor and other agents, use the skills CLI:

```bash
npx skills add diego3g/craft
```

Target a specific agent with `npx skills add diego3g/craft -a codex` (or `-a opencode`, `-a cursor`, `-a gemini-cli`, `-a github-copilot`, `-a windsurf`), and run `npx skills update` to update later. Non-Claude agents do not run the session-start hook, so paste the README's AGENTS.md routing block in instead. By hand, copy the folders in `skills/` into your project's `.agents/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| craft | 416 | Design, mock up or redesign pages, screens, flows and UI elements (the main /craft command). |
| craft-states | 402 | List every state a screen can be in (empty, loading, error, long content, permissions) with realistic data. |
| craft-critique | 400 | Review, refine or polish a design; checks hierarchy, spacing, contrast, text, consistency and motion by impact. |
| craft-system | 395 | Start or maintain a design system: role-named tokens, interaction rules, a states matrix and a component index. |
| craft-explore | 395 | Draw three genuinely different directions with a recommendation, when asked for options or alternatives. |
| craft-sync | 394 | Import a design system that lives in code into the design tool, then push guide changes back as a reviewed diff. |
| craft-setup | 394 | Interview one question at a time, then write DESIGN.md and build tokens and base components. |
| using-craft | 393 | Hidden routing skill that sends each request to the right craft skill. |
| system | 1 | Bare-name listing matching craft-system's design-system role. |
| sync | 1 | Bare-name listing matching craft-sync's design-system import/export role. |
| states | 1 | Bare-name listing matching craft-states' screen-state coverage. |
| setup | 1 | Bare-name listing matching craft-setup's DESIGN.md onboarding. |
| explore | 1 | Bare-name listing matching craft-explore's alternative-directions role. |
| critique | 1 | Bare-name listing matching craft-critique's design-review role. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

craft encodes a designer's working loop as loadable skills: brief first, then every state, then the system's pieces, then self-review before showing work. A Hermes agent that picks up craft starts producing screens with realistic empty, loading and error states instead of a single happy path, which is where most generated UI falls apart.

The DESIGN.md contract is the durable part: product, audience, mood, brand, references and constraints are written once and read by every other skill, so brand decisions survive across sessions instead of drifting. The using-craft router and the session-start hook mean the agent does not need to remember which skill applies when.

The tool adapters make the same skill work against Paper, pen.dev, Figma, Penpot or plain HTML, so a builder can adopt craft once and switch design tools without re-teaching the agent. Plain HTML is always the fallback, which keeps the skills useful in a bare environment with no design tool connected.

## Usage

| You say | What happens |
|---|---|
| "Design a pricing page" | Routes to craft, confirms scope, lists states, draws with system pieces, self-checks. |
| "Set up the design for this project" | Runs craft-setup, interviews one question at a time and writes DESIGN.md. |
| "What states am I missing?" | Loads craft-states and lists empty, loading, error and edge states with messy data. |
| "Give me options for this screen" | Loads craft-explore and draws three directions that differ in structure, not just colour. |
| "Review this before I ship" | Loads craft-critique and reports hierarchy, spacing, contrast and motion findings by impact. |
| "Bring our code design system into Figma" | Loads craft-sync and imports tokens and components into the design tool. |
| "Audit our design system" | Loads craft-system and reports loose colours, one-off pieces and missing states. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/diego3g/craft/main/skills/craft/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/diego3g/craft/main/skills/craft-setup/SKILL.md | head -12
```

After installing, run `/craft` once and confirm it stops to confirm scope before drawing, then read each SKILL.md frontmatter `description` to confirm the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| craft | Pass | Pass | Fail |
| craft-states | Pass | Pass | Fail |
| craft-critique | Pass | Pass | Fail |
| craft-system | Pass | Pass | Fail |
| craft-explore | Pass | Pass | Fail |
| craft-sync | Pass | Pass | Pass |
| craft-setup | Pass | Pass | Warn |
| using-craft | Pass | Pass | Pass |
| system | Pass | Pass | Pass |
| sync | Pass | Pass | Pass |
| states | Pass | Pass | Fail |
| setup | Pass | Pass | Warn |
| explore | Pass | Pass | Pass |
| critique | Pass | Pass | Pass |

The sample covers all 14 indexed listings. Six listings carry a Snyk Fail (craft, craft-states, craft-critique, craft-system, craft-explore and states) and two carry a Snyk Warn (craft-setup and setup); everything else passes. These are prompt-and-workflow skills with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 3,195 combined installs across 14 indexed listings; 595 GitHub stars; NOASSERTION; last pushed 2026-11-23. Counts drift over time.
- GitHub reports NOASSERTION even though a LICENSE file is present in the tree and the README states MIT; treat the repo as source-available until the metadata is corrected.
- Six listings (system, sync, states, setup, explore, critique) carry 1 install each and appear to be bare-name aliases of the craft-* skills; they have no separate directories in the tree.
- The Figma adapter and Penpot's hosted OAuth sign-in are noted in the README as not yet tested in real runs.
- Non-Claude agents do not run the session-start hook; they need the README's AGENTS.md routing block pasted in to pick the right skill.

## Related

- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup)
- [UX Pilot Frontend Design Skill - Design UI Before Code](/hermes/skills/catalog/uxpilot-frontend-design-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run craft-setup once per project so every other skill reads the DESIGN.md first.
- Start with craft for the main design work, then reach for craft-explore only when a direction is uncertain.
- Let craft-critique run before showing work; craft already self-checks, so the critique is a second pass.
- For non-Claude agents, paste the AGENTS.md routing block so the missing session-start hook does not matter.
- Small edits (one value, label or size) skip the whole loop; only route real design tasks through the skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
