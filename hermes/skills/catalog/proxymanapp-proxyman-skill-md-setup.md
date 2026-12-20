---
title: "Proxyman Agent Skills - Traffic Debugging Setup"
description: "proxymanapp/proxyman-skill.md: 3.7K combined installs across 9 listings; Proxyman proxy debugging, MCP setup and HTTPS capture skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/proxymanapp-proxyman-skill-md-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "proxy", "network debugging", "mcp", "https"]
---

# Proxyman Agent Skills - Setup Guide

**Source:** [proxymanapp/proxyman-skill.md](https://www.skills.sh/proxymanapp/proxyman-skill.md) via skills.sh - 3.7K combined installs across 9 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 25 stars, no LICENSE file, `main` branch, last pushed 2026-08-21, nine skills at `plugins/proxyman/skills/<name>/SKILL.md` with a mirrored `skills/<name>/SKILL.md` set (86 files).
**Category:** Network debugging / API inspection
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 19 Pass, 7 Warn, 1 Fail.

Proxyman Agent Skills is the official skill bundle for Proxyman, a web debugging proxy that inspects, replays and debugs HTTP, HTTPS, WebSocket, device and application traffic. The nine listings cover installation, every macOS App Settings tab, certificate lifecycle and recovery, MCP connection and the full MCP surface, live documentation lookup, debugging-tool workflows, licensing, `proxyman-cli`, and HTTPS capture across devices and runtimes.

Proxyman MCP controls a running local app through its bundled stdio bridge rather than a cloud API, and the bundle is packaged for both a Claude Code plugin and a self-contained `plugins/proxyman/` directory. The skills route by situation: download-setup when Proxyman is absent, mcp-setup when tools are missing, traffic-debugging to operate the MCP surface, and https-capture to make device traffic decrypt.

## Installation

The README installs all skills with one command:

```bash
npx skills add ProxymanApp/proxyman-SKILL.md/skills
```

Individual skills:

```bash
npx skills add ProxymanApp/proxyman-SKILL.md --skill proxyman-download-setup
```

For manual install, clone the repo and copy the desired folders under `skills/` into the agent's skills directory, then restart or reload the agent. Note the skills.sh source slug uses the lowercase form (`proxymanapp/proxyman-skill.md`) while the README spells the repo `ProxymanApp/proxyman-SKILL.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| proxyman-traffic-debugging | 685 | Inspect and debug HTTP, HTTPS and WebSocket traffic through the full Proxyman MCP surface. |
| proxyman-mcp-setup | 574 | Connect an agent to the bundled stdio MCP bridge and fix handshake or tool-discovery errors. |
| proxyman-download-setup | 461 | Download, install, launch and prepare Proxyman on macOS, Windows or Linux. |
| proxyman-debugging-tools | 395 | Fetch current official docs for Breakpoint, Map Local/Remote, Scripting, Compose and other tools. |
| proxyman-https-capture | 338 | Configure and troubleshoot HTTPS capture across devices, simulators, browsers and containers. |
| proxyman-cli | 334 | Discover and use the installed proxyman-cli for proxy control, licenses, logs and rules. |
| proxyman-app-settings | 315 | Inspect, explain, audit and safely change Proxyman macOS App Settings. |
| proxyman-certificates-recovery | 305 | Manage Proxyman certificates and destructive recovery workflows on macOS. |
| proxyman-license-management | 292 | Activate, unlink, revoke, transfer and manage Proxyman licenses and device seats. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Debugging traffic is where agents hit a wall: they can see a request in code but not on the wire. Proxyman wraps a full debugging proxy behind MCP, so an agent can inspect, filter, replay and modify requests without leaving its workflow. The bundle's routing discipline is the reusable part: it maps a symptom (tools missing, traffic not decrypting, a settings lock) to the one skill that owns it, instead of dumping the whole manual on every question. The skills also carry hard safety rules worth copying: keep redaction enabled, never store captured secrets or license keys in logs, and treat the installed Settings UI and live MCP tool list as authoritative over stale docs.

## Usage

| You say | What happens |
|---|---|
| "Proxyman is installed but my agent sees no tools" | Loads proxyman-mcp-setup and walks the stdio bridge and handshake. |
| "Why is this API call failing?" | Uses proxyman-traffic-debugging to inspect and replay the flow. |
| "Set up HTTPS capture on my Android emulator" | Loads proxyman-https-capture for the emulator configuration. |
| "Where does this preference live and why is it locked?" | Uses proxyman-app-settings to find and explain the setting. |
| "Move my license to a new Mac" | Uses proxyman-license-management to unlink and transfer the seat. |
| "Run a proxyman command from a script" | Uses proxyman-cli to discover and run the CLI syntax. |

## Verification

Confirm the skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ProxymanApp/proxyman-SKILL.md/main/skills/proxyman-traffic-debugging/SKILL.md | head -12
```

After installing, confirm Proxyman is running and Settings > MCP > MCP Server is enabled; the MCP bridge is a local stdio process, not a fixed HTTP URL.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| proxyman-traffic-debugging | Pass | Pass | Warn |
| proxyman-mcp-setup | Pass | Pass | Pass |
| proxyman-download-setup | Pass | Pass | Fail |
| proxyman-debugging-tools | Pass | Pass | Warn |
| proxyman-https-capture | Pass | Pass | Warn |
| proxyman-cli | Pass | Pass | Warn |
| proxyman-app-settings | Pass | Pass | Warn |
| proxyman-certificates-recovery | Pass | Pass | Warn |
| proxyman-license-management | Pass | Pass | Warn |

The sample covers 9 of 9 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; on Snyk, proxyman-download-setup carries the only Fail and seven listings carry Warn. The skills treat certificate imports, trust changes and factory resets as sensitive, so keep Redact Sensitive Data Before Sending to AI enabled and never store keys, passwords or captured secrets in skills, logs or reports.

## Limitations

- Snapshot data, verified 2026-12-19: 3,699 combined installs across 9 indexed listings; 25 GitHub stars; no LICENSE file; last pushed 2026-08-21. Counts drift over time.
- The repo has no LICENSE file at the root, so treat it as source-available rather than clearly permissively licensed.
- The skills only describe and drive a local Proxyman install; they do not bundle the app, the bridge executable or a license, so Proxyman must be installed and running first.
- The source slug on skills.sh is lowercase (proxymanapp/proxyman-skill.md) while the README's install commands use ProxymanApp/proxyman-SKILL.md; both point at the same repo.
- MCP preview redaction does not sanitize exported HAR or Proxyman log files, so exports can still contain raw traffic.

## Related

- [NodeOps Skills - CreateOS Cloud Deployment Setup](/hermes/skills/catalog/nodeops-skills-setup)
- [Prismic Skills - Headless CMS Agent Skill Setup](/hermes/skills/catalog/prismicio-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Route by symptom first: tools missing is mcp-setup, traffic not decrypting is https-capture, everything else flows through traffic-debugging.
- Keep Redact Sensitive Data Before Sending to AI on unless raw data is explicitly approved.
- Fetch https://docs.proxyman.com/llms.txt when current product behavior matters; treat it as the live reference.
- Preserve backups outside Proxyman-managed folders before running destructive certificate or factory-reset recovery.
- For scripted operations, read version-matched `proxyman-cli mcp` help before writing automation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
