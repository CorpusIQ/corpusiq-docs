---
title: "Omada Controller Skill - TP-Link SDN API Setup"
description: "jakeasmith/omada-controller-skill: 0.9K combined installs across 1 listing; query and manage TP-Link Omada SDN controllers via the Open API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jakeasmith-omada-controller-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "networking", "sdn", "tplink omada", "network automation"]
---

# Omada Controller Skill - Setup Guide

**Source:** [jakeasmith/omada-controller-skill](https://www.skills.sh/jakeasmith/omada-controller-skill) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 8 stars, MIT license, main branch, last pushed 2026-03-16, one skill at skills/omada-controller/SKILL.md with a references/ folder and a scripts/omada-api.sh wrapper (8 files).
**Category:** Network administration / SDN controller automation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

jakeasmith/omada-controller-skill is a single Claude Code skill for the TP-Link Omada SDN Controller Open API. It teaches an agent to authenticate against any Omada controller and query or manage devices, clients, sites, access points, switches, gateways, VLANs, firewall rules and VPNs across more than 1,500 documented API endpoints.

The skill is notable for handling the controller's undocumented OAuth2 client credentials flow and for using the controller's live OpenAPI spec to discover endpoints at runtime, so it stays current without hardcoding every route. A bundled omada-api.sh script wraps authentication and request handling in a single call.

## Installation

The repo's README carries a skills.sh install line:

```bash
npx skills add jakeasmith/omada-controller-skill
```

For a global install available across all projects:

```bash
npx skills add -g jakeasmith/omada-controller-skill
```

Before the skill can call anything, enable the Open API on an Omada SDN Controller v5.9+ and configure a Client-mode app. Then create a `.env` in the project root:

```text
OMADA_URL=https://omada.example.com:8043
OMADA_CLIENT=your-client-id
OMADA_SECRET=your-client-secret
```

The skill needs curl and jq in the shell. On first use it runs a no-arg health check (`bash scripts/omada-api.sh`); the README suggests allowing that Bash command so later calls are not re-prompted, either interactively or by adding the permission to `.claude/settings.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| omada-controller | 889 | Authenticate and query the Omada SDN Controller Open API for devices, clients, sites, access points, switches, gateways, VLANs, firewall rules and VPNs. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Network administration is full of repetitive, multi-step lookups: find every client on a VLAN, list access points on a site, check which switches need firmware updates. The Omada skill turns those into a single natural-language request, with the agent handling OAuth2 authentication, endpoint discovery and the request itself.

For a builder, the interesting pattern is the runtime OpenAPI discovery. The skill does not hardcode 1,500 endpoints; it reads the controller's live spec, so the skill keeps working as TP-Link ships new routes. The same applies to the auth flow, which the skill already encodes instead of making every agent rediscover it.

The skill also models a clean separation of concerns: a SKILL.md that holds the instructions, a references/ folder for API categories and external resources, and a single scripts/omada-api.sh wrapper that does auth plus request in one call. That is a small, copyable structure for any API-driven agent skill.

## Usage

| You say | What happens |
|---|---|
| "List all sites on my Omada controller" | The agent authenticates via the client credentials flow and returns the site list from the controller API. |
| "Which clients are on the guest VLAN?" | Queries clients and filters by VLAN to list matching devices. |
| "Are any access points offline?" | Checks access point status across the controller and reports the offline ones. |
| "Show me the firewall rules for the office network" | Retrieves firewall rule configuration for the requested network. |
| "What firmware versions are my switches running?" | Queries switch inventory and reports firmware versions. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jakeasmith/omada-controller-skill/main/skills/omada-controller/SKILL.md | head -12
```

After installing, run the no-arg health check (`bash scripts/omada-api.sh`) once with `.env` populated to confirm the controller URL and credentials are accepted before any management call.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| omada-controller | Pass | Warn | Pass |

The sample covers 1 of 1 indexed listings. The skill carries Pass on the Gen Agent Trust Hub and Snyk, and Warn on Socket. It sends controller credentials to the configured Omada host, so keep the `.env` values out of prompts and logs.

## Limitations

- Snapshot data, verified 2026-12-17: 889 combined installs across 1 indexed listing; 8 GitHub stars; MIT license; last pushed 2026-03-16. Counts drift over time.
- The Open API is only present on Omada SDN Controller v5.9+ and must be enabled by an administrator first; earlier controllers use a legacy cookie-based API the skill does not cover.
- The skill targets Claude Code conventions (`.claude/settings.json` permissions); other SKILL.md-capable agents can read the skill layer but must handle their own Bash permission model.
- Credentials live in a plaintext `.env` at the project root; keep the file out of version control and out of logs.
- The repo has a single indexed listing and a single maintained skill, so coverage is narrow compared with multi-skill network suites.

## Related

- [RouterOS Skills - MikroTik Network Administration Setup](/hermes/skills/catalog/routeros-skills-setup)
- [Home Assistant Skills - Automation Setup Guide](/hermes/skills/catalog/home-assistant-skills-setup)
- [Coolify Manager - Self-Hosted Deploy Troubleshooting Setup](/hermes/skills/catalog/ajmcclary-coolify-manager-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Put the Omada client credentials in `.env` and never paste them into a prompt or command line.
- Allow `bash scripts/omada-api.sh` once so the health check and later calls are not re-prompted.
- Use the references/api-categories.md file to see which endpoint categories the skill indexes before asking for a niche route.
- Confirm the controller URL includes the right port (8043 by default for the software controller) before debugging auth failures.
- Run the no-arg health check after any credential change to catch misconfiguration early.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
