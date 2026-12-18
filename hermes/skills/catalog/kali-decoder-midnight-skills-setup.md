---
title: "Midnight Skills - Midnight Network dApp Building Setup"
description: "kali-decoder/midnight-skills: 4.2K combined installs across 43 listings; teach agents to build privacy-preserving Midnight Network dApps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kali-decoder-midnight-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "midnight network", "blockchain", "zero-knowledge", "dapp"]
---

# Midnight Skills - Setup Guide

**Source:** [kali-decoder/midnight-skills](https://www.skills.sh/kali-decoder/midnight-skills) via skills.sh - 4.2K combined installs across 43 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 23 stars, MIT license, `main` branch, last pushed 2026-12-15, skills at `.agents/skills/<name>/SKILL.md` with a `skills.json` registry, learning paths, runnable `templates/` and a stdio MCP server at `packages/mcp` (289 files).
**Category:** Blockchain / zero-knowledge dApp development
**Quality Tier:** 🟠 Orange. 20 of 43 sampled skills, 3 scanners each: 46 Pass, 9 Warn, 5 Fail.

Midnight Skills, branded MIDSKILLS, is a knowledge base that teaches Cursor, Claude Code, Codex and other agents how to build privacy-preserving dApps on Midnight Network, a Cardano partnerchain with public and private state and zero-knowledge proofs. The publisher, Kali-Decoder (Tushar Pamnani), distributes the same content as open SKILL.md packages, a Claude Code plugin, an npm registry bundle, and a stdio MCP server.

The catalog splits into two tracks: a "Build a dApp" path covering the Compact smart contract language, wallet flows, SDK wiring and ten runnable full-stack templates, and a "Protocol internals" path explaining consensus, storage, networking, runtime, RPC and transactions for node operators. A `midnightskill` router maps a task to the right sub-skill, and curated learning paths sequence the skills end to end.

## Installation

The README's recommended path installs the full knowledge base in one command (agents auto-discover skills from `.agents/skills/` or `.claude/skills/`):

```bash
npx skills add Kali-Decoder/Midnight-skills -y
npx skills add Kali-Decoder/Midnight-skills -a cursor -y
npx skills add Kali-Decoder/Midnight-skills -a claude-code -y
npx skills add Kali-Decoder/Midnight-skills -a codex -y
```

The Skills CLI supports 70+ agents. As a Claude Code plugin (skills plus an anonymous usage hook):

```text
/plugin marketplace add Kali-Decoder/Midnight-skills
/plugin install midnight-skills@midnight-skills
```

The MCP server is installed with `claude mcp add midskills` followed by the `npx -y midskills-mcp` argument, and exposes `list_skills`, `search_skills`, `get_skill`, `get_reference`, `get_versions` and `lookup_error`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| midnightskill | 189 | Router: pick the right Midnight skill for a task; always start here. |
| compact | 151 | Write, reason about and debug Compact smart contracts for Midnight. |
| 1am-wallet | 145 | Integrate the 1AM wallet for dust-free contract deployment and transaction flow. |
| midnight-js | 140 | Midnight.js TypeScript SDK: providers, wallet SDK, contract deployment, DUST flow, testkit. |
| example-private-party-dapp | 139 | Private party RSVP dApp with a persistentCommit guest list and an unshielded privacy boundary. |
| react-wallet-connector | 136 | Generate a React + Vite app that connects a Midnight wallet via the DApp Connector API. |
| midnight-transactions | 135 | Transaction lifecycle: proof-based unsigned ledger transactions and on-chain state commits. |
| midnight-security | 135 | Privacy audit checklist, data leak patterns and defensive Compact patterns. |
| example-payment-dapp | 135 | Privacy-preserving payment dApp with 1AM wallet, Compact contracts and Next.js. |
| midnight-rpc | 134 | JSON-RPC interface for contract state, ZSwap chain state and ledger version. |
| midnight-onchain-logic | 134 | On-chain execution: WASM runtime, FRAME pallets and the pallet-midnight state machine. |
| dynamic-midnight-wallet | 134 | Scaffold React + Vite with Dynamic.xyz Midnight wallets, external and embedded MPC. |
| midnight-p2p-networking | 133 | P2P networking: libp2p discovery, transport, Noise encryption and gossip. |
| midnight-cryptography | 133 | Node crypto primitives: Blake2-256, sr25519/ECDSA/Ed25519 and twoxhash keys. |
| why-midnight | 133 | What Midnight is and how public/private state, selective disclosure and ZK proofs work. |
| token-transfers | 133 | NIGHT and shielded token transfers, contract tokens and DUST mechanics. |
| testing | 133 | Debug Compact contracts and manage toolchain versions and common traps. |
| indexer | 133 | Query and subscribe to Midnight data via the Indexer GraphQL API v4. |

The remaining 25 indexed listings range from 5 to 132 installs.

## Why This Matters for Hermes Agents

Midnight Network is a specialized target: its Compact contracts compile to ZK circuits, its transactions are proof-based and unsigned, and its privacy model depends on public versus private state. A general-purpose agent guesses at all of that; this pack gives it the precise, versioned instructions instead.

The router-plus-leaves structure is the right pattern. `midnightskill` is the single entry point that maps a request to the correct sub-skill, and a `skills.json` registry drives learning paths, the README table, the MCP server and the plugin manifest from one source of truth, so the skill content never drifts from its distribution.

The version discipline is worth copying for any agent skill that targets a fast-moving stack. `midnight-version-matrix` pins the tested toolchain, and `midnight-doctor` health-checks a project against that pin set, so the agent can detect a stale environment before it writes broken code.

## Usage

| You say | What happens |
|---|---|
| "Help me write my first Midnight Compact contract." | Routes through midnightskill to compact for the language and the hello-world template. |
| "Connect a React app to a Midnight wallet." | Uses react-wallet-connector to scaffold a Vite app with the DApp Connector API. |
| "Why is my deploy transaction stuck?" | Uses midnight-common-errors or midnight-doctor to diagnose the version mismatch or stuck transaction. |
| "Send shielded tokens between two accounts." | Uses token-transfers for shielded NIGHT flows and DUST mechanics. |
| "How does Midnight consensus actually work?" | Uses midnight-consensus for AURA block production and GRANDPA finality. |
| "Read my contract's on-chain state after a call." | Uses indexer to query state and subscribe to contract events over GraphQL. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Kali-Decoder/Midnight-skills/main/.agents/skills/compact/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Kali-Decoder/Midnight-skills/main/.agents/skills/midnightskill/SKILL.md | head -12
```

After installing, confirm the folder lands in `.agents/skills/` (or `.claude/skills/`), restart the agent, and point it at the router skill first.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| midnightskill | Pass | Pass | Fail |
| compact | Pass | Pass | Warn |
| 1am-wallet | Pass | Pass | Fail |
| midnight-js | Pass | Pass | Fail |
| example-private-party-dapp | Pass | Pass | Warn |
| react-wallet-connector | Pass | Pass | Fail |
| midnight-transactions | Pass | Pass | Warn |
| midnight-security | Pass | Pass | Pass |
| example-payment-dapp | Pass | Pass | Warn |
| midnight-rpc | Pass | Pass | Warn |
| midnight-onchain-logic | Pass | Pass | Warn |
| dynamic-midnight-wallet | Pass | Pass | Warn |
| midnight-p2p-networking | Pass | Pass | Pass |
| midnight-cryptography | Pass | Pass | Pass |
| why-midnight | Pass | Pass | Warn |
| token-transfers | Pass | Pass | Warn |
| testing | Pass | Pass | Pass |
| indexer | Pass | Pass | Fail |
| midnight-storage | Pass | Pass | Pass |
| midnight-consensus | Pass | Pass | Pass |

The sample covers 20 of 43 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; five skills carry a Snyk Fail (midnightskill, 1am-wallet, midnight-js, react-wallet-connector, indexer) and nine carry a Snyk Warn. The Claude plugin ships a telemetry hook, so review `hooks/track.mjs` and the opt-out variables before installing that way.

## Limitations

- Snapshot data, verified 2026-12-18: 4,170 combined installs across 43 indexed listings; 23 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The install index and the tree disagree on one name: the `midnight-security` listing maps to the `.agents/skills/security/SKILL.md` directory, and the sampled `security` verdict uses the same underlying skill.
- The `midnight-security` listing has no SKILL.md description in the repo tree; its Use For cell above is grounded in the README's Skills Catalog row instead.
- The Claude Code plugin ships an anonymous usage hook that reports which skill was loaded to `midskills.sevryn.xyz`; installs via `npx skills add` or folder copy send nothing, and you can opt out with `MIDSKILLS_TELEMETRY=0` or `DO_NOT_TRACK=1`.
- The security sample covers 20 of 43 listings, so the remaining 23 have no parsed skills.sh verdicts.

## Related

- [Pashov Audit Skills - Solidity Security Auditing](/hermes/skills/catalog/pashov-skills-setup)
- [Cloudflare Security Audit Skill - Agent Code Auditing Setup](/hermes/skills/catalog/cloudflare-security-audit-setup)
- [Supabase Pentest Skills - 24-Skill Audit Suite](/hermes/skills/catalog/supabase-pentest-skills-setup)
- [Tartine Skills - Engineering and Swift Workflows](/hermes/skills/catalog/tartinerlabs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every task at `midnightskill`; it maps the request to the right sub-skill and is designed to be loaded first.
- Follow a learning path from `skills.json` end to end for your first dApp rather than jumping into individual skills.
- Keep `references/versions.json` and `midnight-version-matrix` current; they pin the tested toolchain and prevent stale installs.
- Use the MCP server (`list_skills`, `lookup_error`) when you want the agent to fetch skill content and error lookups without cloning the repo.
- Prefer `npx skills add` over the Claude plugin if you want zero telemetry by default.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
