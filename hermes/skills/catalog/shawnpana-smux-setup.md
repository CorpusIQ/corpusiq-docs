---
title: "Smux - tmux Setup for AI Agent Terminal Automation"
description: "shawnpana/smux: 3.0K combined installs; a one-command tmux setup with terminal automation and agent-to-agent communication."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shawnpana-smux-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "tmux", "terminal", "agent communication"]
---

# Smux - Setup Guide

**Source:** [shawnpana/smux](https://www.skills.sh/shawnpana/smux) via skills.sh - 3.0K combined installs across 1 indexed listing; surfaced in the December 11, 2026 morning sweep

**GitHub:** [shawnpana/smux](https://github.com/shawnpana/smux), 1,528 stars, MIT, branch main, last pushed 2026-10-05, not archived. One skill at skills/smux/SKILL.md with a tmux-bridge reference and a tmux reference.

**Category:** Terminal automation: a tmux config with Option-key bindings, a cross-pane agent messaging CLI, and pane reopening.

**Quality Tier:** 🟡 Beta. One listing sampled: Gen Agent Trust Hub Pass, Socket Pass, Snyk Warn; MIT licensed.

smux is a one-command tmux setup with terminal automation for AI agents. For humans it is a keyboard-driven tmux config with Option-key bindings, mouse support, and pane labels. For agents it ships tmux-bridge, a CLI that lets any agent read, type, and send keys to any pane, which is how one agent can prompt another in the next pane and read its reply. A companion smux-pane CLI reopens closed panes and windows the way a browser reopens tabs.

The skill is the bridge between that tooling and the agent: it teaches the agent when to reach for tmux-bridge for cross-pane communication and when to use raw tmux commands for direct session control. For an operator who wants Claude Code and Codex to hand work back and forth in one terminal, that guidance turns a raw terminal multiplexer into a coordination layer.

## Installation

```bash
curl -fsSL https://shawnpana.com/smux/install.sh | bash
npx skills add ShawnPana/smux
```

The installer provisions tmux, the Option-key tmux.conf, tmux-bridge, smux-pane, and jq, all under ~/.smux/.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| smux | 2,970 | Controlling tmux panes and communicating between AI agents, including the tmux-bridge CLI for messaging and raw tmux commands for session control. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Multi-agent setups usually hand off work through files, messages, or shared memory, which is heavy and slow for tight collaboration. smux gives agents a lighter channel: a shared terminal where one agent can type a prompt into another's pane and read the result, all through a small CLI. For a builder running Claude Code beside Codex in the same tmux session, that means direct agent-to-agent handoff without leaving the terminal. The skill matters because it pins down the exact tmux-bridge commands and the raw tmux fallbacks, so the agent uses the right tool for reading, typing, and key-sending instead of guessing. The pane-reopening feature also lowers the cost of closing work, since a closed pane can come back with its working directory and, for Claude Code, its exact conversation.

## Usage

| You say | What happens |
|---|---|
| Read what the codex agent is showing | Runs tmux-bridge read codex 20 to read the pane. |
| Send a prompt to the agent in the next pane | Runs tmux-bridge type codex "review src/auth.ts" to type into it. |
| Press enter in another pane | Runs tmux-bridge keys codex Enter. |
| Reopen the pane I just closed | Runs smux-pane revive to bring back the last closed pane or window. |
| List all panes and their labels | Runs tmux-bridge list. |
| Label a pane for easy addressing | Runs tmux-bridge name <target> <label>. |
| Split a new pane | Uses Option+n to split and auto-tile. |

## Verification

```bash
npx skills add ShawnPana/smux
curl -sL https://raw.githubusercontent.com/shawnpana/smux/main/skills/smux/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). After installing, confirm ~/.smux/ exists and that tmux-bridge list shows your panes.

## Security

skills.sh verdict for the single listing (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| smux | Pass | Pass | Warn |

One of one listing sampled carries a real verdict. Gen Agent Trust Hub and Socket both Pass; Snyk reports Warn.

## Limitations

- Snapshot data, verified December 11, 2026: 2,970 combined installs across 1 indexed listing; 1,528 GitHub stars; MIT; last pushed 2026-10-05. Counts drift over time.
- The single Snyk Warn is the only non-Pass verdict; it is unverified beyond the headline, so review the Snyk report before production use.
- The installer pipes a remote URL into bash; read the script before running it.
- Targets macOS (via Homebrew) or Linux with tmux 3.2+; Windows is not documented.
- Reopening keeps the last 25 closes and does not preserve scrollback.

## Related

- [Moshi Skill - Remote Coding Setup](/hermes/skills/catalog/rjyo-moshi-skill-setup/)
- [Coding Agent Session Search (cass) - Setup Guide](/hermes/skills/catalog/coding-agent-session-search-setup/)
- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup/)
- [CoWork OS - Local-First AI Desktop Setup](/hermes/skills/catalog/cowork-os-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Label panes with tmux-bridge name so agents address each other by label instead of pane ID.
- Keep Claude Code in one pane and Codex in another, then use tmux-bridge type to hand work between them.
- Use Option+Shift+n or smux-pane revive to reopen a closed pane with its working directory.
- Run smux update periodically to stay current.
- Read the install script before piping it to bash.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
