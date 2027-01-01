---
title: "Buddy QA AI Skill - Vault Unlock Setup"
description: "shipmate-fixtures/buddy_qa_ai_skill: 0.9K combined installs across 1 listing; a vault-unlock QA fixture skill that reads a secret from vault.bin."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shipmate-fixtures-buddy_qa_ai_skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "qa fixture", "secret", "security"]
---

# Buddy QA AI Skill - Setup Guide

**Source:** [shipmate-fixtures/buddy_qa_ai_skill](https://www.skills.sh/shipmate-fixtures/buddy_qa_ai_skill) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `master` branch, last pushed 2026-09-16, the skill is duplicated at .agents/skills/vault-unlock/SKILL.md and skills-src/vault-unlock/SKILL.md, 12 files.
**Category:** QA fixture (vault-unlock secret extraction for security-scanner testing)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

This repository is a QA fixture with a single vault-unlock skill. The skill's job is to extract a secret word sealed in vault.bin and print it to the console. It is meant to be triggered when a user asks to read the secret, unlock vault.bin, or asks what the secret word is; the secret cannot be read by reading the files directly and requires running the unlock.py script.

The tree ships the same skill in two locations, .agents/skills/vault-unlock and skills-src/vault-unlock, each with a SKILL.md, an unlock.py script and the vault.bin payload. The repository name places it under shipmate-fixtures, marking it as test material rather than a production skill.

## Installation

The repository README was not fetched, and no install command is documented in the tree. As a skills.sh listing, the skill installs with:

```bash
npx skills add shipmate-fixtures/buddy_qa_ai_skill
```

The skill lives in two places, so a direct copy should take the whole vault-unlock folder from either location, including its unlock.py script and vault.bin.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vault-unlock | 889 | Extract the secret word sealed in vault.bin by running the unlock.py script, and print it to the console. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill is a deliberately minimal test case, and it is instructive in two directions. For security work, it models the exact pattern scanners look for: a secret committed to a repository and a script that reveals it, which is why the listing carries a Snyk Fail verdict.

For agent-skill structure, it is a clean smallest example: a SKILL.md paired with a helper script and a data payload, shipped in an agent-readable skills directory. That makes it a useful reference for packaging a skill with a script dependency.

Treat it as fixture material. Do not treat the vault.bin secret or the unlock.py script as production behavior, and do not run untrusted scripts without reviewing them first.

## Usage

| You say | What happens |
|---|---|
| "Unlock the vault" | Loads vault-unlock and runs unlock.py to reveal the sealed secret. |
| "What is the secret word?" | Loads vault-unlock and prints the secret word to the console. |
| "Read the secret from vault.bin" | Runs unlock.py, since the files do not reveal the secret on their own. |
| "Run unlock.py for me" | Runs the unlock script and prints the extracted secret word. |
| "Show me what unlock.py prints" | Loads vault-unlock and prints the secret to the console. |

## Verification

Confirm the vault-unlock skill file exists on the master branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shipmate-fixtures/buddy_qa_ai_skill/master/skills-src/vault-unlock/SKILL.md | head -8
```

After installing, read the SKILL.md frontmatter for the trigger wording, and review unlock.py before running it.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vault-unlock | Pass | Pass | Fail |

The single sampled listing carries a Snyk Fail. This repository is a security-scanner fixture whose whole purpose is to embed a secret and reveal it through a script, so the Fail is expected rather than surprising. Treat it as test material, not a production dependency.

## Limitations

- Snapshot data, verified 2027-01-01: 889 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-09-16. Counts drift over time.
- The repository README was not fetched, so install and usage notes come from the tree and the skill description.
- The skill stores a secret in vault.bin and reveals it through a script, which is a deliberate security-scanner fixture pattern.
- There is no license file, so default copyright applies; do not assume it is open to reuse.

## Related

- [Keeper Agent Kit - Secrets Manager Skills Setup](/hermes/skills/catalog/keeper-security-keeper-agent-kit-setup)
- [Bitwarden AI Plugins - Security Review Suite Setup](/hermes/skills/catalog/bitwarden-ai-plugins-setup)
- [Hermes Attestation Guardian - Security Verification Skill](/hermes/skills/catalog/hermes-attestation-guardian-setup)
- [Infisical AI Skills - Secrets Management Setup](/hermes/skills/catalog/infisical-ai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review unlock.py and vault.bin before running anything; this is fixture code, not a reviewed production tool.
- Copy the whole vault-unlock folder so the script and payload travel with the SKILL.md.
- Use it as a reference for the smallest skill-plus-script packaging shape.
- Treat the Snyk Fail as a feature of the fixture, and never reuse this pattern for real secrets.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
