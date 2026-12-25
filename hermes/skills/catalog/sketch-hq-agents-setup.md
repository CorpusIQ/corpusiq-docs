---
title: "Sketch Agents - Design and Code Skills Setup"
description: "sketch-hq/agents: 0.8K combined installs across 3 listings; Sketch MCP skills to implement designs, generate code, and build designs from references."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sketch-hq-agents-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "sketch", "design to code", "sketch mcp"]
---

# Sketch Agents - Setup Guide

**Source:** [sketch-hq/agents](https://www.skills.sh/sketch-hq/agents) via skills.sh - 0.8K combined installs across 3 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 114 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-17, packaged as a Sketch plugin (`.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`) with skills under `skills/<name>/SKILL.md` and an MCP server config (`.mcp.json`), 34 files.
**Category:** Sketch design and code generation (implement designs, generate code from designs, recreate designs from references).
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 3 Warn, 0 Fail.

sketch-hq/agents is Sketch B.V.'s plugin for bringing the Sketch design tool into agent workflows. It bundles the Sketch MCP server (document info, layer trees, screenshots, design assets, symbol overrides, comments, and a run_code tool) with skills that implement Sketch designs in code, generate code from designs, and recreate designs from references. The plugin publishes a marketplace entry for Claude Code, Codex and Cursor.

The index lists three skills, but the current repository tree carries two skill directories. The third listing, sketch-implement-design, was removed from the tree during a plugin restructure and survives only in git history and the skills.sh index.

## Installation

The captured README was a 503 error page at snapshot time, so no README install commands are quoted here. The skills.sh listing command is:

```bash
npx skills add sketch-hq/agents
```

The repository is packaged as a plugin (the `.claude-plugin/plugin.json` manifest points at `./skills/` and `./.mcp.json`), so it installs through the plugin marketplaces it targets. The MCP server binds to a local address (default `http://localhost:31126/mcp`), so Sketch must be running with MCP enabled for the skills to work.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sketch-implement-design | 342 | Translate Sketch layers into production code with 1:1 visual fidelity (removed from the current tree; see sketch-design-to-code). |
| sketch-design-to-code | 220 | Generate code from Sketch designs with 1:1 fidelity, mapping symbols and overrides to reusable components. |
| sketch-design-from-reference | 196 | Recreate or build UI designs in Sketch from a reference URL, screenshot or source code. |

No indexed listings fall below the cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Design to code is where most agent-generated UI falls down on fidelity. These skills close the loop in both directions: a design can become code that matches it, and a reference can become a Sketch document. For a Hermes agent, the real value is the Sketch MCP surface (live document info, layer trees, screenshots, symbol overrides) plus the validation habit of comparing the running app against a Sketch screenshot.

The caveat is drift: the most-installed listing (sketch-implement-design) no longer has a directory in the tree, so treat the current tree as authoritative and the index as historical.

## Usage

| You say | What happens |
|---|---|
| "Implement my Sketch design in React" | Loads sketch-design-to-code, inspects the document via Sketch MCP, and generates component code with asset export. |
| "Recreate this landing page in Sketch" | Loads sketch-design-from-reference and builds the design in Sketch from the reference, checking fidelity side by side. |
| "Export all icons as SVGs" | Uses the Sketch MCP tools to pull design assets out of the document. |
| "Match my code to the Sketch screenshot" | Loads sketch-design-to-code and validates the running app against the Sketch screenshot. |
| "Map my Sketch symbols to components" | Loads sketch-design-to-code and maps symbols and overrides to reusable components. |

## Verification

Confirm the two skill files in the current tree exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sketch-hq/agents/main/skills/sketch-design-to-code/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/sketch-hq/agents/main/skills/sketch-design-from-reference/SKILL.md | head -8
```

The removed listing sketch-implement-design has no current raw path; its SKILL.md last existed at commit 1ea8b6b38 in git history.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sketch-implement-design | Pass | Pass | Warn |
| sketch-design-to-code | Pass | Pass | Pass |
| sketch-design-from-reference | Warn | Pass | Warn |

The sample covers all 3 indexed listings, with 6 Pass, 3 Warn and 0 Fail across the three scanners. The Warn cells sit on sketch-implement-design (Snyk) and sketch-design-from-reference (Gen Agent Trust Hub and Snyk).

## Limitations

- Snapshot data, verified 2026-12-24: 758 combined installs across 3 indexed listings; 114 GitHub stars; Apache-2.0; last pushed 2026-11-17. Counts drift over time.
- The captured README was a 503 error page, so install commands are not quoted.
- sketch-implement-design (342 installs) has no directory in the current tree; it last lived at commit 1ea8b6b38 and its function overlaps sketch-design-to-code.
- The Sketch MCP server binds to a local address (`http://localhost:31126/mcp`), so Sketch must be running with MCP enabled for the skills to work.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Edukey Agent Toolbox - Practical Agent Skills and Plugins](/hermes/skills/catalog/edukeyteam-agent-toolbox-setup)
- [Claude Code Plugins by jschulte - Agent Skills Setup](/hermes/skills/catalog/jschulte-claude-plugins-setup)
- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep Sketch open with the target document and MCP enabled before asking an agent to implement a design.
- Select the exact frame or layer in Sketch first; the MCP screenshot tool works on the current selection.
- Prefer sketch-design-to-code over the removed sketch-implement-design listing.
- Point the MCP client at the local address shown in Sketch settings (default `http://localhost:31126/mcp`).
- Treat Sketch design data as intent and map it to your project's tokens and components, not one-to-one.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
