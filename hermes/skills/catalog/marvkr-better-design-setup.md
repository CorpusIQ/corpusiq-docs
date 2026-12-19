---
title: "Better Design - Design Systems and Tokens Setup"
description: "marvkr/better-design: 0.8K combined installs across 1 listing; design tokens, UI principles and accessibility rules for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marvkr-better-design-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "design systems", "ui", "accessibility", "mcp"]
---

# Better Design - Setup Guide

**Source:** [marvkr/better-design](https://www.skills.sh/marvkr/better-design) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 638 stars, MIT license, `main` branch, last pushed 2026-12-09, one skill at `skills/better-design/SKILL.md` alongside a large registry of design systems under `components/` and `registry/` (59,810 files).
**Category:** Design systems and UI guidance
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Better Design is an open-source design MCP server and shadcn/ui registry that hands coding agents the design-system guidance they usually miss. The single indexed skill wraps MCP tools that find a fitting design system, return its tokens and component code ready to install, serve UI and UX principles, find icons from one library, and return accessibility and visual-review rules. It works with Codex, Claude Code, Cursor, VS Code, Devin, Antigravity and other MCP clients.

The repo hosts the agent skill at `skills/better-design` plus component and registry sources under `components/` and `registry/`, with the catalog browsable at better-design.com/design-systems.

## Installation

```bash
npx skills add marvkr/better-design --skill better-design
npx better-design
```

The first installs the agent skill; the second connects Better Design to your coding tools and keeps your existing configuration. Restart your agent after setup. If you have no account, setup creates a free key. If something fails, run `npx better-design doctor` for the fix command, and run `npx better-design review` to check UI code yourself. Each design system is also a shadcn registry:

```bash
npx shadcn@latest add https://better-design.com/registry/cashmere/button.json
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| better-design | 828 | Building, improving and reviewing production interfaces: design systems, UI/UX principles, icons and accessibility checks. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Coding agents usually miss what a design system provides: the tokens, spacing, typography and component code that make an interface coherent. Better Design supplies exactly that context on demand, returning a system's tokens and component code ready to install rather than a description of them. The review-rules tool matters most: it gives the agent accessibility and visual-design checks so it can fix its own output before the user sees it.

Because it is an MCP server, the same capability works across many clients and harnesses, not just one agent. For builders shipping UI, that means design guidance and review are one connection away instead of a set of rules to copy by hand.

## Usage

| You say | What happens |
|---|---|
| "Build a settings page with my project's design system" | find-design-system and get-design-system-kit return the tokens and component code. |
| "Review my UI for accessibility" | get-review-rules returns accessibility and visual-design checks. |
| "Find icons that match my style" | find-icons returns icons from one library for consistency. |
| "How should I space and type this?" | get-ui-principle returns hierarchy, spacing and typography guidance. |
| "Fix my signup flow" | get-ux-principle returns flow, form and error guidance. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/marvkr/better-design/main/skills/better-design/SKILL.md | head -8
```

The MCP connection is established by the `npx better-design` setup step; confirm it with `npx better-design doctor`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| better-design | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. The Gen Agent Trust Hub and Socket return Pass; Snyk returns Warn. The skill is a thin wrapper over the Better Design MCP server, so the server is the surface to review.

## Limitations

- Snapshot data, verified 2026-12-19: 828 combined installs across 1 indexed listing; 638 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- The repo is enormous (59,810 files), mostly from the design-system registries; clones are large.
- The skill is a thin wrapper over the Better Design MCP server, which is required for full function.
- The single skill carries a Snyk Warn; review the server before production use.
- The shadcn registry URLs are external; component quality varies by design system.

## Related

- [StyleSeed Skills - Design Method Engine Setup](/hermes/skills/catalog/bitjaru-styleseed-setup)
- [Skills for Figma - Design Systems, Tokens and A11y Setup](/hermes/skills/catalog/skills-for-figma-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx better-design doctor` first if anything fails; it prints the fix for each problem.
- Browse better-design.com/design-systems before committing to a system.
- Use `npx better-design review` for a quick UI and accessibility check outside the agent.
- Restart your agent after the setup step so the MCP connection is picked up.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
