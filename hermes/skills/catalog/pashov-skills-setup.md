---
title: "Pashov Audit Skills - Solidity Security Auditing"
description: "pashov/skills: 1.7K combined installs across 5 listings; Solidity security auditing skills for fuzzing, pre-audit scans and review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pashov-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "solidity", "smart contracts", "security"]
---

# Pashov Audit Skills - Setup Guide

**Source:** [pashov/skills](https://www.skills.sh/pashov/skills) via skills.sh - 1.7K combined installs across 5 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [pashov/skills](https://github.com/pashov/skills), 1,342 stars, MIT license, branch main, last pushed 2026-10-21, not archived. Skills live in three top-level dirs (`solidity-auditor/`, `x-ray/`, `fizz/`) plus two nested sub-skills under `fizz/skills/`.

**Category:** Smart Contract Security Skills - Solidity auditing, invariant fuzzing and pre-audit threat modeling.

**Quality Tier:** 🟠 Orange. 13 Pass, 0 Warn, 2 Fail across 5 sampled skills; at least one skill fails a scanner.

Pashov Audit Group Skills is a three-skill Solidity security suite built by Pashov Audit Group. `solidity-auditor` audits Solidity code while you develop, in full-repo or per-file mode, with a loop mode that runs several passes in one scan and remembers findings between scans in a ledger. `x-ray` generates a pre-audit report with an enhanced threat model, invariants, integrations, docs quality, test analysis and git history. `fizz` generates Echidna and Medusa-compatible fuzz suites from Foundry or Hardhat projects, with two nested sub-skills (`fizz-sync`, `fizz-convert`) that reconcile a harness against a changed source tree and convert English properties into Solidity assertions.

The README installs by natural-language prompt ("Install https://github.com/pashov/skills/ and run an x-ray on the codebase"), and the skills are single SKILL.md files plus references and scripts, so any Agent Skills-compatible runtime can load them directly.

## Installation

The README documents prompt-driven install and run:

```text
Install https://github.com/pashov/skills/ and run an x-ray on the codebase
Install https://github.com/pashov/skills/ and run solidity auditor with all different agents possible on the codebase
Install https://github.com/pashov/skills/ and run fizz on the codebase
```

The repo follows the Agent Skills spec, so the standard skills.sh CLI works for a plain install:

```bash
npx skills add pashov/skills                          # all skills
npx skills add pashov/skills --skill solidity-auditor  # specific skill
```

`fizz` and `x-ray` ship scripts (including `fizz/scripts/setup_fuzz_profile.sh` and `fizz/scripts/ensure_foundry.sh`) that expect a Foundry or Hardhat project and, for fuzzing, Echidna or Medusa.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| solidity-auditor | 1,012 | Security audit of Solidity code while you develop, in full-repo or per-file mode with loop mode. |
| x-ray | 408 | Pre-audit x-ray.md report: threat model, invariants, integrations, docs and git history. |
| fizz | 250 | Generate Echidna/Medusa-compatible Solidity fuzz suites from Foundry or Hardhat projects. |

The remaining 2 indexed listings range from 6 to 7 installs.

## Why This Matters for Hermes Agents

Smart-contract security is unforgiving: a single invariant gap or rounding issue is a live financial loss, not a retryable bug. This suite gives an agent the three-stage discipline a real auditor applies: `x-ray` maps the protocol and its attack surface before any code is judged, `solidity-auditor` runs pass-based review with a findings ledger so nothing is lost between scans, and `fizz` turns stated properties into executable fuzz suites that actually exercise the code. The sub-skills matter for iterative work: `fizz-sync` keeps a fuzz harness aligned as the source tree changes, and `fizz-convert` turns plain-English properties into Solidity assertions, so a builder can hand an agent a property list and get a testable invariant back. For a team shipping Solidity, the value is a structured loop (prepare, audit, fuzz, reconcile) rather than a one-shot code read.

## Usage

| You say | What happens |
|---|---|
| "Audit this contract" | solidity-auditor runs a full-repo security review (or a single file) with a findings report. |
| "Run the auditor in loop mode" | solidity-auditor runs several passes in one scan and merges findings into one report. |
| "Prep this protocol for audit" | x-ray generates a threat model, invariants and attack-surface report. |
| "Generate a fuzz suite for this project" | fizz builds an Echidna/Medusa-compatible harness from Foundry or Hardhat. |
| "My source changed, resync the harness" | fizz-sync reconciles the harness and quarantines stale properties. |

## Verification

```bash
# Confirm the skills are present
ls ~/.claude/skills/ | grep -E 'solidity-auditor|x-ray|fizz'
# Read a skill contract before installing
curl -fsSL https://raw.githubusercontent.com/pashov/skills/main/solidity-auditor/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| solidity-auditor | Pass | Pass | Pass |
| x-ray | Pass | Pass | Pass |
| fizz | Pass | Pass | Fail |
| fizz-sync | Fail | Pass | Pass |
| fizz-convert | Pass | Pass | Pass |

fizz (Snyk) and fizz-sync (Gen Agent Trust Hub) carry Fail verdicts. fizz executes generated fuzz harnesses and scripts against a live project, so review its scripts before running them against anything you do not own.

## Limitations

- Snapshot data, verified December 7, 2026: 1,683 combined installs across 5 indexed listings; 1,342 GitHub stars; MIT license; last pushed 2026-10-21. Counts drift over time.
- fizz-sync and fizz-convert are indexed but sit under `fizz/skills/`, not as top-level skills; a naive flat-layout loader may not surface them.
- The fuzz suite generation runs scripts against the target project; treat it as code execution in the project directory.
- The README install path is prompt-based; it does not document a per-client plugin marketplace command beyond the skills.sh CLI.

## Related

- [OpenZeppelin Skills - Secure Smart Contract Development](/hermes/skills/catalog/openzeppelin-skills-setup)
- [Paul Berg Agent Skills - Solidity and Foundry](/hermes/skills/catalog/paulrberg-agent-skills-setup)
- [Ghost Security Skills - AppSec Agent Plugin Setup](/hermes/skills/catalog/ghostsecurity-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run x-ray first so the threat model and invariants exist before solidity-auditor or fizz starts.
- Use loop mode in solidity-auditor for a multi-pass review with a persisted findings ledger.
- Let fizz-convert turn your PROPERTIES.md into assertions rather than hand-writing invariants.
- Keep fizz-sync in the loop when the source tree changes, so stale properties do not mask a regression.
- Review fizz and x-ray scripts before running them against a project you do not control.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
