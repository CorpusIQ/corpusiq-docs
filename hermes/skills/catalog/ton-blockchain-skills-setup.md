---
title: "TON Blockchain Skills - Tolk and Acton Development Setup"
description: "ton-blockchain/skills: 1.0K combined installs across 4 listings; reusable coding-agent skills for TON on-chain development in Tolk and Acton."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ton-blockchain-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "ton", "tolk", "smart contracts"]
---

# TON Blockchain Skills - Setup Guide

**Source:** [ton-blockchain/skills](https://www.skills.sh/ton-blockchain/skills) via skills.sh - 1.0K combined installs across 4 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 13 stars, no LICENSE file, `main` branch, last pushed 2026-06-29, each skill a self-contained top-level folder (`<name>/SKILL.md` with `agents/openai.yaml` and `references/`), 15 files.
**Category:** TON blockchain development (Tolk smart contracts, Acton CLI, FunC to Tolk porting)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 10 Pass, 2 Warn, 0 Fail.

ton-blockchain/skills ships four reusable coding-agent skills for TON on-chain development: ton-blockchain (ecosystem context and docs-first navigation), tolk (idiomatic Tolk smart contracts), acton (the Acton CLI workflow) and func2tolk (porting FunC to Tolk). Each skill is a self-contained folder with a SKILL.md, an agents/openai.yaml metadata file and a references/ directory of checklists and command maps.

The README is explicit that skills guide the assistant but do not replace local validation, and points to the Acton docs for getting started. The skills are meant to be mentioned by name in a coding-agent prompt, such as `$acton`, `$tolk`, `$ton-blockchain` or `$func2tolk`.

## Installation

Install the skills globally, per project, or per agent:

```bash
npx skills add https://github.com/ton-blockchain/skills -g
npx skills add https://github.com/ton-blockchain/skills
npx skills add https://github.com/ton-blockchain/skills -a codex
npx skills add https://github.com/ton-blockchain/skills -a claude-code
```

Install an individual skill by changing the final path:

```bash
npx skills add https://github.com/ton-blockchain/skills/acton
npx skills add https://github.com/ton-blockchain/skills/tolk
```

After installation, mention a skill by name in the prompt: `$acton`, `$tolk`, `$ton-blockchain` or `$func2tolk`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ton-blockchain | 312 | Docs-first workflow for TON ecosystem context, standards and concepts. |
| tolk | 259 | Write, review, debug and test idiomatic Tolk smart contracts. |
| acton | 252 | Acton CLI workflow for build, test, deploy, verify and project setup. |
| func2tolk | 195 | Port FunC contracts to idiomatic Tolk preserving TL-B layout and behavior. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

TON smart contracts are unforgiving: wrong storage layout, message dispatch or bounce handling is a loss of funds, not a build error. These skills give an agent the exact idioms before it edits code, with checklists for typed schemas, serialization and tests, so the model is not guessing against the TON documentation.

The acton skill routes the agent through the correct CLI commands for build, test, deploy and verify, and func2tolk turns a FunC-to-Tolk migration into a compatibility-preserving checklist instead of a rewrite. For an agent that mostly sees Ethereum-style tooling, ton-blockchain is the ecosystem decoder that keeps TVM, cells, BoC and TL-B terminology straight.

The caveat is stated in the README itself: skills guide the assistant but do not replace local validation. Two of four listings carry a Snyk Warn, and the repository has no LICENSE file.

## Usage

| You say | What happens |
|---|---|
| "$tolk review this Jetton wallet contract" | Loads tolk and checks typed message parsing, bounce handling and getter compatibility. |
| "$acton inspect this project" | Loads acton and reports the right build and test commands. |
| "$func2tolk port this FunC contract" | Loads func2tolk and migrates to Tolk preserving storage and message layout. |
| "$ton-blockchain how many references does the cell contain" | Loads ton-blockchain and fetches the relevant TON docs. |
| "Set up a new Tolk project" | Loads acton and scaffolds the project with an Acton.toml. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ton-blockchain/skills/main/tolk/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ton-blockchain/skills/main/ton-blockchain/SKILL.md | head -8
```

After installing, confirm the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ton-blockchain | Pass | Pass | Pass |
| tolk | Pass | Pass | Warn |
| acton | Pass | Pass | Warn |
| func2tolk | Pass | Pass | Pass |

All four listings were sampled, with 10 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells are Snyk for tolk and acton; the Gen Agent Trust Hub and Socket columns are all Pass.

## Limitations

- Snapshot data, verified 2027-01-01: 1,018 combined installs across 4 indexed listings; 13 GitHub stars; no LICENSE file; last pushed 2026-06-29. Counts drift over time.
- No LICENSE file, so redistribution terms are unspecified.
- Skills guide the agent but do not replace local validation (the README's own note).
- A small install base from a single publisher, and tolk and acton carry Snyk Warn verdicts.

## Related

- [NEAR Agent Skills - Blockchain and AI Cloud Setup](/hermes/skills/catalog/near-agent-skills-setup)
- [Bankr Skills - DeFi and Onchain Agent Toolkit](/hermes/skills/catalog/bankrbot-skills-setup)
- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup)
- [OKX OnchainOS Skills - Wallet & DEX Setup](/hermes/skills/catalog/okx-onchainos-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install globally with `-g`, or per agent with `-a codex` or `-a claude-code`.
- Mention skills by name (`$acton`, `$tolk`) in the agent prompt.
- Use `acton func2tolk` as the first step of any FunC migration.
- Confirm commands against the live CLI help before running them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
