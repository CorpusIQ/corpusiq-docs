---
title: "LeanSpec - Spec-Driven Development Setup"
description: "codervisor/leanspec: 1.3K combined installs across 10 listings; lightweight spec-driven development skills plus agent-browser and CI helpers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/codervisor-leanspec-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "sdd", "spec coding"]
---

# LeanSpec - Setup Guide

**Source:** [codervisor/leanspec](https://www.skills.sh/codervisor/leanspec) via skills.sh - 1.3K combined installs across 10 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 305 stars, MIT, `main` branch, last pushed 2026-05-20, a monorepo with `skills/leanspec/`, `.claude/skills/watch-ci/` and `.agents/skills/` internal dev-process skills
**Category:** Spec-driven development / AI-assisted development
**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 21 Pass, 9 Warn, 0 Fail.

`codervisor/leanspec` is LeanSpec, a tool-agnostic spec-driven development (SDD) framework. The README pitches it as a spec-coding framework that adapts to whatever backend a team already uses - local markdown, GitHub Issues, Azure DevOps Work Items, Jira or Linear - with one CLI, MCP server and web UI across all of them. The top indexed skill, leanspec (1,053 installs), teaches agents the spec-coding methodology: when to create specs versus implement directly, how to discover existing specs first, and the complete Discover, Design, Implement, Validate workflow.

The install index outruns the repo tree. Only leanspec and watch-ci have a SKILL.md in the current tree; the other eight indexed listings (agent-browser, parallel-worktrees, github-integration, leanspec-sdd, runner-research, leanspec-scripts, leanspec-publishing and github-actions) carry install counts but no matching SKILL.md.

## Installation

The README quick start installs the CLI globally, with an optional tutorial project:

```bash
npm install -g @leanspec/cli && leanspec init

npx -p @leanspec/cli leanspec init --example dark-theme
```

The Agent Skills section installs the leanspec skill directly:

```bash
npx skills add codervisor/leanspec@leanspec
```

An MCP server is available for any AI coding assistant:

```json
{ "mcpServers": { "leanspec": { "command": "npx", "args": ["@leanspec/mcp"] } } }
```

Runtime requirements: Node.js 20.0.0 or higher and pnpm 10.0.0 or higher.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| leanspec | 1,053 | The spec-coding methodology for AI-assisted development: plan features and create, refine, implement and verify specs against whatever backend your team uses. |
| agent-browser | 54 | Indexed agent-browser helper; no counterpart SKILL.md in the current tree. |
| watch-ci | 40 | Watch GitHub Actions CI status for the current commit until completion. |
| parallel-worktrees | 40 | Indexed parallel worktree helper; no counterpart SKILL.md in the current tree. |
| github-integration | 40 | Indexed GitHub integration helper; no counterpart SKILL.md in the current tree. |
| leanspec-sdd | 16 | Indexed spec-driven development companion; no counterpart SKILL.md in the current tree. |
| runner-research | 4 | Indexed runner research helper; no counterpart SKILL.md in the current tree. |
| leanspec-scripts | 3 | Indexed LeanSpec helper scripts; no counterpart SKILL.md in the current tree. |
| leanspec-publishing | 3 | Indexed LeanSpec publishing workflow; no counterpart SKILL.md in the current tree. |
| github-actions | 3 | Indexed GitHub Actions helper; no counterpart SKILL.md in the current tree. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

LeanSpec packages the spec-driven development loop as a reusable methodology rather than a single vendor tool. The leanspec skill teaches an agent when to write a spec versus implement directly, and how to discover existing specs before creating duplicates, which is the discipline that keeps long-running agent projects coherent.

The tool-agnostic stance is the key idea for builders: the framework delegates to whatever backend a team already uses (markdown today, GitHub Issues and Azure DevOps planned), so adopting it does not force a migration. The README also stresses context economy, keeping specs under roughly 2K tokens for better AI output, which aligns with how Hermes agents budget their context.

For teams that already run LeanSpec, the MCP server plus CLI give an agent direct, structured access to specs rather than ad-hoc file search.

## Usage

| You say | What happens |
|---|---|
| "Create a spec for this feature" | The leanspec skill discovers existing specs first, then plans and creates the new one. |
| "Does a spec already cover this?" | The skill checks for existing specs before creating duplicates. |
| "Set up spec-driven development here" | leanspec init configures the project and its spec backend. |
| "Show me the spec board" | The CLI renders a Kanban view or the web UI at localhost:3000. |
| "Watch my CI after this push" | watch-ci monitors GitHub Actions status for the current commit until it completes. |

## Verification

Probe the two in-tree skills before installing. Both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/codervisor/leanspec/main/skills/leanspec/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/codervisor/leanspec/main/.claude/skills/watch-ci/SKILL.md | head -12
```

The repo also carries `.agents/skills/` internal dev-process skills (leanspec-dev-process, leanspec-development, leanspec-pr-lifecycle, leanspec-pre-push) that are not part of the skills.sh index. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| leanspec | Pass | Pass | Warn |
| agent-browser | Warn | Pass | Warn |
| watch-ci | Pass | Pass | Warn |
| parallel-worktrees | Pass | Pass | Warn |
| github-integration | Pass | Pass | Warn |
| leanspec-sdd | Pass | Pass | Pass |
| runner-research | Pass | Pass | Warn |
| leanspec-scripts | Pass | Pass | Pass |
| leanspec-publishing | Pass | Pass | Warn |
| github-actions | Pass | Pass | Warn |

The sample covers 10 of 10 indexed listings. No Fail verdicts appear, but most sampled skills carry a Snyk Warn, so review before production use.

## Limitations

- Snapshot data, verified 2026-12-15: 1,256 combined installs across 10 indexed listings; 305 GitHub stars; MIT; last pushed 2026-05-20. Counts drift over time.
- The install index outruns the tree: agent-browser, parallel-worktrees, github-integration, leanspec-sdd, runner-research, leanspec-scripts, leanspec-publishing and github-actions carry install counts but have no matching SKILL.md in the current tree.
- The repository has not been pushed since 2026-05-20.
- The GitHub Issues, Azure DevOps, Jira and Linear spec providers are marked Planned or Future in the README; markdown is the only available backend today.

## Related

- [Manifest Dev - Spec-Driven Agent Workflow Setup](/hermes/skills/catalog/manifest-dev-setup)
- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup)
- [OpenSpec Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/fission-openspec-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the leanspec skill with the `@leanspec` suffix; the README uses that exact form.
- Start with the markdown provider, the only backend marked available today.
- The MCP server is the cleanest way to give an agent structured spec access.
- For the eight listings without a tree counterpart, treat them as index-only and verify before relying on them.
- Use leanspec ui and leanspec board to visualize specs when working interactively.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
