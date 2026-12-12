---
title: "Open Computer Use - Codex Alternative Setup Guide"
description: "Setup guide for ifuryst/open-computer-use: 2.5K combined installs across 1 listing; open-source Computer Use MCP server for macOS, Linux and Windows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ifuryst-open-computer-use-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "computer use", "mcp", "desktop automation"]
---

# Open Computer Use - Setup Guide

**Source:** [ifuryst/open-computer-use](https://www.skills.sh/ifuryst/open-computer-use) via skills.sh - 2.5K combined installs across 1 indexed listing; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 3,231 stars, MIT license, `main` branch, last pushed 2026-12-12. The skill lives at `skills/open-computer-use/SKILL.md` with reference files for installation, troubleshooting, and usage plus an `agents/openai.yaml` config; the repo also carries Swift, Go, and Windows runtimes and a Codex plugin under `plugins/open-computer-use`.

**Category:** Computer Use automation via MCP

**Quality Tier:** 🟡 Beta - 0 Fail cells, 1 Warn cell across 1 sampled verdict.

ifuryst/open-computer-use wraps the open-source Open Computer Use service as an MCP server, so any AI agent or MCP client can run Computer Use on macOS, Linux, and Windows. It was built as an open-source alternative to OpenAI's Codex Computer Use, using Accessibility APIs for non-intrusive control, and it ships a native CLI (`open-computer-use`, aliased `ocu`), a stdio MCP server, and a direct Computer Use tool-call interface.

The indexed skill is platform-neutral guidance for installing, verifying, troubleshooting, configuring, and operating Open Computer Use. The repository carries an MIT license, and the single sampled security verdict shows two Passes and one Snyk Warn.

## Installation

```sh
npm i -g open-computer-use
```

Or on macOS with Homebrew:

```sh
brew tap ifuryst/open-computer-use
brew install open-computer-use
```

The macOS runtime requires macOS 14.0 or later; on macOS, run it once and grant Accessibility and Screen Recording. Windows and Linux do not need that step.

Install the skill for Codex:

```sh
npx skills add iFurySt/open-computer-use -g -a codex --skill open-computer-use -y
```

Install for Claude Code:

```sh
npx skills add iFurySt/open-computer-use -g -a claude-code --skill open-computer-use -y
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| open-computer-use | 2,489 | Install, verify, troubleshoot, configure, and operate Open Computer Use through its native CLI, stdio MCP server, or direct Computer Use tool calls on macOS, Linux, and Windows. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

Computer Use turns an agent from a text-only assistant into one that can actually operate a machine, and this package makes that capability open-source and MCP-native. A Hermes agent that needs to drive a desktop app, click through a workflow, type into a native window, or capture and act on screen state can do it without a proprietary Computer Use backend.

Because Open Computer Use speaks MCP, the same tool works across macOS, Linux, and Windows runtimes, so an agent built against it is not locked to one OS. The stdio MCP server plus built-in installer commands (`install-codex-mcp`, `install-claude-mcp`, `install-gemini-mcp`, `install-opencode-mcp`) mean wiring the server into a client is a single command rather than a manual config edit.

The CLI also exposes direct tool calls (`ocu call list_apps`, `ocu call get_app_state`) and a call-sequence mode that reuses `element_index` state across operations, which is useful for scripting multi-step interactions. For builders, the skill is the on-ramp that keeps install, permission onboarding, and troubleshooting steps correct.

## Usage

| You say | What happens |
|---|---|
| "Install Open Computer Use" | The skill walks through the npm or Homebrew install and the macOS permission grant. |
| "Set up Computer Use for Codex" | `open-computer-use install-codex-mcp` writes the MCP config into `~/.codex/config.toml`. |
| "List the running apps" | `open-computer-use call list_apps` returns the MCP-style JSON app list. |
| "Click a button in TextEdit" | The agent drives a Computer Use tool call against the target window. |
| "Something is not working" | The troubleshooting reference diagnoses permission, runtime, and MCP issues. |
| "Check my permissions" | `open-computer-use doctor` checks permissions and opens onboarding only when something is missing. |

## Verification

Confirm the skill landed in the agent skills directory after install, and probe the SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/ifuryst/open-computer-use/main/skills/open-computer-use/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| open-computer-use | Pass | Pass | Warn |

The sample covers 1 of the 1 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 2,489 combined installs across 1 indexed listing; 3,231 GitHub stars; MIT license; last pushed 2026-12-12. Counts drift over time.
- The macOS runtime requires macOS 14.0 or later; older macOS releases are not supported.
- The single sampled security verdict carries one Snyk Warn; re-check before production use.
- Granting Accessibility and Screen Recording on macOS is a manual, human step the agent cannot perform for itself.
- Computer Use is a powerful, privileged capability; run it only in environments where the agent is trusted to control the machine.

## Related

- [Open Browser Use Skills - Browser Automation Setup](/hermes/skills/catalog/open-browser-use-setup)
- [Browser-Use - AI-Powered Browser Automation](/hermes/skills/catalog/browser-use-automation-setup)
- [macos-computer-use Setup Guide](/hermes/skills/catalog/macos-computer-use-setup)
- [Mini Browser - Agent-First Browser CLI Setup](/hermes/skills/catalog/mini-browser-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the `ocu` alias instead of `open-computer-use`; it is shorter and equivalent.
- Run `open-computer-use doctor` after install; onboarding only opens when a permission is missing.
- Prefer the built-in `install-*-mcp` commands over hand-editing config files.
- On macOS, grant Accessibility and Screen Recording before the first real tool call.
- Use call sequences (`--calls` / `--calls-file`) to reuse `element_index` state across multi-step interactions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
