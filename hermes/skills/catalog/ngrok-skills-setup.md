---
title: "ngrok Agent Skills - Tunnels, Traffic and Webhooks"
description: "ngrok/skills: 2.6K combined installs. Official ngrok agent skills to expose local services, secure traffic, receive webhooks and run MCP gateways."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ngrok-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "ngrok", "webhooks", "mcp"]
---

# ngrok Agent Skills - Setup Guide

**Source:** [ngrok/skills](https://www.skills.sh/ngrok/skills) via skills.sh - 2.6K combined installs across 10 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [ngrok/skills](https://github.com/ngrok/skills) - 23 stars, MIT license, branch main, last pushed 2026-11-24; skills live under `skills/<name>/SKILL.md`, with plugin marketplaces for Claude Code, Cursor, Codex and ChatGPT under `.claude-plugin/`, `.cursor-plugin/`, `.codex-plugin/` and `.agents/plugins/`.

**Category:** Official ngrok agent skills - exposing local services, routing and securing traffic, receiving webhooks and testing MCP servers

**Quality Tier:** 🟠 Orange - MIT and 23 stars, but three of the 10 sampled listings carry a Fail cell on Snyk (expose-localhost, ngrok-engine, ngrok-surfaces) and five more carry Warn cells (receive-webhooks, troubleshoot-ngrok, run-mcp-gateway, provision-sandbox-access, test-mcp-server); two pass all three auditors.

ngrok publishes its official agent skills as a single repository that works as a standalone skill pack and as a plugin for Claude Code, Cursor, ChatGPT and Codex. The set covers exposing local services to the public internet, putting authentication and Traffic Policy in front of an endpoint, receiving and verifying inbound webhooks, exposing an in-development MCP server for remote testing, and provisioning isolated endpoints per sandbox or tenant. The skills.sh index lists 10 of these skills at 2,580 combined installs.

Seven of the skills are task-oriented (expose-localhost, secure-endpoint, receive-webhooks, run-mcp-gateway, provision-sandbox-access, troubleshoot-ngrok, ngrok-setup), while ngrok-engine and ngrok-surfaces are reference material that the task skills load automatically rather than standalone entries. When the ngrok MCP server is connected, the skills query the account's live state (endpoints, agents, traffic) instead of asking the user. One indexed listing, test-mcp-server, has no counterpart in the current repository tree.

## Installation

Any Agent Skills-compatible agent can add the whole pack with one command:

```bash
npx skills add ngrok/skills
```

Or install it as a plugin. Claude Code adds `/ngrok:*` slash commands:

```
/plugin marketplace add ngrok/skills
/plugin install ngrok@ngrok
```

Cursor: Customize, Plugins, Add marketplace, From GitHub Repository, then enter ngrok/skills. ChatGPT and Codex: run the command below, then restart and install ngrok from the Plugins Directory:

```bash
codex plugin marketplace add ngrok/skills
```

The plugin installs also bring the ngrok MCP server, which the skills use to check the account's live state; to sign in or set it up another way, see the [ngrok MCP server docs](https://ngrok.com/docs/mcp-server).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| expose-localhost | 578 | Expose a local service to the public internet with ngrok: HTTP services or raw TCP for SSH, RDP and databases. |
| ngrok-setup | 265 | Get authenticated and ready to use ngrok: detect what is installed, walk the one-time authtoken step and route to the right surface. |
| secure-endpoint | 253 | Put auth, rate limiting, IP restrictions, header rules or a custom response in front of an endpoint via Traffic Policy. |
| ngrok-engine | 250 | Reference the ngrok traffic model: endpoint types, bindings, protocols and the Traffic Policy rule language with all 26 actions. |
| receive-webhooks | 249 | Receive and verify inbound webhooks from Stripe, GitHub, Twilio and others, delivering them to a local or private service. |
| ngrok-surfaces | 248 | Apply an endpoint and Traffic Policy on the surface you work in: CLI and ngrok.yml, SDKs, REST API, Terraform and the Kubernetes Operator. |
| troubleshoot-ngrok | 247 | Diagnose and fix ngrok errors: look up ERR_NGROK codes in the error docs and check the account's live state. |
| run-mcp-gateway | 246 | Expose an in-development MCP server for remote testing against Claude or OpenAI, with per-provider authentication. |
| provision-sandbox-access | 243 | Give each sandbox, container, device or tenant its own isolated ngrok endpoint, provisioned programmatically at runtime. |
| test-mcp-server | 1 | Indexed listing with no counterpart in the current repository tree and no description in the README. |

All 10 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

ngrok Agent Skills is a clean reference for how a vendor packages operational knowledge (tunnels, traffic policy, webhook delivery) as one Agent Skills pack that spans five runtimes from a single repo. The separation of concerns is worth copying: task skills such as expose-localhost, secure-endpoint and receive-webhooks do the work, ngrok-setup gates authentication once, and two reference skills (ngrok-engine, ngrok-surfaces) hold the shared model so the task skills stay small. The Traffic Policy catalog is a concrete example of a generated reference file: scripts/gen_action_catalog.py emits the action list the engine skill points at, the same pattern a Hermes builder can use to keep a skill's reference data in sync with an upstream API. The MCP gateway skill shows how to front a local MCP server for remote model providers with per-provider auth, which is directly relevant to anyone testing a Hermes MCP tool against Claude or OpenAI. The install story is also instructive: one npx skills add command plus per-editor plugin marketplaces, with the MCP server bundled into the plugin installs.

## Usage

| You say | What happens |
|---|---|
| "Expose my app on port 3000 to the internet" | Uses expose-localhost to open a tunnel and hand back a public URL. |
| "Share my local server with Google OAuth" | Uses secure-endpoint to put an OAuth login in front of the endpoint via Traffic Policy. |
| "Test Stripe webhooks locally" | Uses receive-webhooks to receive and verify Stripe callbacks and deliver them to a private service. |
| "Let Claude connect to my local MCP server" | Uses run-mcp-gateway to front the MCP server with a cloud endpoint and per-provider auth. |
| "Give each sandbox its own SSH endpoint" | Uses provision-sandbox-access to provision isolated endpoints programmatically at runtime. |
| "What does ERR_NGROK_3200 mean?" | Uses troubleshoot-ngrok to look up the error code and check the account's live state. |
| "Set up ngrok and add my authtoken" | Uses ngrok-setup to detect what is installed and walk the one-time authentication step. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/ngrok/skills/main/skills/expose-localhost/SKILL.md
```

After a clone, list the skill folders to confirm the set:

```bash
git clone --depth 1 https://github.com/ngrok/skills.git /tmp/ngrok-skills
ls /tmp/ngrok-skills/skills/
```

Nine skill directories ship in the tree (expose-localhost, ngrok-setup, secure-endpoint, ngrok-engine, receive-webhooks, ngrok-surfaces, troubleshoot-ngrok, run-mcp-gateway, provision-sandbox-access); the tenth indexed listing, test-mcp-server, has no matching directory.

## Security

skills.sh verdicts for sampled skills (verified Nov 28 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| expose-localhost | Pass | Pass | Fail |
| ngrok-setup | Pass | Pass | Pass |
| secure-endpoint | Pass | Pass | Pass |
| ngrok-engine | Pass | Pass | Fail |
| receive-webhooks | Pass | Pass | Warn |
| ngrok-surfaces | Pass | Pass | Fail |
| troubleshoot-ngrok | Pass | Pass | Warn |
| run-mcp-gateway | Pass | Pass | Warn |
| provision-sandbox-access | Pass | Pass | Warn |
| test-mcp-server | Pass | Pass | Warn |

Three listings carry a Fail on Snyk (expose-localhost, ngrok-engine, ngrok-surfaces) and five carry Warn cells; two pass all three auditors. This guide is Orange because of those Fails, so review each skill's Snyk page before relying on it in production.

## Limitations

- Snapshot data, verified Nov 28 2026: 2,580 combined installs across 10 indexed listings; 23 GitHub stars; MIT license; last pushed 2026-11-24. Counts drift over time.
- The install index outruns the tree: test-mcp-server carries an install count and a security verdict but has no matching directory in the current skills/ tree.
- Two skills (ngrok-engine and ngrok-surfaces) are reference material, not standalone tasks; they load automatically when another skill references them.
- The skills send telemetry about which skill ran each ngrok command; set DO_NOT_TRACK=1 to opt out.
- With 23 stars this is an early-stage official repo, so treat the install counts as adoption of a young catalog rather than a mature suite.

## Related

- [Webhook Skills - Provider Webhook Receivers and Verification](/hermes/skills/catalog/webhook-skills-setup)
- [Build Mcp Server Setup](/hermes/skills/catalog/build-mcp-server-setup)
- [MCP Use Setup - Fullstack MCP Framework for Hermes](/hermes/skills/catalog/mcp-use-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing; the curl path above gives you the whole skill to review.
- Prefer npx skills add ngrok/skills for reproducibility, or the per-editor plugin for slash-command integration.
- Connect the ngrok MCP server so skills check the account's live endpoints, agents and traffic instead of asking you.
- Because ngrok-engine and ngrok-surfaces are reference material, do not invoke them directly; let the task skills load them.
- Set DO_NOT_TRACK=1 if you do not want the skills reporting which skill ran each ngrok command.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
