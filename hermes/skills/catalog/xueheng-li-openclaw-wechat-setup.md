---
title: "OpenClaw WeChat - WeCom Channel Plugin Setup"
description: "xueheng-li/openclaw-wechat: 0.5K combined installs across 1 listing; an OpenClaw WeCom channel plugin and wecom-notify skill for WeChat messaging."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xueheng-li-openclaw-wechat-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "messaging", "wecom", "openclaw"]
---

# OpenClaw WeChat - Setup Guide

**Source:** [xueheng-li/openclaw-wechat](https://www.skills.sh/xueheng-li/openclaw-wechat) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 151 stars, MIT license, `main` branch, last pushed 2026-03-07, an OpenClaw plugin (`src/index.js`, `openclaw.plugin.json`) plus the standalone skill at `skills/wecom-notify/SKILL.md` (19 files).
**Category:** Messaging / chat channel integration
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

OpenClaw WeChat is a WeCom (WeChat Work) channel plugin for OpenClaw that lets an AI agent talk to users through a WeCom self-built application, with personal WeChat users able to join by scanning a QR code in the admin console. The repository is a fork of dingxiang-me/OpenClaw-Wechat, extended for OpenClaw 2026.3+ compatibility.

The skills.sh listing covers one standalone skill, wecom-notify, which sends messages through the WeCom API independently of the plugin. It reads WeCom credentials from the OpenClaw config and needs only the Python standard library.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add xueheng-li/openclaw-wechat
```

The README installs the wecom-notify skill by copying its folder:

```bash
cp -r skills/wecom-notify ~/.claude/skills/
```

The full plugin installs by path through OpenClaw:

```bash
openclaw plugin install --path /path/to/openclaw-wechat
```

Or manually: `git clone https://github.com/Xueheng-Li/openclaw-wechat.git`, run `npm install`, then register the plugin under `plugins.load.paths` in `~/.openclaw/openclaw.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wecom-notify | 513 | Send messages, images and files to WeCom via the WeCom API, and notify a user when a task completes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The wecom-notify skill is a small, clean example of a notification side channel: when a long task finishes, an agent can push a text, image or file to a WeCom app instead of requiring the user to poll. It is zero-dependency (urllib and json only), reads credentials from the OpenClaw config, and supports a proxy, so it drops into an existing setup without a package install.

The broader repository is a channel plugin, not a skill suite, so its value for Hermes is the message pipeline itself: signature verification, AES-256-CBC encryption, byte-accurate long-message splitting and multi-account support. Those are the hard parts of a WeCom integration and they are all present and MIT-licensed.

## Usage

| You say | What happens |
|---|---|
| "Send a WeCom message when the build finishes" | wecom-notify posts the result through the WeCom API. |
| "Notify me on WeCom with this image" | The script sends the image to the configured recipient. |
| "Send this report to WeCom as a file" | The script uploads and delivers the file. |
| "Message only one user in the account" | The `--to` flag targets a specific UserName. |

## Verification

Confirm the skill file resolves on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Xueheng-Li/openclaw-wechat/main/skills/wecom-notify/SKILL.md | head -12
```

After install, send a test text message from the skill directory to confirm credentials are read correctly from the OpenClaw config.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wecom-notify | Pass | Warn | Pass |

The sample covers 1 of 1 indexed listings. The skill passes the Gen Agent Trust Hub and Snyk and carries a Warn on Socket. It sends credentials to the WeCom API over the network and reads secrets from the OpenClaw config, so keep the config file permissions locked down and avoid logging the values.

## Limitations

- Snapshot data, verified 2026-12-19: 513 combined installs across 1 indexed listing; 151 GitHub stars; MIT license; last pushed 2026-03-07. Counts drift over time.
- The last push predates this sweep by several months; the repo is a fork extended for OpenClaw 2026.3+ and has not changed since.
- The indexed listing is only the wecom-notify skill; the OpenClaw channel plugin around it is not itself a skills.sh listing.
- WeCom requires a public callback URL and per-app trusted IP allowlisting, so a server or tunnel with a fixed egress IP is effectively required.
- The plugin speaks Chinese in its docs and admin-console flow, so non-Chinese users will be working through translated terminology.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Reuse the OpenClaw environment variables instead of hardcoding credentials; the skill reads them automatically.
- Keep the AgentId, Secret, Token and AES key from the same WeCom app; mixing apps across accounts is the common "can send but cannot receive" cause.
- Send files from within `~/.openclaw/workspace/`; OpenClaw silently blocks media outside its allowed directories.
- Use `--to UserName` to target one recipient instead of broadcasting to the whole app.
- Verify the callback returns `wecom webhook ok` after any OpenClaw upgrade.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
