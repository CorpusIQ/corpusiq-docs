---
title: "WeChat Use Skill - Background WeChat Send CLI Setup"
description: "leeguooooo/wechat-use: 0.3K combined installs across 3 listings; a macOS background WeChat send CLI and agent skill with no UI flash."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/leeguooooo-wechat-use-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "wechat", "macos", "cli"]
---

# WeChat Use - Setup Guide

**Source:** [leeguooooo/wechat-use](https://www.skills.sh/leeguooooo/wechat-use) via skills.sh - 0.3K combined installs across 3 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 248 stars, NOASSERTION license, `main` branch, last pushed 2026-12-30, SKILL.md at the repo root with a macOS CLI and a Windows installer, 156 files.
**Category:** macOS WeChat automation (background send, read and search over the local WeChat client)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 1 Pass, 3 Warn, 5 Fail.

leeguooooo/wechat-use gives Claude Code, Codex, Cursor and your own scripts read/write access to local WeChat: query sessions, contacts and chat history, full-text search, listen for messages and send text in the background, all on the machine with no cloud and no iPad protocol.

The main command is `wechat-use`, with `wechat` as an equivalent alias. It operates a dedicated, separately logged-in WeChat 4.1.9 copy on macOS Apple Silicon (an experimental Windows x64 build exists), keeps your main WeChat untouched, and requires an activation code limited to personal research use.

## Installation

```bash
curl -fsSL https://raw.githubusercontent.com/leeguooooo/wechat-use/main/install.sh | bash
wechat-use setup
npx skills add leeguooooo/wechat-use -y -g
```

Install the CLI first, then run `wechat-use setup` to paste the activation code, log in the dedicated WeChat copy and confirm macOS permissions. The agent skill installs after the CLI and reads SKILL.md to learn the commands. An activation code comes from the @WechatCliBot Telegram bot and is for personal research only.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wechat-use | 211 | Query WeChat sessions, contacts and history, listen for messages and send authorized text in the background on macOS or Windows x64. |
| wechat | 115 | The equivalent `wechat` alias command for the same CLI (the README states wechat is an alias for wechat-use). |
| wechat-cli | 2 | Indexed CLI listing with no separate SKILL.md in the current tree. |

No indexed listings fall below the table cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

A Hermes agent that needs to touch a user's WeChat gets a local, background CLI with no UI flash, plus an MCP, an HTTP/SSE bridge (with a Hermes-compatible shape) and a Wechaty gateway. All entry points share one local backend (wechatd) and one activation, so one install covers the CLI, MCP, bridge and bot.

The read path snapshots and validates the database before returning results, and every send carries a receipt so an agent can confirm delivery without auto-resending. That matters because the tool operates a second WeChat account, which the README warns carries real ban risk under WeChat's December 2026 crackdown on automation and multi-account use.

## Usage

| You say | What happens |
|---|---|
| "Read the last two days of this group chat" | Runs `wechat-use history` with a since window and returns messages. |
| "Search my chats for the quote" | Runs `wechat-use search` and optionally scopes it to one contact. |
| "Send a message to Zhang San" | Runs `wechat-use send` in the background without stealing window focus. |
| "Confirm my last message went through" | Runs `wechat-use send-receipt` to read the original receipt without resending. |
| "Watch for new messages and run my script" | Runs `wechat-use listen --on-message ./reply.sh` to hand messages to a script. |
| "Chat with Zhang San in the terminal" | Runs `wechat-use chat` for an interactive session. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/leeguooooo/wechat-use/main/SKILL.md | head -8
```

After installing, run `wechat-use doctor` to check local readiness and confirm the skill landed in the agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wechat-use | Fail | Warn | Pass |
| wechat | Fail | Warn | Fail |
| wechat-cli | Fail | Warn | Fail |

The sample covers all 3 indexed listings with 1 Pass, 3 Warn and 5 Fail across the three scanners. The Gen Agent Trust Hub marks all three Fail, and Snyk fails wechat and wechat-cli. The README further warns that automation and multi-account use carry account-ban risk under WeChat's December 2026 crackdown, and the license is non-commercial.

## Limitations

- Snapshot data, verified 2026-12-29: 328 combined installs across 3 indexed listings; 248 GitHub stars; NOASSERTION; last pushed 2026-12-30. Counts drift over time.
- The repository license is a custom non-commercial license (NOASSERTION in metadata); commercial use, SaaS integration and paid distribution are not permitted.
- Requires an activation code limited to personal research use; it operates a dedicated WeChat copy and carries real account-ban risk per WeChat's December 2026 announcement.
- macOS Apple Silicon is the supported target; the Windows x64 build is experimental with limited login compatibility.
- The `wechat` and `wechat-cli` listings have no separate SKILL.md in the current tree; the SKILL.md is named wechat-use.

## Related

- [md2wechat - WeChat Official Account Publishing Setup](/hermes/skills/catalog/geekjourneyx-md2wechat-skill-setup)
- [OpenClaw WeChat - WeCom Channel Plugin Setup](/hermes/skills/catalog/xueheng-li-openclaw-wechat-setup)
- [WeChat Studio - Official Account Publishing Setup](/hermes/skills/catalog/chouheiwa-wechat-studio-setup)
- [Social Push - Social Media Automation Skill Setup](/hermes/skills/catalog/jihe520-social-push-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the CLI before the skill; `wechat-use setup` wires activation, login and macOS permissions in one pass.
- Use `--dry-run` to resolve a recipient without sending, and `send-receipt` to confirm delivery instead of resending.
- Keep the dedicated WeChat 4.1.9 copy separate and turn off auto-update; your main WeChat stays untouched.
- Do not run it on an important account; the README warns automation and multi-account use carry ban risk.
- Use the Hermes-shaped HTTP bridge (`wechat-bridge --shape hermes`) if you need message traffic over HTTP/SSE.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
