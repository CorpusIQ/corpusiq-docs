---
title: "Keeper Agent Kit - Secrets Manager Skills Setup"
description: "keeper-security/keeper-agent-kit: 0.4K combined installs across 3 listings; Keeper Secrets Manager and Commander skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/keeper-security-keeper-agent-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "secrets management", "vault", "pam", "security"]
---

# Keeper Agent Kit - Setup Guide

**Source:** [keeper-security/keeper-agent-kit](https://www.skills.sh/keeper-security/keeper-agent-kit) via skills.sh - 0.4K combined installs across 3 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 16 stars, NOASSERTION license (LICENSE.md present), `main` branch, last pushed 2026-11-25, 3 plugins at `plugins/<name>/skills/<name>/SKILL.md` with reference guides (51 files).
**Category:** Secrets management / privileged access
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 2 Warn, 1 Fail.

Keeper Agent Kit teaches coding agents to use Keeper Secrets Manager (KSM) and Keeper Commander from the terminal, so an agent can retrieve and inject secrets, manage vaults and run enterprise admin workflows without putting credentials in chat or source control. The three plugins split by CLI: keeper-secrets drives the `ksm` CLI, keeper-admin drives the `keeper` (Commander) CLI, and keeper-setup installs and configures both.

The kit targets the leak-prone part of agent workflows. Instead of an agent hardcoding a token it found, keeper-secrets prefers `ksm exec` to inject secrets as environment variables and `ksm interpolate` to place them into config files, while keeper-admin covers users, teams, PAM and privileged access.

## Installation

Pick one path. The Claude Code marketplace:

```bash
/plugin marketplace add Keeper-Security/keeper-agent-kit
/plugin install keeper-secrets@keeper-security
```

Any agent via the skills CLI:

```bash
npx skills add Keeper-Security/keeper-agent-kit
```

Target a specific agent or install globally:

```bash
npx skills add Keeper-Security/keeper-agent-kit -a cursor
npx skills add Keeper-Security/keeper-agent-kit -a claude-code
npx skills add Keeper-Security/keeper-agent-kit -a codex
npx skills add Keeper-Security/keeper-agent-kit -g
```

Manual install: clone the repo and copy the plugin skill folders into your agent's skills directory, for example for Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r plugins/*/skills/* ~/.claude/skills/
```

Prerequisites are a Keeper Security account, the KSM and Commander CLIs, and Python 3.10+; the keeper-setup skill walks through first-time setup.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| keeper-secrets | 148 | Retrieve, inject and manage secrets via the KSM CLI (ksm). |
| keeper-setup | 140 | Install and configure KSM CLI and Commander, profiles and login. |
| keeper-admin | 133 | Manage vault records and enterprise admin via Keeper Commander. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Secret handling is where agent automation most often goes wrong: a token ends up in a prompt, a commit or a log. These skills give the agent a correct pattern instead, so "get me the API key for this service" becomes `ksm exec` or `ksm interpolate` rather than a hardcoded literal.

The keeper-admin skill extends the same discipline to privileged access: user and team management, PAM, rotation and remote sessions all run through the `keeper` CLI, with the agent guided by reference files for endpoint privileges, enterprise management and MSP workflows.

For a security-conscious builder, the kit is a concrete way to let an agent operate on secrets and access without ever holding a long-lived credential in its context.

## Usage

| You say | What happens |
|---|---|
| "Help me inject secrets from Keeper into my app" | keeper-secrets uses ksm exec to set environment variables. |
| "How do I set up KSM?" | keeper-setup walks through install, profile and login. |
| "Create a KSM application" | keeper-admin provisions the application through Commander. |
| "Rotate this password" | keeper-admin configures rotation. |
| "Interpolate secrets into my config file" | keeper-secrets runs ksm interpolate. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Keeper-Security/keeper-agent-kit/main/plugins/keeper-secrets/skills/keeper-secrets/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Keeper-Security/keeper-agent-kit/main/plugins/keeper-admin/skills/keeper-admin/SKILL.md | head -12
```

After installing, confirm the CLIs are on PATH (`ksm --version` and `keeper --version`) before running any secret or admin command.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| keeper-secrets | Pass | Warn | Pass |
| keeper-setup | Pass | Pass | Warn |
| keeper-admin | Pass | Pass | Fail |

The sample covers 3 of 3 indexed listings: 6 Pass, 2 Warn and 1 Fail verdicts. The single Fail is a Snyk result on keeper-admin; the Warns are Socket on keeper-secrets and Snyk on keeper-setup. Review keeper-admin's security page before granting an agent enterprise admin scope.

## Limitations

- Snapshot data, verified 2026-12-20: 421 combined installs across 3 indexed listings; 16 GitHub stars; NOASSERTION license; last pushed 2026-11-25. Counts drift over time.
- The GitHub API reports NOASSERTION even though the repo ships a LICENSE.md; treat the terms as unverified until you read that file.
- The skills assume the KSM and Commander CLIs are installed and the account is configured; keeper-setup only guides the install.
- keeper-admin carries a Snyk Fail verdict and grants broad enterprise admin scope; gate it behind a least-privilege account.
- The install path is Claude Code and Cursor plugin marketplaces plus the skills CLI; the SKILL.md files themselves are plain markdown any agent can read.

## Related

- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)
- [Factory Plugins - Official Plugin Marketplace Setup](/hermes/skills/catalog/factory-plugins-setup)
- [Pulumi Agent Skills - Infrastructure as Code Setup](/hermes/skills/catalog/pulumi-agent-skills-setup)
- [Tons of Skills - Agent Skills Marketplace Platform](/hermes/skills/catalog/tons-of-skills-marketplace-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer keeper-secrets (ksm exec / ksm interpolate) over hardcoding any credential into a prompt, commit or config file.
- Use keeper-setup first if the CLIs are missing; it covers install, profiles and persistent login.
- Gate keeper-admin behind a least-privilege Commander account; it can create users, rotate credentials and open remote sessions.
- Uninstall by removing the skill directories from the agent's skills folder, or with `npx skills remove keeper-secrets` (and the other two).
- Read SECURITY.md for the vulnerability reporting path before deploying in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
