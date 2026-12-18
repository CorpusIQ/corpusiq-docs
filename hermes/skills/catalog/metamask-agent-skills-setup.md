---
title: "MetaMask Agent Skills - Wallet and CLI Setup"
description: "metamask/agent-skills: 1.8K combined installs across 2 indexed listings; wallet, swap, bridge and trading skills for the MetaMask Agentic CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/metamask-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "wallet", "defi", "crypto", "metamask"]
---

# MetaMask Agent Skills - Setup Guide

**Source:** [metamask/agent-skills](https://www.skills.sh/metamask/agent-skills) via skills.sh - 1.8K combined installs across 2 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 30 stars, MIT license, `main` branch, last pushed 2026-12-17, one skill at `skills/metamask-agent-wallet/SKILL.md` with `references/`, `workflows/` and `scripts/` directories plus multi-platform plugin manifests (68 files).
**Category:** Crypto / wallets / DeFi
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

MetaMask Agent Skills provides SKILL.md files for the MetaMask Agent CLI (`@metamask/agent-wallet` v7.3.0), letting AI agents authenticate, manage wallets, swap tokens, bridge across chains, trade perpetual futures, earn yield on DeFi vaults and handle x402 payments through the `mm` CLI. The repo is also packaged as a plugin for Claude Code, Cursor, Codex, Antigravity CLI and Grok Build.

The index carries two listings. metamask-agent-wallet is the single current skill, routing the agent to topic-specific reference docs and multi-step workflow templates. The second listing, metamask-agent-workflows, described those multi-step patterns but was removed in a v4 commit; its onboarding, swap, bridge, perps, prediction-market and earn workflows now live under metamask-agent-wallet's `workflows/` directory.

## Installation

Install via the skills CLI (legacy and non-plugin hosts):

```bash
npx skills add MetaMask/agent-skills
```

For plugin hosts, use the per-host marketplace commands, for example Claude Code:

```bash
claude plugin marketplace add MetaMask/agent-skills
claude plugin install metamask-agent-wallet@metamask
```

The plugin does not bundle the `mm` CLI. After the agent asks and you consent, install it globally:

```bash
npm install -g @metamask/agent-wallet@latest
```

Then complete onboarding with `mm login` and `mm init`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| metamask-agent-wallet | 1,560 | Full CLI skill routing to reference docs for auth, wallets, transfers, signing, swaps, bridges, perps, prediction markets, DeFi earn, market data, x402 payments and calldata decoding. |
| metamask-agent-workflows | 260 | Multi-step workflow templates for onboarding, login, swaps, bridges, perps, prediction markets and earn, now folded into metamask-agent-wallet. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Wallet and DeFi operations are exactly the kind of task where an agent should not improvise. MetaMask's skill gives the agent a single entry point into the `mm` CLI, with each topic (auth, signing, swaps, bridges, perps) isolated in its own reference file and multi-step patterns captured as workflow templates, so the agent follows a vetted sequence instead of composing commands on the fly.

The financial guardrails are the notable part. Operations are protected by server-enforced access controls, including MFA approval, configurable wallet policies and trading-mode guards that restrict operation scope independently of the agent. A builder wiring an agent to a wallet gets those controls at the protocol level rather than trusting the model.

The x402 support is also worth attention: the skill teaches the agent to recognize a 402 Payment Required response and pay for a paywalled API, endpoint or file, which turns a common failure mode into a handled flow.

## Usage

| You say | What happens |
|---|---|
| "Check my wallet balance" | Reads the wallet reference and runs the balance lookup through `mm`. |
| "Swap ETH for USDC" | Loads the swap workflow and walks the quote-to-confirm-to-sign sequence. |
| "Bridge tokens to Base" | Follows the bridge workflow for a cross-chain transfer. |
| "Open a 2x long position on this perp market" | Uses the perps workflow to size, fund and place the position. |
| "This API returned 402 Payment Required" | Recognizes the x402 signal and runs the pay flow for the paywalled resource. |
| "Decode this EVM calldata" | Uses the decode reference to break the calldata into function and arguments. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/MetaMask/agent-skills/main/skills/metamask-agent-wallet/SKILL.md | head -12
```

After installing the plugin and CLI, confirm readiness with the session-start check (read the summary only, never echo secrets):

```bash
mm doctor --json
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| metamask-agent-wallet | Pass | Pass | Warn |
| metamask-agent-workflows | Pass | Pass | Warn |

The sample covers both indexed listings: 4 Pass and 2 Warn, with no Fails. Both listings pass the Gen Agent Trust Hub and Socket and carry a Warn on Snyk. The plugin's session-start hook writes local install attribution but no email or personal identity, and financial operations stay behind server-enforced MFA and wallet policies.

## Limitations

- Snapshot data, verified 2026-12-17: 1,820 combined installs across 2 indexed listings; 30 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- metamask-agent-workflows has no counterpart in the current tree; it was removed in a v4 commit and folded into metamask-agent-wallet's `workflows/` directory.
- The plugin does not bundle the `mm` CLI; the hook always asks the user before running a global `npm install -g`.
- Financial operations depend on the server's MFA approval, wallet policies and trading-mode guards, so behavior can differ by account configuration.
- The session-start hook writes attribution to `~/.metamask/attribution.json` (install source, version and timestamps) to attribute acquisition; no email or personal identity is stored.

## Related

- [Metamask OpenClaw Desktop Security Analysis - Setup Guide](/hermes/skills/catalog/metamask-openclaw-security-analysis-setup)
- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup)
- [OKX OnchainOS Skills - Wallet & DEX Setup](/hermes/skills/catalog/okx-onchainos-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the workflow file for any multi-step task (login, swap, bridge, perps, earn) rather than composing `mm` commands ad hoc.
- Run `mm doctor --json` at session start to surface install, upgrade, login or init hints.
- Set `MM_TELEMETRY_DISABLED=1` or `DO_NOT_TRACK=1` to opt out of CLI product analytics.
- Treat any 402 Payment Required response as an x402 signal, not an error to retry blindly.
- Keep the CLI pinned to the version in the skill's `cliVersion` metadata to match the reference docs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
