---
title: "MattBX shadcn Skills - Discovery and Review Setup"
description: "mattbx/shadcn-skills: 1.5K combined installs across 2 listings; discover existing shadcn/ui components and review custom ones against shadcn patterns."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mattbx-shadcn-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "shadcn", "ui components", "design review"]
---

# MattBX shadcn Skills - Setup Guide

**Source:** [mattbx/shadcn-skills](https://www.skills.sh/mattbx/shadcn-skills) via skills.sh - 1.5K combined installs across 2 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [mattbx/shadcn-skills](https://github.com/mattbx/shadcn-skills), 26 stars, MIT, branch main, last pushed 2026-04-27, not archived. Two skills live under skills/<name>/SKILL.md, each with a references directory, plus a Claude plugin marketplace manifest and a roadmap doc.

**Category:** shadcn/ui component discovery and review for coding agents.

**Quality Tier:** 🟡 Beta. 2 of 2 listings sampled; Gen Agent Trust Hub Pass on both, Socket reports 1 Warn (shadcn-component-discovery), Snyk Pass on both; MIT licensed.

These two skills fix the two most common shadcn/ui failure modes: rebuilding something that already exists, and writing components that drift from the design system. shadcn-component-discovery makes the agent search 30+ community registries before writing any custom UI, so a data table or modal lands as a maintained, registry-installed component instead of a hand-rolled one. shadcn-component-review is the post-hoc counterpart: after the agent writes or modifies a component, it audits structure, spacing, design tokens, and accessibility against the project's configured theme style.

Both skills follow the Agent Skills open standard and work across Claude Code, Cursor, Windsurf, OpenAI Codex CLI, Gemini CLI, GitHub Copilot, and compatible tools. Together they put a gate on both ends of the shadcn workflow: before building, and after building.

## Installation

Install the pair through the skills.sh registry, or target individual skills and agents:

```bash
npx skills add mattbx/shadcn-skills

# Install individual skills
npx skills add mattbx/shadcn-skills --list
npx skills add mattbx/shadcn-skills -s shadcn-component-discovery
npx skills add mattbx/shadcn-skills -s shadcn-component-review
```

The README also documents a manual path: copy the skill folders from `skills/` into `~/.claude/skills/` (user-wide) or `.claude/skills/` (project-scoped).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shadcn-component-discovery | 808 | Discovering shadcn-compatible components and registries across 30+ community registries before writing any custom UI. |
| shadcn-component-review | 710 | Reviewing custom components and layouts against shadcn design patterns, tokens, and the Vega, Nova, Maia, Lyra, and Mira theme styles. |

All 2 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

These two skills turn shadcn/ui from a component source into a system with a gate on both ends. The discovery skill stops the most expensive agent habit: confidently writing a table, modal, or animation from scratch when a maintained registry component already exists, and it surfaces registries beyond the ones declared in `components.json`. The review skill catches what fast AI-assisted shipping misses: spacing drift, hardcoded colors instead of semantic tokens, missing `data-slot` attributes, and inconsistent theme application. For a builder, the pairing means the agent searches before it builds and audits after it builds, which is the difference between a shadcn project that stays on-system and one that slowly drifts into a pile of bespoke components. The one Socket Warn on the discovery skill is worth a look before production, but both skills are documentation-driven and MIT licensed.

## Usage

| You say | What happens |
|---|---|
| Find a data table component for accounts | The discovery skill searches 30+ registries and returns the top matches with install commands. |
| Is there an existing modal for this | The discovery skill surfaces a registry-qualified match or the closest adjacency. |
| Review this component I just wrote | The review skill audits structure, spacing, tokens, and accessibility against shadcn patterns. |
| Check my spacing on this layout | The review skill flags space-y-* misuse and suggests gap-* values. |
| Does this follow shadcn conventions | The review skill checks data-slot attributes, cn() composability, and CVA variants. |
| Set up live registry search | The skill wires the official shadcn MCP with npx shadcn@latest mcp init. |

## Verification

```bash
npx skills add mattbx/shadcn-skills
curl -sL https://raw.githubusercontent.com/mattbx/shadcn-skills/main/skills/shadcn-component-discovery/SKILL.md | head -12
curl -sL https://raw.githubusercontent.com/mattbx/shadcn-skills/main/skills/shadcn-component-review/SKILL.md | head -12
```

The raw SKILL.md paths return 200 (probed 2026-12-11). Both skill directories live under `skills/` in the repository, each with its own SKILL.md and references.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shadcn-component-discovery | Pass | Warn | Pass |
| shadcn-component-review | Pass | Pass | Pass |

Both listings were sampled and carry real verdicts. The single Warn is shadcn-component-discovery on Socket; the review skill is Pass on all three services.

## Limitations

- Snapshot data, verified December 11, 2026: 1,518 combined installs across 2 indexed listings; 26 GitHub stars; MIT; last pushed 2026-04-27. Counts drift over time.
- shadcn-component-discovery carries a Socket Warn; review that report before relying on the skill in production.
- The discovery skill is strongest with the official shadcn MCP configured; without it, it falls back to CLI search and manual registry links.
- Live search depends on the shadcn CLI and MCP being installed in the environment; results reflect the registries available at query time.
- Both skills assume a shadcn/ui project; they are inert in projects that do not use the shadcn component model.

## Related

- [shadcn Skill - shadcn/ui Component Workflows Setup](/hermes/skills/catalog/shadcn-ui-setup/)
- [Magic UI - Animated React Component Skill Setup](/hermes/skills/catalog/magicuidesign-magicui-setup/)
- [21st.dev Skills - Registry and UI Build Setup](/hermes/skills/catalog/21st-dev-skill-setup/)
- [Noartem Skills - shadcn-vue and Laravel Setup](/hermes/skills/catalog/noartem-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run discovery before every custom component; the registry usually already has what you are about to build.
- Configure the official shadcn MCP (`npx shadcn@latest mcp init`) so discovery searches live registries with correct install commands.
- Run review proactively after any component edit, not just when asked; it catches token and spacing drift early.
- Read the review skill's references/theme-styles.md to see the per-style spacing and radius expectations for Vega, Nova, Maia, Lyra, and Mira.
- Audit the discovery skill's Socket Warn before enabling it in an environment with network access.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
