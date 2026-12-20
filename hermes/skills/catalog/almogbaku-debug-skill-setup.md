---
title: "Debug Skill - Interactive Debugger for Coding Agents"
description: "almogbaku/debug-skill: 0.6K combined installs across 1 listing; a Claude Code skill and dap CLI that give coding agents real breakpoint debugging."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/almogbaku-debug-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "debugging", "dap", "cli"]
---

# Debug Skill - Setup Guide

**Source:** [almogbaku/debug-skill](https://www.skills.sh/almogbaku/debug-skill) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 337 stars, MIT license, `master` branch, last pushed 2026-04-17, one skill at `skills/debugging-code/SKILL.md` plus a Go `dap` CLI (50 files).
**Category:** Interactive debugging for coding agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

debug-skill gives coding agents what human developers already have: a real debugger they can drive. It ships two things: a Claude Code skill (debugging-code) that teaches an agent how to debug, and the `dap` CLI, a stateless wrapper around the Debug Adapter Protocol so any agent can drive a real debugger from Bash.

The `dap` CLI runs a background daemon that holds the debug session; the CLI sends one command and gets back the full context, with no interactive terminal required. It supports Python (debugpy), Go (dlv), Node.js/TypeScript (js-debug) and Rust/C/C++ (lldb-dap), with backends auto-detected from the file extension.

## Installation

For Claude Code, install via the plugin marketplace:

```text
/plugin marketplace add AlmogBaku/debug-skill
/plugin install debugging-code@debug-skill-marketplace
```

For other agents (Cursor, GitHub Copilot, Windsurf, Cline and more), install via skills.sh:

```bash
npx skills add AlmogBaku/debug-skill
```

The `dap` CLI is a separate install. One-liner for Linux and macOS:

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/AlmogBaku/debug-skill/master/skills/debugging-code/scripts/install-dap.sh)
```

Other CLI installs: `brew install AlmogBaku/tap/dap` on macOS, or `go install github.com/AlmogBaku/debug-skill/cmd/dap@latest` from source.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| debugging-code | 638 | Interactively debug source code: breakpoints, stepping, live state and call-stack inspection. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Print-statement debugging is the ceiling most coding agents hit, and it fails exactly where real bugs live: state that changes across a loop, a value that is correct until it is not, a crash whose cause is two frames up the stack. The debugging-code skill turns that into a structured workflow, and the `dap` CLI makes it scriptable: `dap debug`, `dap step`, `dap eval` and `dap inspect` return full context automatically, so the agent does not need a follow-up round-trip per command. For a builder, the daemon-plus-stateless-CLI split is a clean architecture worth copying for any long-lived, stateful process an agent must control from Bash.

## Usage

| You say | What happens |
|---|---|
| "dap debug app.py --break app.py:42" | Starts the debugger and stops at the breakpoint. |
| dap eval len(items) | Evaluates an expression in the current frame. |
| "Why is this test failing?" | The skill steps through code, inspects state and traces the call stack. |
| "dap continue --to app.py:50" | Resumes execution and stops at the specified line. |
| "dap debug --pid 12345 --backend debugpy" | Attaches to a running process by PID. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AlmogBaku/debug-skill/master/skills/debugging-code/SKILL.md | head -12
```

After installing, run `dap debug <file> --break <file>:<line>` on a small script to confirm the daemon starts and stops cleanly.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| debugging-code | Pass | Warn | Warn |

The sample covers 1 of 1 indexed listing. The single skill carries Pass on the Gen Agent Trust Hub and Warn on Socket and Snyk.

## Limitations

- Snapshot data, verified 2026-12-20: 638 combined installs across 1 indexed listing; 337 GitHub stars; MIT license; last pushed 2026-04-17. Counts drift over time.
- The repo is on the `master` branch (not `main`).
- The `dap` CLI uses a background daemon that starts on `dap debug` and stops on `dap stop` or after 10 minutes idle.
- Installing the CLI needs the one-liner, Homebrew, or a Go toolchain.
- The single sampled skill carries Warn on both Socket and Snyk.

## Related

- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [Chalk AI Plugins - Claude Code & Codex Marketplace Setup](/hermes/skills/catalog/chalk-ai-chalk-ai-plugins-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [LCA Skills - LangChain Academy and LangSmith Setup](/hermes/skills/catalog/langchain-ai-lca-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the skill and the `dap` CLI separately; the skill drives the CLI.
- Execution commands return full context automatically (location, locals, stack, output).
- Use `--session <name>` for parallel, independent debug sessions.
- Attach to a remote debugger with `--attach host:port` or a container.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
