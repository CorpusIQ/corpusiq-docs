---
title: "Codex Plugin for Claude Code - Setup Guide"
description: "openai/codex-plugin-cc: 2.3K combined installs; use Codex from inside Claude Code to review code or delegate tasks, backed by three helper skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openai-codex-plugin-cc-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "codex", "claude code", "code review"]
---

# Codex Plugin for Claude Code - Setup Guide

**Source:** [openai/codex-plugin-cc](https://www.skills.sh/openai/codex-plugin-cc) via skills.sh - 2.3K combined installs across 3 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc), 35,862 stars, Apache-2.0, branch main, last pushed 2026-07-08, not archived. Three skills under plugins/codex/skills/<name>/SKILL.md, wrapped by slash commands, a rescue subagent, prompts, hooks, and app-server scripts.

**Category:** Codex integration: a Claude Code plugin that runs Codex reviews and delegated tasks through the local Codex CLI and app server.

**Quality Tier:** 🟢 Production. All three listings sampled: Gen Agent Trust Hub Pass, Socket Pass, Snyk Pass; Apache-2.0 licensed and shipped by OpenAI.

This plugin gives Claude Code users a way to start using Codex from the workflow they already have. It exposes a set of slash commands: `/codex:review` for a normal read-only review, `/codex:adversarial-review` for a steerable challenge review, and `/codex:rescue`, `/codex:transfer`, `/codex:status`, `/codex:result`, and `/codex:cancel` to delegate work, hand off sessions, and manage background jobs. Behind those commands sit three internal helper skills that teach the agent how to call the codex-companion runtime, compose Codex and GPT-5.4 prompts, and present Codex output back to the user.

Because it wraps the Codex app server, the plugin uses the same global `codex` binary, the same local authentication, and the same config you already have. Reviews are read-only; delegated tasks run through the local CLI and can be resumed later with `codex resume`. A builder can ship a review gate or hand a long investigation to Codex without leaving the Claude Code session.

## Installation

```bash
/plugin marketplace add openai/codex-plugin-cc
/plugin install codex@openai-codex
/reload-plugins
/codex:setup
```

`/codex:setup` tells you whether Codex is ready and, when npm is available, can offer to install it. To install Codex yourself, run `npm install -g @openai/codex`, then authenticate with `!codex login`. After install you should see the slash commands and the `codex:codex-rescue` subagent under `/agents`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codex-cli-runtime | 833 | Internal helper contract for calling the codex-companion runtime from Claude Code. |
| gpt-5-4-prompting | 758 | Internal guidance for composing Codex and GPT-5.4 prompts for coding, review, diagnosis, and research tasks. |
| codex-result-handling | 705 | Internal guidance for presenting Codex helper output back to the user. |

All 3 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The most useful thing here is a second reviewer that does not share your agent's blind spots. A normal Codex review catches bugs, while the adversarial review challenges design decisions, tradeoffs, and hidden assumptions before anything ships. Background execution means a long multi-file review or a delegated investigation runs while the agent keeps working, with `/codex:status` and `/codex:result` as the check-in points. Because delegated work uses the local Codex CLI, an agent inherits the machine's existing authentication and config, so there is no second account or runtime to provision. For a builder wiring review and delegation into an agent loop, this is a turnkey way to add a second opinion without building one.

## Usage

| You say | What happens |
|---|---|
| Review my current changes | Runs /codex:review, a read-only Codex review of uncommitted changes. |
| Review this branch against main | Runs /codex:review --base main. |
| Challenge the caching design before we ship | Runs /codex:adversarial-review with focus text on that risk area. |
| Delegate this bug to Codex | Hands the task to the codex-rescue subagent via /codex:rescue. |
| Continue the last Codex task | Runs /codex:rescue --resume or offers to continue the latest thread. |
| Check on the background review | /codex:status shows running and recent jobs. |
| Move this session into Codex | /codex:transfer creates a persistent Codex thread and prints a resume command. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/openai/codex-plugin-cc/main/plugins/codex/skills/codex-cli-runtime/SKILL.md | head -12
curl -sL https://raw.githubusercontent.com/openai/codex-plugin-cc/main/plugins/codex/skills/gpt-5-4-prompting/SKILL.md | head -12
curl -sL https://raw.githubusercontent.com/openai/codex-plugin-cc/main/plugins/codex/skills/codex-result-handling/SKILL.md | head -12
```

The raw SKILL.md paths return 200. After `/plugin install`, run `/codex:setup` to confirm Codex is installed and authenticated, then `/codex:review` on a small diff to confirm the round trip works.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codex-cli-runtime | Pass | Pass | Pass |
| gpt-5-4-prompting | Pass | Pass | Pass |
| codex-result-handling | Pass | Pass | Pass |

All three sampled listings pass every checker.

## Limitations

- Snapshot data, verified December 11, 2026: 2,296 combined installs across 3 indexed listings; 35,862 GitHub stars; Apache-2.0; last pushed 2026-07-08. Counts drift over time.
- Requires a ChatGPT subscription (including Free) or an OpenAI API key; usage contributes to your Codex limits.
- Requires Node.js 18.18 or later.
- The three skills are internal helpers for the plugin runtime, not standalone workflows you would invoke on their own.
- Delegated and review-gate work runs through your local Codex CLI and app server, so it uses your local config and auth.
- The review gate can create a long-running loop and drain usage limits; enable it only while actively monitoring the session.

## Related

- [Codex - Delegate Coding Tasks to OpenAI Codex CLI](/hermes/skills/catalog/codex-setup)
- [OpenAI Codex Skills - Official Skills Catalog](/hermes/skills/catalog/openai-codex-skills-setup)
- [Claude Codex Settings - Configs, Plugins and Hooks Setup](/hermes/skills/catalog/claude-codex-settings-setup)
- [OpenAI Plugins - Codex Plugin Examples Setup](/hermes/skills/catalog/openai-plugins-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /codex:review in the background for multi-file changes; check in with /codex:status and /codex:result.
- Use /codex:adversarial-review before shipping to challenge direction, not just code details.
- Set the default model and reasoning effort in .codex/config.toml so delegated tasks use your preferred settings.
- Keep /codex:rescue tasks in the background; they can run long.
- Only enable the review gate when you are actively watching the session.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
