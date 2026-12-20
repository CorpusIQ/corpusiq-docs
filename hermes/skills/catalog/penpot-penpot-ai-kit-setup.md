---
title: "Penpot AI Kit - Design Skills for Agents"
description: "penpot/penpot-ai-kit: 2.9K combined installs across 15 listings; 15 skills that design, audit, migrate and sync real Penpot files."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/penpot-penpot-ai-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "design systems", "penpot", "figma migration", "ui design"]
---

# Penpot AI Kit - Setup Guide

**Source:** [penpot/penpot-ai-kit](https://www.skills.sh/penpot/penpot-ai-kit) via skills.sh - 2.9K combined installs across 15 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 144 stars, CC-BY-4.0 license, `main` branch, last pushed 2026-12-19, 16 skills at `skills/<name>/SKILL.md` with references and scripts (309 files).
**Category:** Design systems / Penpot design tools
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 39 Pass, 5 Warn, 1 Fail.

Penpot AI Kit lets an AI assistant work directly inside a real Penpot file while the user stays in control. Instead of writing a fresh prompt for every task, the assistant gets a set of skills and instructions so it handles common workflows more reliably and produces editable Penpot designs with actual tokens, components and layouts rather than flat images.

The kit is content only, with no build step, and is built on Anthropic Agent Skills, Agent Skills Discovery, MCP and Claude Code plugins. It layers 16 in-tree skills, 7 orchestration workflows and brief templates over the Penpot MCP. The 15 indexed skills cover design tokens, components, screens, decks, audits, Figma migration and design-to-code sync.

## Installation

The repo README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add penpot/penpot-ai-kit
```

The README's fastest path is to open the folder in an MCP-capable assistant (Claude Code, Claude Desktop, Cursor, Windsurf, OpenCode or Codex) and say "Install this Penpot AI Kit". The assistant reads `INSTALL.md`, detects your client, asks for remote or local Penpot and an MCP Key, then wires the Penpot MCP and the kit's skills, workflows and brief templates, verifying the live connection before declaring success.

The kit also ships as a Claude Code plugin:

```text
/plugin marketplace add penpot/penpot-ai-kit
/plugin install penpot-ai-kit@penpot-ai-kit
```

For a manual path, generate a Penpot MCP Key at Penpot (Account, Integrations, MCP Key), paste it into a template config from `templates/`, then point your assistant at the folder's `AGENTS.md`. Do not combine the plugin with the Node installer for Claude Code, since the same skills would trigger twice.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| penpot-build-screen | 261 | Design production-grade screens from a brief, section by section, reusing the existing design system. |
| penpot-foundations | 257 | Build and govern the token and library foundation of a design system, including light/dark themes. |
| penpot-component-factory | 241 | Build components with complete variant matrices and all interactive states, fully tokenized. |
| penpot-build-from-code | 227 | Translate existing app code into a Penpot screen bound to the design system. |
| penpot-audit-tokens | 222 | Audit token governance: hardcoded colors, off-grid spacing, orphan tokens and detached parts. |
| penpot-router | 221 | Dispatch any Penpot request to exactly one target skill or workflow without mutating the canvas. |
| penpot-design-to-code-review | 215 | Compare a Penpot design against its code or Storybook and emit a structured drift report. |
| penpot-design-md | 215 | Extract a portable DESIGN.md spec from the file's real tokens, assets and components. |
| penpot-audit-accessibility | 214 | Audit against WCAG 2.1/2.2 AA and produce a severity report; proposes fixes, never auto-applies. |
| penpot-document-handoff | 204 | Document a design for handoff with a hideable annotation layer beside the design. |
| penpot-rename-layers | 199 | Rename layers to semantic HTML element or role names. |
| penpot-migrate | 189 | Migrate a Figma design into Penpot with high fidelity through an intermediate representation. |
| penpot-build-deck | 116 | Design a presentation deck from a brief, slide by slide, wired into a playable flow. |
| penpot-anti-slop | 112 | Opt-in check that keeps designs from looking generically AI-generated. |
| penpot-sync | 27 | Inventory which components exist in Penpot versus code and write a browsable report. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Design work is one of the hardest places to keep an agent on-system, because it is easy for a model to invent a palette or rebuild a component from raw shapes. Penpot AI Kit makes the constraint explicit: it reads the real file's tokens, library components and modes, and instructs the agent to reuse them instead of inventing new ones, so results stay on-brand and editable.

The kit grades its own work. Before declaring a screen done it scores the result on seven design axes (hierarchy, composition, type, color, spacing, content, distinctiveness) against numeric targets and revises weak spots instead of shipping technically correct but bland output. An accessibility audit and a token-governance audit can then gate the same screen in a workflow loop.

For builders, the layering is the interesting part: skills are focused recipes, workflows chain them into multi-step loops (build a screen, then fix it until it passes both accessibility and design quality), and a router reads the request and dispatches to one target. The same repo ships golden evals and a validator so contributors can prove a skill change did not regress the kit.

## Usage

| You say | What happens |
|---|---|
| "Set up a color, spacing and type system for this file" | Builds a clean, themeable token system including light and dark themes. |
| "Create a Button with all its states" | Builds a real component with a complete set of variants, fully tokenized. |
| "Design a dashboard from this brief" | Builds the screen section by section using your existing system, then scores the result. |
| "Build a 12-slide pitch deck from this outline" | Designs the deck slide by slide at 1920x1080 and wires it into a playable flow. |
| "Check this screen for accessibility problems" | Audits contrast, tap-target sizes and headings against WCAG AA and reports issues. |
| "Bring this Figma file into Penpot" | Migrates layout, components and variables with fidelity through an intermediate representation. |
| "Which components are designed but not built?" | Scans Penpot and your code, matches by name, and writes a browsable inventory report. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/penpot/penpot-ai-kit/main/skills/penpot-build-screen/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/penpot/penpot-ai-kit/main/skills/penpot-router/SKILL.md | head -12
```

After installing, ask the assistant to verify the live connection (a read-only probe of your open file) and keep the Penpot browser tab open during work; closing it drops the MCP connection.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| penpot-build-screen | Pass | Pass | Warn |
| penpot-foundations | Pass | Pass | Pass |
| penpot-component-factory | Pass | Pass | Pass |
| penpot-build-from-code | Pass | Pass | Pass |
| penpot-audit-tokens | Pass | Pass | Pass |
| penpot-router | Pass | Pass | Fail |
| penpot-design-to-code-review | Pass | Pass | Warn |
| penpot-design-md | Pass | Pass | Pass |
| penpot-audit-accessibility | Pass | Pass | Pass |
| penpot-document-handoff | Pass | Pass | Pass |
| penpot-rename-layers | Pass | Pass | Pass |
| penpot-migrate | Pass | Pass | Warn |
| penpot-build-deck | Pass | Pass | Warn |
| penpot-anti-slop | Pass | Pass | Warn |
| penpot-sync | Pass | Pass | Pass |

The sample covers 15 of 15 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; five carry a Snyk Warn and penpot-router carries a Snyk Fail, so review that skill's scripts before production use. The kit never prints your MCP Key, writes it only to your client's config, and asks before meaningful canvas changes.

## Limitations

- Snapshot data, verified 2026-12-19: 2,920 combined installs across 15 indexed listings; 144 GitHub stars; CC-BY-4.0 license; last pushed 2026-12-19. Counts drift over time.
- The tree ships 16 skills but only 15 are indexed: penpot-trends has no skills.sh listing yet, so its install count is not captured.
- The kit needs a Penpot MCP connection and an open browser tab on the target file; without the MCP it can only describe workflows.
- CC-BY-4.0 is an attribution license, so keep the attribution when redistributing the kit or adapting its skills.
- Every canvas mutation is gated by modes (suggest, review, autofix); heavier changes always ask for approval, which trades speed for safety.
- Live design-trend research and Figma migration rely on assistant web tools or the Figma MCP being present.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Sumi - UX/UI Design Intelligence Skills Setup Guide](/hermes/skills/catalog/phazurlabs-sumi-setup)
- [Figma Token Sync - Design Token Drift Setup](/hermes/skills/catalog/firebenders-sync-figma-token-skill-setup)
- [Design Taste Skill - Anti-Slop Frontend Design](/hermes/skills/catalog/h3nryprod01-design-taste-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Try it on a duplicate of an important file first, then move to the real file once you trust it.
- Route every request through penpot-router first so the preflight ran and exactly one target skill owns the job.
- Use the brief templates (design-brief, deck-brief, component-spec) for structured inputs; vague asks produce generic output.
- Ask for a preview at each checkpoint and only approve the step you just saw.
- Treat the router's "not sure where to start" path as the default when a request spans build, audit and migrate concerns.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
