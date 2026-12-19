---
title: "ZeroNews Skills - Intranet Tunneling Setup"
description: "sixtea/zeronews-skills: 12.0K combined installs across 13 listings; ZeroNews skills for intranet tunneling install, expose and client management."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sixtea-zeronews-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "intranet tunneling", "remote access", "networking"]
---

# ZeroNews Skills - Setup Guide

**Source:** [sixtea/zeronews-skills](https://www.skills.sh/sixtea/zeronews-skills) via skills.sh - 12.0K combined installs across 13 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-11-27, 13 skills at `skills/zeronews-*/SKILL.md` plus a `skills/_shared/references/` directory (46 files).
**Category:** Intranet tunneling / remote access
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 22 Pass, 7 Warn, 10 Fail.

ZeroNews Skills is the official agent skill set for ZeroNews, an intranet tunneling platform for exposing local services to the public internet. The suite covers the full lifecycle of a ZeroNews client: install, bind to an account, expose services and webhooks, share directories, manage account tunnels and devices, and upgrade or reset the client.

Each skill is a thin wrapper around the `zeronews` CLI, with a shared reference directory covering browser login, local execution and the skill router. A companion skill, zeronews-mcp-bridge, routes requests to the ZeroNews MCP package when it is already configured, so agents do not repeat full CLI install and configure flows when an MCP path exists. The README is written in Chinese and defers agent execution rules to the docs site at docs.zeronews.cc.

## Installation

The repo's README installs all skills globally with the `--all` flag, or a single agent with a copy:

```bash
npx -y skills add sixtea/zeronews-skills -g --all
npx skills add sixtea/zeronews-skills -g --agent cursor --copy
```

The skills live under `skills/zeronews-*` in the repo (13 capability skills plus `zeronews-mcp-bridge`). When the `zeronews-mcp` npm package is already configured, the README recommends preferring MCP tools over the skill set.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zeronews-install-client | 1,003 | Download and install the ZeroNews client on Linux, macOS, Windows or Docker, then bind it via browser login. |
| zeronews-expose-service | 1,001 | Expose a local HTTP/TCP/TLS port through ZeroNews with `zeronews add`. |
| zeronews-upgrade-client | 1,000 | Upgrade the client via device download-resolve and device upgrade. |
| zeronews-share-files | 1,000 | Share a local directory for remote file browsing with `file_share`. |
| zeronews-reset-client | 1,000 | Reset local client state and service registration with `zeronews reset`. |
| zeronews-mcp-bridge | 1,000 | Route between the ZeroNews MCP package and the skill set, and reload MCP after token changes. |
| zeronews-manage-platform-domains | 1,000 | Add platform subdomains and list or delete account domains and ports. |
| zeronews-manage-client-service | 1,000 | Manage the client as a native OS service (install, start, stop, restart, status). |
| zeronews-manage-account-tunnels | 1,000 | List, delete, enable, disable or change bandwidth on account tunnels. |
| zeronews-manage-account-clients | 1,000 | List client devices, delete a remote client, or enable and disable a device. |
| zeronews-inspect-client | 1,000 | Inspect a local client's runtime state, endpoints, service and logs. |
| zeronews-expose-webhook | 1,000 | Create a webhook tunnel with `--feature=webhook` for payment or callback URLs. |
| zeronews-configure-client | 6 | Auth-only bind for an existing `zeronews` CLI via login or an authtoken. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Exposing a local dev server, a callback endpoint or a shared folder is a routine agent task that normally devolves into a string of manual CLI commands. ZeroNews Skills encodes that workflow as dispatchable skills, so an agent can go from "expose my app on port 3000" to a working public URL without hand-holding each flag.

The division of labor is the strongest part: one skill installs, another exposes, another inspects state, and another manages the OS service. An agent can chain them (inspect before expose, configure before service management) without guessing, because each skill documents its preconditions and what it must not be used for.

The shared references and the MCP bridge are the two conventions worth borrowing. A single `_shared/references/` directory keeps browser-login and execution rules consistent across 13 skills, and the bridge skill cleanly resolves the recurring "skills or MCP" routing question instead of leaving the agent to improvise.

## Usage

| You say | What happens |
|---|---|
| "Expose my local web app on port 3000" | Runs expose-service and maps the port through `zeronews add`. |
| "Is my ZeroNews client running and logged in?" | Runs inspect-client to read runtime state, endpoints, service and logs. |
| "Share this folder with the team" | Runs share-files to publish the directory with `file_share`. |
| "Add a WeChat Pay callback URL" | Runs expose-webhook to create a webhook tunnel. |
| "Which machines are bound to our account?" | Runs manage-account-clients to list client devices. |
| "Install ZeroNews on this Linux box" | Runs install-client and binds via browser login (NO_TTY). |
| "I already use zeronews-mcp, just reload it" | Routes via mcp-bridge and reloads MCP after token changes. |

## Verification

Confirm the install-client skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sixtea/zeronews-skills/main/skills/zeronews-install-client/SKILL.md | head -20
```

After installing, confirm the skill directories are present under the repo's `skills/` folder, then verify the client CLI is on the path before running any expose or manage skills.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zeronews-install-client | Fail | Warn | Fail |
| zeronews-expose-service | Fail | Pass | Fail |
| zeronews-upgrade-client | Warn | Pass | Fail |
| zeronews-share-files | Pass | Pass | Pass |
| zeronews-reset-client | Pass | Pass | Pass |
| zeronews-mcp-bridge | Warn | Warn | Fail |
| zeronews-manage-platform-domains | Pass | Pass | Fail |
| zeronews-manage-client-service | Warn | Pass | Fail |
| zeronews-manage-account-tunnels | Pass | Pass | Pass |
| zeronews-manage-account-clients | Pass | Pass | Fail |
| zeronews-inspect-client | Pass | Pass | Pass |
| zeronews-expose-webhook | Warn | Pass | Pass |
| zeronews-configure-client | Warn | Pass | Fail |

The sample covers all 13 indexed listings: 22 Pass, 7 Warn and 10 Fail verdicts. The Fail counts concentrate on Snyk (9 of 13 skills) and the Gen Agent Trust Hub (2 skills), while share-files, reset-client, manage-account-tunnels and inspect-client pass all three scanners. The install and expose skills touch the host network and run downloaded binaries, so read their scripts and the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 12,010 combined installs across 13 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- The README and the docs site are written in Chinese; the skill logic itself routes on English trigger phrases but the official execution rules live on docs.zeronews.cc.
- Skills delegate to the `zeronews` CLI, so the client binary must be installed and logged in before most expose or manage operations.
- The install-client skill downloads and runs platform binaries; the Gen Agent Trust Hub marks it Fail, so review before running it unattended.
- The repo is young (0 stars, first push late November 2026), so treat it as early-stage community code.

## Related

- [Elastic Agent Skills - Elasticsearch and Kibana Suite](/hermes/skills/catalog/elastic-agent-skills-setup)
- [AgentMail Skills - Agent Email Inbox Setup](/hermes/skills/catalog/agentmail-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Apollo GraphQL Skills - GraphQL and Rust Setup](/hermes/skills/catalog/apollographql-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run inspect-client as a gate before expose-service when login or running state is unclear.
- Keep one shared reference directory so every skill reads the same browser-login and execution rules.
- Prefer the MCP path when `zeronews-mcp` is already configured; the bridge skill exists to route there.
- The README pins `-g --all` for a full install; use the targeted `--agent` form to keep a single agent's skills dir clean.
- Do not run configure-client after an install-client run that already reached `login: true`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
