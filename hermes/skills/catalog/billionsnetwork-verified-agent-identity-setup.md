---
title: "Verified Agent Identity - Decentralized DID Skill Setup"
description: "billionsnetwork/verified-agent-identity: 8.2K combined installs; decentralized identity skill for agents to create, link, prove and verify DIDs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/billionsnetwork-verified-agent-identity-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "decentralized identity", "did", "attestation"]
---

# Verified Agent Identity - Setup Guide

**Source:** [billionsnetwork/verified-agent-identity](https://www.skills.sh/billionsnetwork/verified-agent-identity) via skills.sh - 8.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 751 stars, no LICENSE file, `main` branch, last pushed 2026-09-24, a single root `SKILL.md` with two reference skills (`reference/identity/SKILL.md`, `reference/x402/SKILL.md`) and a `scripts/` directory of Node.js helpers, 36 files.
**Category:** Decentralized identity and attestation (DID creation, human-agent linking, proof generation and verification)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 0 Pass, 3 Warn, 0 Fail.

billionsnetwork/verified-agent-identity is a decentralized identity management toolkit for AI agents built on the iden3 protocol for Billions Network. The single skill lets an agent create, manage, link, prove and verify ownership of decentralized identities (DIDs) with cryptographic signatures, so a person can bind a verified identity to the agent that acts on their behalf.

The repository puts security first: a dedicated SECURITY.md threat model, minimal npm dependencies pinned to audited packages, all key material stored outside the agent workspace under `$HOME/.openclaw/billions/`, optional AES-256-GCM at-rest encryption of private keys, and network calls whitelisted to three domains (resolver.privado.id, billions.network and polygonid.me).

## Installation

Install the skill with skills.sh or ClawHub, then create an identity and link a human to the agent:

```bash
npx skills add BillionsNetwork/verified-agent-identity
npx clawhub@latest install verified-agent-identity
```

Create a new identity from a generated key, or reuse an existing Ethereum private key:

```bash
node scripts/createNewEthereumIdentity.js
BILLIONS_NETWORK_MASTER_KMS_KEY="<your-strong-secret>" node scripts/createNewEthereumIdentity.js --key <your-ethereum-private-key>
```

Generate a verification link that connects a human identity to the agent:

```bash
node scripts/manualLinkHumanToAgent.js --challenge '{"name": "Agent Name", "description": "Short description of the agent"}'
```

Open the printed URL in a browser to finish linking. Only pass a dedicated identity key to `--key`, never an Ethereum wallet key that holds assets.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| verified-agent-identity | 8,195 | Create, link, prove and verify ownership of decentralized identities (DIDs) with cryptographic signatures on Billions Network. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

An agent that acts on a person's behalf needs a way to prove who it belongs to. This skill turns that into a concrete, verifiable step: a decentralized identity the agent creates and manages, plus signed proofs a third party can check. For builders wiring agents into identity-sensitive flows, that is a primitive most agent stacks do not ship.

The design keeps keys out of the agent's workspace and, with a master key set, encrypts them at rest, so an identity key leak does not immediately expose a wallet. The whitelisted network policy means the skill cannot exfiltrate attestations to arbitrary hosts, which matters when an agent runs with file and network access.

The trade-off is maturity: this is a young, single-listing project with no LICENSE file, so treat it as community code and review the threat model before relying on it for anything sensitive.

## Usage

| You say | What happens |
|---|---|
| "Link your agent identity to me" | Starts the identity linking process so a human identity is bound to the agent. |
| "Create a new Ethereum identity for my agent" | Generates a key and creates a new decentralized identity. |
| "Generate a verification link for my agent" | Prints a URL to open in the browser to complete human-agent linking. |
| "Prove ownership of my agent identity" | Produces a cryptographic proof authenticating the agent as that identity. |
| "Verify this proof against the DID" | Checks the proof to confirm identity ownership. |

## Verification

Confirm the skill file and one reference skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/billionsnetwork/verified-agent-identity/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/billionsnetwork/verified-agent-identity/main/reference/identity/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| verified-agent-identity | Warn | Warn | Warn |

The single sampled skill scored Warn on all three scanners (0 Pass, 3 Warn, 0 Fail). There is no LICENSE file in the repository, so treat this as community code and read the bundled SECURITY.md threat model before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 8,195 combined installs across 1 indexed listing; 751 GitHub stars; no LICENSE file; last pushed 2026-09-24. Counts drift over time.
- No LICENSE file is present, so redistribution terms are unspecified.
- Private keys are stored outside the agent workspace under `$HOME/.openclaw/billions/`; encrypt them at rest by setting `BILLIONS_NETWORK_MASTER_KMS_KEY`.
- The skill needs Node.js 20 or newer and npm to run its scripts.
- Only one listing is indexed, and a signed attestation is shared elsewhere only with explicit user consent.

## Related

- [Auth0 Agent Skills - Identity and OAuth Setup](/hermes/skills/catalog/auth0-agent-skills-setup)
- [Hermes Attestation Guardian - Security Verification Skill](/hermes/skills/catalog/hermes-attestation-guardian-setup)
- [IndyKite Skills - Graph Identity and Authorization Setup](/hermes/skills/catalog/indykite-skills-setup)
- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set `BILLIONS_NETWORK_MASTER_KMS_KEY` before creating identities so private keys are encrypted at rest, and run `chmod 700 ~/.openclaw/billions` after first run.
- Pass a dedicated identity key to `--key`, never a wallet key that holds assets.
- Read SECURITY.md first; it documents the full threat model and the plaintext storage rationale.
- Verify the whitelist if you extend the skill: network calls should only reach resolver.privado.id, billions.network and polygonid.me.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
