---
title: "Openverse Dev Skill - Blockchain Development Setup"
description: "openlab-openos/openverse-dev-skill: 0.1K combined installs across 1 listing; a kit-first skill for Openverse dApps, Anchor programs and testing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openlab-openos-openverse-dev-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "openverse", "anchor", "solana", "blockchain"]
---

# Openverse Dev Skill - Setup Guide

**Source:** [openlab-openos/openverse-dev-skill](https://www.skills.sh/openlab-openos/openverse-dev-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-09-24, one skill at `skills/openverse-dev/SKILL.md` with a references tree, 45 files.
**Category:** Openverse blockchain development (Anchor and Pinocchio programs, wallets, transactions, testing)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

A single comprehensive Agent Skill for modern Openverse development (July 2026 best practices). Openverse is a Solana-family chain with its own BTG token; the skill is kit-first, covering wallet connection and signing flows, transaction building, Anchor 1.1 and Pinocchio programs, Codama client generation, Surfpool/LiteSVM/Mollusk testing, security hardening, confidential transfers and native staking.

It ships progressive-disclosure references (Kit, web3.js interop, frontend, testing, IDL codegen, payments, security, RPC lookups, OpenSwap, staking) and works with any agent that reads SKILL.md: Claude Code, Codex and ChatGPT desktop, GitHub Copilot, Gemini CLI, Cursor, Windsurf, Cline and OpenCode.

## Installation

```bash
npx skills add openlab-openos/openverse-dev-skill
```

Or clone and run the install script: `./install.sh` (user-level), `./install.sh --project` (project-level), `./install.sh --link` (symlink). Manual install copies `skills/openverse-dev/` into `.claude/skills/` and `.agents/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openverse-dev | 142 | Build, test and audit Openverse dApps and Anchor/Pinocchio programs with wallet, transaction and Surfpool guidance. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Blockchain development has a steep, versioned toolchain: Anchor and Openverse CLI versions, GLIBC errors and dependency conflicts are the norm. This skill encodes the compatibility matrix and common-error mappings so an agent resolves a GLIBC_2.39 failure or an Anchor 0.32 to 1.1 upgrade instead of guessing.

The skill is opinionated and explicit about defaults: @solana/kit v7 first, Anchor 1.1 default, Pinocchio for performance, Surfpool for integration tests. And it is safe by default: dev/test tooling only, devnet/localnet default, never moving real funds without wallet-approved signing.

For Hermes agents, the progressive-disclosure layout is a model for a single skill that covers a large surface: a lean SKILL.md plus references loaded only for the task at hand.

## Usage

| You say | What happens |
|---|---|
| "Set up a Next.js app with Openverse wallet connection" | Loads the skill and scaffolds a Kit wallet plugin flow. |
| "Write an Anchor program for a simple escrow" | Produces Anchor program structure with state layout and compute-unit guidance. |
| "Convert this program to Pinocchio" | Returns a Pinocchio rewrite for better compute-unit efficiency. |
| "Migrate this web3.js v1 script to v3" | Routes through the kit-web3-interop reference for a v3/Kit migration. |
| "I'm getting GLIBC_2.39 not found" | Looks up the common-errors reference for the matching fix. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openlab-openos/openverse-dev-skill/main/skills/openverse-dev/SKILL.md | head -12
```

After installing, confirm the skill is present and check the compatibility-matrix reference before version-sensitive work.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openverse-dev | Pass | Pass | Pass |

The single sampled skill scores 3 Pass across Gen Agent Trust Hub, Socket and Snyk.

## Limitations

- Snapshot data, verified 2026-12-26: 142 combined installs across 1 indexed listing; 1 GitHub star; MIT; last pushed 2026-09-24. Counts drift over time.
- A single-skill, single-author repo with 1 GitHub star and a modest install count.
- Requires Node.js 20.18+, the Rust toolchain, Openverse CLI and Anchor CLI.
- Dev/test tooling only; it generates code and commands but never holds keys or moves funds.
- Openverse is a smaller Solana-family chain, so the audience and ecosystem support are narrower than mainline Solana.

## Related

- [Solana Dev Skill - Official Blockchain Development](/hermes/skills/catalog/solana-dev-skill-setup)
- [SendAI Skills - Solana Agent Skill Marketplace Setup](/hermes/skills/catalog/sendaifun-skills-setup)
- [Solidity Agent Kit - Solidity and DeFi Dev Skills Setup](/hermes/skills/catalog/0xlayerghost-solidity-agent-kit-setup)
- [Solana Mobile Skills - Android Wallet Dev Setup](/hermes/skills/catalog/solana-mobile-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Default to @solana/kit v7 clients; use web3.js v3 only as the legacy migration target.
- Keep everything on devnet/localnet until you explicitly approve a mainnet operation with wallet signing.
- Read the compatibility-matrix reference before any Anchor or Openverse CLI version change.
- Use Surfpool for integration tests (mainnet forking and cheatcodes) and LiteSVM/Mollusk for unit tests.
- Generate typed clients with Codama instead of hand-writing IDL bindings.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
