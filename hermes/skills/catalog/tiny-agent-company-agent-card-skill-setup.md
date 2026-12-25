---
title: "Agentcard Skill - Virtual Cards for Agents Setup"
description: "tiny-agent-company/agent-card-skill: 0.1K combined installs across 1 listing; gives agents virtual Visa cards to fund a wallet and shop online."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tiny-agent-company-agent-card-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "payments", "virtual cards", "agent shopping"]
---

# Agentcard Skill - Setup Guide

**Source:** [tiny-agent-company/agent-card-skill](https://www.skills.sh/tiny-agent-company/agent-card-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 15 stars, MIT license, `main` branch, last pushed 2026-12-10, one SKILL.md at the root with references/ for setup and integration, 6 files.
**Category:** Agent payments (virtual cards, wallet funding, online shopping)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

The Agentcard skill teaches an agent how to use the Agentcard MCP tools so it can shop online on the user's behalf: save the user's own card in a Vault, issue single-use or multi-use virtual Visa cards funded from a wallet balance, pay at millions of stores and track orders. The user approves each purchase with a passkey, Face ID or voice, or sets a rule ahead of time for purchases that need no tap.

It works with Claude Code, Cursor, Cline, Windsurf and the other agents listed on skills.sh. The skill is the knowledge layer and the MCP server is the tool layer; both are required. This repository is a read-only mirror of the skill in the Agentcard monorepo, with a checksummed published copy.

## Installation

```bash
npx skills add tiny-agent-company/agent-card-skill
claude mcp add --transport http agentcard https://mcp.agentcard.sh/mcp
```

In Cursor, Windsurf and other MCP clients, add `https://mcp.agentcard.sh/mcp` to the client's MCP config file instead. Restart the agent session after adding the server; the tools load when a session starts, and the first tool call opens a browser for OAuth sign-in, so there is no key to paste.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-card | 124 | Manage virtual Visa cards: fund a wallet with Apple Pay or Google Pay, create single-use or multi-use cards, check balances, pay and check out at merchants. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Payments are the highest-stakes capability an agent can have, and this skill wraps them in approval controls rather than handing over a raw card number. Every purchase needs a passkey, Face ID or voice approval unless the user sets a rule first, and the skill explicitly forbids showing a card number unless asked and confirms before any order is placed or card closed.

The two-layer design is the part worth copying: the skill is markdown knowledge that decides which tool to call and in what order, while the MCP server executes the calls. That separation keeps sensitive operations server-side and auditable, and the published copy is checksummed so drift from the monorepo is detectable.

## Usage

| You say | What happens |
|---|---|
| "Buy me a pack of AA batteries" | Reads the buy workflow, calls the buy tool, and the user approves the total with a passkey. |
| "Set up Agentcard for me" | Installs the skill, connects the MCP server and reminds you to restart the session. |
| "Create a single-use card for this subscription" | Issues a virtual Visa card and returns its details on approval. |
| "How much is left on my cards" | Lists cards and checks live balances without exposing credentials. |
| "Close that card" | Closes the card after confirming, since closing is irreversible. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tiny-agent-company/agent-card-skill/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-card | Pass | Pass | Fail |

The single sampled skill carries 2 Pass and 1 Fail across the three scanners, with the Fail cell on Snyk. Gen Agent Trust Hub and Socket both Pass. The repository ships a SECURITY.md and asks that issues be reported to security@agentcard.com.

## Limitations

- Snapshot data, verified 2026-12-24: 124 combined installs across 1 indexed listing; 15 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- The skill only works with the Agentcard MCP server connected; without it, the tools are unavailable until the session restarts.
- This repository is a read-only mirror of the Agentcard monorepo, so edits here are overwritten by the next sync.
- Purchases require user approval (passkey, Face ID or voice) unless a rule is set ahead of time.

## Related

- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Lobstercash CLI Skills - Agent Payments Setup](/hermes/skills/catalog/crossmint-lobstercash-cli-skills-setup)
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup)
- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add the MCP server before the session starts; tools load at session start, so restart after connecting.
- Do not fall back to raw curl against the API; use the MCP tools or the CLI, since internal routes change.
- Set a rule ahead of time only for purchases you really want to skip approval on.
- Keep card details private; the skill shows a card number only when the user asks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
