---
title: "Solidity Agent Kit - Solidity and DeFi Dev Skills Setup"
description: "0xlayerghost/solidity-agent-kit: 1.4K combined installs across 11 listings; Solidity and DeFi skills for Foundry: security, testing and deployment."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/0xlayerghost-solidity-agent-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "solidity", "defi", "foundry", "smart contracts"]
---

# Solidity Agent Kit - Setup Guide

**Source:** [0xlayerghost/solidity-agent-kit](https://www.skills.sh/0xlayerghost/solidity-agent-kit) via skills.sh - 1.4K combined installs across 11 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-12-07, flat `skills/<name>/SKILL.md` layout plus CLAUDE.md.template and openai/evmbench.pdf across 20 files.
**Category:** Solidity and DeFi development with Foundry
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 32 Pass, 0 Warn, 1 Fail.

solidity-agent-kit is a collection of battle-tested agent skills for Solidity smart contract development with Foundry, published by 0xlayerghost. The 11 skills carry auto-invoke triggers so a coding agent loads the right one at the start of a session, before writing .sol files, before testing and before any on-chain operation.

Coverage spans coding, security, testing, deployment, debugging and git workflow, plus token-antiflash design patterns for ERC20 flash-loan protection. The kit targets EVM-compatible chains and ships a CLAUDE.md.template that wires the auto-invoke rules.

## Installation

Install interactively or all at once:

```bash
npx skills add 0xlayerghost/solidity-agent-kit
npx skills add 0xlayerghost/solidity-agent-kit -y
```

Target a specific agent with `--agent claude-code`, `--agent codex`, `--agent cursor` or `--agent windsurf`. Then copy the CLAUDE.md template to your project root so skills auto-invoke:

```bash
curl -sL https://raw.githubusercontent.com/0xlayerghost/solidity-agent-kit/main/CLAUDE.md.template -o CLAUDE.md
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| solidity-audit | 168 | Security audit and review checklist covering 30+ vulnerability types with real exploit cases. |
| defi-security | 158 | Anti-whale, anti-MEV and flash-loan protection plus launch checklists for DeFi contracts. |
| solidity-security | 146 | Private key handling, access control, reentrancy prevention and gas safety. |
| solidity-testing | 145 | Unit, fuzz, invariant, fork, adversarial, differential and regression testing with Foundry. |
| claude-code-usage | 142 | Context management, task strategies and Foundry workflows for each coding session. |
| solidity-coding | 141 | Pragma, naming, project layout, OpenZeppelin selection and anti-patterns for .sol files. |
| solidity-deploy | 138 | Pre-flight checks, forge script commands and post-deployment verification. |
| solidity-debug | 132 | Transaction receipt analysis, gas diagnosis, calldata decoding and revert extraction. |
| git-workflow | 119 | Conventional Commits, PR templates and review rules for Solidity projects. |
| solidity-checklist | 72 | Six-layer verification before any on-chain operation such as cast send or forge script broadcast. |
| token-antiflash | 62 | ERC20 flash-loan protection: cost tracking, same-block cooldown, progressive sell tax and more. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Smart-contract work punishes mistakes permanently, and these skills encode the discipline that keeps an agent out of the expensive failure modes. The auto-invoke design means the checklist, security and deploy rules attach to the right task automatically instead of relying on the agent to remember them.

The security surface is covered twice: solidity-security for the writing phase and solidity-audit for review, with 30+ vulnerability types tied to real exploit cases from 2021 to 2026. solidity-checklist adds a six-layer gate before any transaction or broadcast, which is exactly the kind of check a Hermes agent should run before spending gas or moving value.

For a builder shipping on EVM chains, the kit pairs coding standards, testing coverage and deploy verification into one consistent loop, with a CLAUDE.md template that documents when each skill should fire.

## Usage

| You say | What happens |
|---|---|
| "Audit this smart contract" | Runs solidity-audit against 30+ vulnerability types with exploit cases. |
| "Deploy my contract safely" | Uses solidity-deploy pre-flight checks and forge script commands. |
| "Protect my token from flash loans" | Applies token-antiflash patterns like cost tracking and cooldown. |
| "Write tests for this contract" | Uses solidity-testing for fuzz, invariant and fork tests. |
| "This transaction reverted, why" | Runs solidity-debug to decode calldata and extract the revert reason. |
| "Review my DeFi protocol" | Runs defi-security for anti-whale, anti-MEV and launch checklists. |
| "Before I cast send" | Runs the solidity-checklist six-layer verification. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/0xlayerghost/solidity-agent-kit/main/skills/solidity-audit/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/0xlayerghost/solidity-agent-kit/main/skills/solidity-deploy/SKILL.md | head -12
```

After installing, copy CLAUDE.md.template to the project root and confirm the auto-invoke rules reference the skills you intend to use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| solidity-audit | Pass | Pass | Pass |
| defi-security | Pass | Pass | Pass |
| solidity-security | Pass | Pass | Pass |
| solidity-testing | Pass | Pass | Pass |
| claude-code-usage | Pass | Pass | Pass |
| solidity-coding | Pass | Pass | Pass |
| solidity-deploy | Pass | Pass | Fail |
| solidity-debug | Pass | Pass | Pass |
| git-workflow | Pass | Pass | Pass |
| solidity-checklist | Pass | Pass | Pass |
| token-antiflash | Pass | Pass | Pass |

The sample covers all 11 indexed listings with 32 Pass, 0 Warn and 1 Fail. The single Fail is solidity-deploy on Snyk; the remaining ten skills pass all three scanners. Deployment runs forge scripts against live chains, so review that skill's scripts before granting it network and key access.

## Limitations

- Snapshot data, verified 2026-12-22: 1,423 combined installs across 11 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-12-07. Counts drift over time.
- One sampled skill carries a Snyk Fail (solidity-deploy); the rest pass all three scanners.
- The auto-invoke behavior depends on copying CLAUDE.md.template to the project root; without it the skills are invoked manually.
- The kit is Foundry-centric (forge, cast, anvil) and assumes a Solidity 0.8.24 and OpenZeppelin 5.0.2 baseline.
- The install creates `.agents/`, `.claude/`, `.cursor/` and `.windsurf/` folders with symlinks; add them to .gitignore to keep the repo clean.

## Related

- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy CLAUDE.md.template to CLAUDE.md in the project root so skills auto-invoke without slash commands.
- Run solidity-checklist before every on-chain op, not just deployments.
- Pair solidity-audit with Slither for automated plus manual coverage.
- Point the deploy and debug skills at your chain's RPC configuration before running them.
- Add the generated `.agents/`, `.claude/` and `.cursor/` directories to .gitignore.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
