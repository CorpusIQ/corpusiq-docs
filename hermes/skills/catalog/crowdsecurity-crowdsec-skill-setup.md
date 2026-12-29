---
title: "CrowdSec Skill - Security Operations Suite Setup"
description: "crowdsecurity/crowdsec-skill: 0.5K combined installs across 3 listings; official CrowdSec skills to run and debug the engine, bouncers and WAF/AppSec."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crowdsecurity-crowdsec-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "security", "crowdsec", "waf"]
---

# CrowdSec Skill - Setup Guide

**Source:** [crowdsecurity/crowdsec-skill](https://www.skills.sh/crowdsecurity/crowdsec-skill) via skills.sh - 0.5K combined installs across 3 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 37 stars, MIT license, `main` branch, last pushed 2026-12-08, three skills under `plugin/skills/<name>/SKILL.md` backed by reference docs, 65 files.
**Category:** Security operations (CrowdSec engine, cscli, bouncers, WAF/AppSec and hub authoring)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 1 Warn, 2 Fail.

CrowdSec publishes this as the official plugin for AI coding agents, bundling three skills that let Claude Code, Codex and Claude.ai install, configure, operate and debug CrowdSec across bare-metal/systemd, Docker, pfSense/OPNsense and Kubernetes/Helm. The operational `crowdsec` skill covers the engine, cscli, bouncers and the WAF/AppSec component; `crowdsec-service-api` drives the premium Console Service API; and `crowdsec-hub-authoring` writes and reviews detection content for the hub.

The three skills are backed by 45 reference documents, most verified against a real CrowdSec environment before shipping.

## Installation

The skill loads automatically once installed. On Claude Code:

```text
/plugin marketplace add crowdsecurity/crowdsec-skill
/plugin install crowdsec@crowdsecurity
```

On Codex:

```text
skill-installer crowdsecurity/crowdsec-skill
```

Or directly with skills.sh:

```bash
npx skills add crowdsecurity/crowdsec-skill
```

On Claude.ai (web), download `crowdsec-skill-vX.Y.Z.zip` from the latest release and upload it in the web skill uploader.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| crowdsec | 366 | Install, configure, operate and debug CrowdSec: cscli, bouncers (firewall, nginx, traefik, caddy), WAF/AppSec, bot detection and fail2ban migration across bare-metal, Docker, Kubernetes and pfSense. |
| crowdsec-service-api | 147 | Drive the premium CrowdSec Console Service API to manage blocklists, allowlists, firewall integrations, ROI metrics and org-level decisions with your API key. |
| crowdsec-hub-authoring | 25 | Write, test and review CrowdSec Hub items: parsers, scenarios, whitelists, collections, contexts and AppSec rules with cscli hubtest. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Firewall and WAF misconfiguration is a common, quiet way to leave a server exposed, and the CrowdSec config surface is wide enough that an agent guessing its way through cscli is a real liability. This plugin replaces guesswork with environment-verified reference material, so a Hermes agent stands up an engine, wires a bouncer and enables the WAF the same way an operator would.

The split between the three skills keeps responsibilities clean. The operational skill deploys and debugs but does not author detection content, so an agent will not silently edit a parser while trying to fix a bouncer; authoring is pushed to `crowdsec-hub-authoring`, which enforces the conventions maintainers use in review.

The Service API skill matters for builders who pay for the premium Console: blocklists, allowlists and firewall feeds are managed programmatically with your API key, and every state change is gated behind an explicit confirmation.

## Usage

| You say | What happens |
|---|---|
| "Install CrowdSec on this server with the nginx bouncer" | Loads `crowdsec` and stands up the engine, bouncer and config. |
| "Deploy CrowdSec in Kubernetes and enroll it in the Console" | Loads `crowdsec` and applies the Helm and enrollment steps. |
| "Enable the WAF/AppSec on my server" | Loads `crowdsec` and deploys and configures the AppSec component. |
| "CrowdSec is not blocking this IP, why?" | Loads `crowdsec` and triages parsing, alerts and bouncer state. |
| "Migrate my fail2ban jails to CrowdSec" | Loads `crowdsec` and converts the jails with the migration reference. |
| "Create a Console blocklist and push these IPs" | Loads `crowdsec-service-api` and manages the blocklist with your API key. |
| "Write a parser for this log format" | Loads `crowdsec-hub-authoring` and authors the hub item with cscli hubtest. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/crowdsecurity/crowdsec-skill/main/plugin/skills/crowdsec/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| crowdsec | Pass | Pass | Fail |
| crowdsec-service-api | Pass | Pass | Fail |
| crowdsec-hub-authoring | Pass | Pass | Warn |

The sample covers all 3 indexed listings, with 6 Pass, 1 Warn and 2 Fail across the three scanners. The two Fail cells are Snyk results on `crowdsec` and `crowdsec-service-api`; the Warn is Snyk on `crowdsec-hub-authoring`.

## Limitations

- Snapshot data, verified 2026-12-29: 538 combined installs across 3 indexed listings; 37 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- The operational `crowdsec` skill does not author detection content; writing parsers, scenarios or WAF rules belongs to `crowdsec-hub-authoring`.
- The `crowdsec-service-api` skill acts on your behalf with your API key; it gates state changes behind confirmation, but still runs against a live cloud environment.
- Claude.ai web install uses a release zip upload rather than a plugin command, so updates are manual there.

## Related

- [Secure Claude Skills - Defense-in-Depth Security Skills](/hermes/skills/catalog/secure-claude-skills-setup)
- [UnitOneAI Security Skills - Security Review Suite Setup](/hermes/skills/catalog/unitoneai-securityskills-setup)
- [SlowMist Agent Security - Agent Security Review Setup](/hermes/skills/catalog/slowmist-slowmist-agent-security-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `crowdsec` for day-to-day operations; reach for `crowdsec-service-api` only when you need cloud blocklists or firewall feeds.
- Confirm before letting an agent change anything on the Service API; the skill gates state changes, but you hold the API key.
- Use `crowdsec-hub-authoring` for any hub PR; it encodes the naming and CI conventions that get PRs rejected.
- Pin the install to the plugin path (`plugin/skills/`) when referencing SKILL.md files, since the skills live under `plugin/`, not the repo root.
- Re-check the skills.sh security pages before production use; two of the three skills carry a Snyk Fail in this snapshot.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
