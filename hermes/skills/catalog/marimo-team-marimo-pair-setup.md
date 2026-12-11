---
title: "Marimo Pair - Notebook Agent Skill Setup"
description: "marimo-team/marimo-pair: 21.1K combined installs; drops coding agents into running marimo notebooks to inspect state and edit cells on your kernel."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marimo-team-marimo-pair-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "marimo", "notebooks", "python"]
---

# Marimo Pair - Setup Guide

**Source:** [marimo-team/marimo-pair](https://www.skills.sh/marimo-team/marimo-pair) via skills.sh - 21.1K combined installs across 2 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [marimo-team/marimo-pair](https://github.com/marimo-team/marimo-pair), 440 stars, Apache-2.0, branch main, last pushed 2026-12-03, not archived. Two skills at skills/marimo-pair/SKILL.md and skills/retro-marimo-pair/SKILL.md, each with a reference directory; marimo-pair also ships scripts like discover-servers.sh and execute-code.sh.

**Category:** Notebook agents: reactive Python notebooks as environments for coding agents, driven through the marimo Pair CLI or MCP.

**Quality Tier:** 🟠 Community. Both listings sampled: Gen Agent Trust Hub Pass, Socket Pass, Snyk Fail on marimo-pair and retro-marimo-pair; Apache-2.0 licensed and updated days before this sweep.

marimo-pair teaches a coding agent to use the Pair CLI (`marimo pair`) or MCP to work in the same reactive notebook as you. The agent can start a notebook or join one you already have open, and from there both of you can inspect data, edit cells, and see results in the same kernel. The retro-marimo-pair companion turns a pairing session into a retrospective: it prompts the agent to analyze friction, name what went wrong, and brainstorm improvements to the skill docs or the underlying marimo API.

The value is a shared live environment instead of a text handoff. Rather than the agent reading your notebook as a file and guessing at state, it pairs into your running kernel, reads the actual Python objects, edits and runs cells, and drives widgets in place. For a builder iterating on a notebook, that removes the serialize-and-copy step that makes most agent-and-notebook workflows slow and error-prone.

## Installation

Works with any agent that supports the Agent Skills open standard:

```bash
npx skills add marimo-team/marimo-pair

# upgrade an existing install
npx skills upgrade marimo-team/marimo-pair

# or, without npx but with uv
uvx deno -A npm:skills add marimo-team/marimo-pair
```

Claude Code users can add the marketplace and install the plugin with `/plugin marketplace add marimo-team/marimo-pair` and `/plugin install marimo-pair@marimo-pair`. OpenCode users can add the skills catalog URL to their `opencode.jsonc`. The runtime needs marimo 0.26 or newer, or uv.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| marimo-pair | 15,049 | Starting a marimo notebook or pairing on a running one, inspecting live Python state, editing and running cells, and interacting with widgets in the user's kernel. |
| retro-marimo-pair | 6,058 | Running a session retrospective that analyzes friction from a pairing session, identifies what went wrong, and brainstorms improvements to the skill or the underlying API. |

All 2 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Notebooks are where data work actually happens, and an agent that cannot see live state guesses. marimo-pair puts the agent into the kernel, so a request like "why is this DataFrame empty" gets answered by inspecting the real object rather than re-reading the file and hallucinating a cause. The shared environment also changes the human-agent loop: you can watch a cell edit and its result land in your notebook, then push back on the next step in the same session. For builders, this is a concrete pattern for giving an agent read and write access to a reactive Python environment without rebuilding that environment from scratch. The retrospective skill closes the loop, turning each session's friction into edits to the skill itself.

## Usage

| You say | What happens |
|---|---|
| Pair on my open marimo notebook | The agent finds or starts a marimo server and joins your running kernel. |
| Inspect the live Python state | Reads the notebook's current variables and objects through the Pair CLI or MCP. |
| Edit and run the next cell | Modifies a cell and executes it in your kernel so you both see the result. |
| Start a new marimo notebook | Launches a fresh notebook and pairs the agent into it. |
| Interact with a widget | Uses the execution-context reference to drive widgets in the user's kernel. |
| Run a session retrospective | Loads retro-marimo-pair to analyze friction and suggest improvements. |

## Verification

```bash
npx skills add marimo-team/marimo-pair
curl -sL https://raw.githubusercontent.com/marimo-team/marimo-pair/main/skills/marimo-pair/SKILL.md | head -12
curl -sL https://raw.githubusercontent.com/marimo-team/marimo-pair/main/skills/retro-marimo-pair/SKILL.md | head -12
```

The raw SKILL.md paths return 200. After installing, confirm the skill is listed in your agent's skills directory, then pair on a running notebook and check that the agent can read a live variable.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| marimo-pair | Pass | Pass | Fail |
| retro-marimo-pair | Pass | Pass | Fail |

Both sampled listings carry a Snyk Fail; Gen Agent Trust Hub and Socket both Pass.

## Limitations

- Snapshot data, verified December 11, 2026: 21,107 combined installs across 2 indexed listings; 440 GitHub stars; Apache-2.0; last pushed 2026-12-03. Counts drift over time.
- Both listings carry a Snyk Fail; the reasoning behind that verdict is not detailed here, so review the Snyk report before production use.
- The runtime requires marimo 0.26 or newer, or uv; older setups need an upgrade first.
- The agent operates in your live kernel, so it can run cells that mutate your session state; supervise write access.
- Claude Code and OpenCode have extra install paths, but other hosts use the generic Agent Skills install.

## Related

- [Marimo Skills - Notebook Agents Setup](/hermes/skills/catalog/marimo-skills-setup)
- [Codex - Delegate Coding Tasks to OpenAI Codex CLI](/hermes/skills/catalog/codex-setup)
- [Claude Codex Settings - Configs, Plugins and Hooks Setup](/hermes/skills/catalog/claude-codex-settings-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask the agent to pair on a running notebook instead of copying state into chat; inspect live objects in place.
- Use the Pair CLI or MCP so the agent shares your kernel rather than a separate sandbox.
- After a session, run the retro skill to feed friction back into the docs and API.
- Keep execution in the user's kernel supervised; the agent can run cells that mutate state.
- Prefer the uvx fallback when npx is not installed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
