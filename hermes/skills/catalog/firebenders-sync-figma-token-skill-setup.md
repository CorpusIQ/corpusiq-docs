---
title: "Figma Token Sync - Design Token Drift Setup"
description: "firebenders/sync-figma-token-skill: 0.8K combined installs across 1 listing; sync design tokens between code and Figma variables."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/firebenders-sync-figma-token-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "figma", "design tokens", "design systems"]
---

# Figma Token Sync - Setup Guide

**Source:** [firebenders/sync-figma-token-skill](https://www.skills.sh/firebenders/sync-figma-token-skill) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 27 stars, no LICENSE file, `main` branch, last pushed 2026-03-24, skill at `skills/sync-figma-token/SKILL.md` with `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json` and `.mcp.json` alongside.
**Category:** Design tokens / Figma variables sync skill
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`firebenders/sync-figma-token-skill` is a single-purpose skill package for keeping design tokens in sync between code and Figma variables. It is built around four behaviors: strict drift reporting, a mandatory approval gate before any change lands, safe delta apply, and persisted reports.

The repo also ships plugin manifests for Claude Code (`.claude-plugin/plugin.json`) and Cursor (`.cursor-plugin/plugin.json`) plus an `.mcp.json`, so the skill can be wired into several agent runtimes.

## Installation

The README documents a per-skill install through the Skills CLI:

```bash
npx skills add firebenders/sync-figma-token-skill@sync-figma-token -g -y
```

If your runtime supports local skill folders, you can also point it to this repository directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sync-figma-token | 839 | Sync design tokens between code and Figma variables with strict drift reporting, a mandatory approval gate, safe delta apply, and persisted reports. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Design tokens drift whenever a color, spacing value, or radius is changed in one place but not the other. An agent that can report the drift, propose a safe delta, and wait for approval before applying turns a manual reconciliation chore into a reviewable step.

The approval gate is the key design decision for agent workflows: the skill never silently rewrites Figma variables or code tokens. That makes it safe to run in a pipeline where a human or a second agent signs off on the change.

The persisted reports also give an audit trail, so repeated syncs can show what changed between runs rather than only the current state.

## Usage

| You say | What happens |
|---|---|
| "Sync my design tokens between code and Figma variables" | sync-figma-token compares the two sources and reports where they drifted. |
| "Apply the Figma variable changes" | The skill computes a safe delta and holds it behind the approval gate. |
| "Show me what drifted since the last sync" | The persisted reports surface the differences from the previous run. |
| "Run the sync but require approval first" | The mandatory approval gate pauses before anything is written back. |
| "Sync tokens in a runtime that supports local skill folders" | The repo directory can be pointed at directly instead of installing via the CLI. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/firebenders/sync-figma-token-skill/main/skills/sync-figma-token/SKILL.md | head -12
```

The skill lives at `skills/sync-figma-token/SKILL.md` with a `maintainers.yml` alongside; the plugin manifests sit at the repo root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sync-figma-token | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. All three scanners return Pass for the single skill.

## Limitations

- Snapshot data, verified 2026-12-16: 839 combined installs across 1 indexed listing; 27 GitHub stars; no LICENSE file; last pushed 2026-03-24. Counts drift over time.
- The repo has no LICENSE file, so treat it as source-available rather than under a stated open-source license.
- One skill only; there is no suite or roadmap of additional skills in this repo.
- Last pushed 2026-03-24, roughly nine months before this sweep, so activity is low.
- Install is per-skill with the `@sync-figma-token` form; the README documents no whole-repo install command.

## Related

- [Figwright - Two-Way Figma MCP Server Setup](/hermes/skills/catalog/figwright-setup)
- [Figma Console MCP Skills - Design Systems and A11y Setup](/hermes/skills/catalog/figma-console-mcp-skills-setup)
- [Skills for Figma - Design Systems, Tokens and A11y Setup](/hermes/skills/catalog/skills-for-figma-setup)
- [AI Design Skills - Landing Pages and Figma](/hermes/skills/catalog/elayadesign-ai-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the approval gate on so token changes never land without sign-off.
- Treat the persisted reports as an audit trail for design-to-code handoffs.
- Use the local-skill-folder fallback when your runtime does not support the `@name` form.
- Check the repo's `.mcp.json` if you want the Figma connection driven by MCP instead of the skill CLI.
- Read the single SKILL.md before adopting it, since the repo ships no license.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
