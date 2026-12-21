---
title: "Hostinger Agent Skills - Hosting API Skills Setup"
description: "hostinger/hostinger-agent-skills: 1.1K combined installs across 8 listings; Hostinger API skills for VPS, domains, DNS, hosting and billing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hostinger-hostinger-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "hosting", "dns", "vps", "infrastructure"]
---

# Hostinger Agent Skills - Setup Guide

**Source:** [hostinger/hostinger-agent-skills](https://www.skills.sh/hostinger/hostinger-agent-skills) via skills.sh - 1.1K combined installs across 8 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 30 stars, MIT license, `main` branch, last pushed 2026-12-15, 8 skills at `skills/<name>/SKILL.md` with supporting guides under `skills/vps/` and `skills/dns/` (25 files).
**Category:** Web hosting / infrastructure API
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 21 Pass, 2 Warn, 1 Fail.

Hostinger Agent Skills teaches a coding agent to manage Hostinger services programmatically across eight domains: VPS infrastructure, DNS, domains, hosting, email marketing (Reach), billing, ecommerce and the Horizons AI website builder. Each skill is a curated, LLM-optimized knowledge base with real-world patterns, best practices and troubleshooting guides rather than a stream of raw API schemas.

The README positions the suite as a complement to Hostinger's official MCP server: the MCP is for live API calls, while these skills keep context small and predictable by carrying pre-compressed knowledge that avoids streaming large API docs on every request.

## Installation

The repo README carries no `npx skills` line; it installs as a Claude Code plugin. The skills.sh listing command is:

```bash
npx skills add hostinger/hostinger-agent-skills
```

Install the plugin in Claude Code:

```bash
/plugin marketplace add https://github.com/hostinger/hostinger-agent-skills
/plugin install hostinger-agent-skills
/reload-plugins
```

For local development, add the local path instead, and validate the plugin before use:

```bash
/plugin marketplace add /path/to/hostinger-agent-skills
/plugin install hostinger-agent-skills
/plugin validate /path/to/hostinger-agent-skills/
```

All API calls need a bearer token. Create one in hPanel and export it so it stays out of chat history:

```bash
export HOSTINGER_API_TOKEN="your-api-token"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vps | 341 | VPS instances, Docker projects, firewalls, SSH keys, backups, snapshots and metrics. |
| dns | 185 | DNS zone records, snapshots, validation and reset. |
| domains | 175 | Domain portfolio, availability, forwarding, WHOIS and nameservers. |
| hosting | 143 | Websites, hosting orders, datacenters, databases and WordPress installs. |
| reach | 80 | Email marketing contacts, segments, groups and profiles. |
| billing | 80 | Catalog browsing, payment methods and subscriptions. |
| ecommerce | 60 | List online stores or create a new store. |
| horizons | 56 | AI website builder from a natural-language prompt. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Infrastructure automation usually means pasting raw API docs into context on every call. Hostinger's skills are the opposite design: a pre-compressed, token-efficient knowledge layer that carries the patterns and troubleshooting guides an agent actually needs, so the context window stays small and predictable while still covering everything from domain registration to Docker orchestration.

The VPS skill is the strongest example: it ships reference files for deployment workflows, Docker patterns, firewall patterns and Terraform examples, which turns "deploy this on my VPS" into a guided sequence instead of a blank slate.

For a Hermes agent, the SKILL.md files are plain markdown, so the same knowledge transfers to any SKILL.md-capable agent even though the install path is Claude Code oriented.

## Usage

| You say | What happens |
|---|---|
| "Create a new VPS with Ubuntu" | The vps skill provisions a virtual machine. |
| "Deploy a Docker Compose project on my VPS" | The vps skill follows the docker-patterns reference. |
| "Add an A record pointing www to 1.2.3.4" | The dns skill writes and validates the zone record. |
| "Check if example.com is available" | The domains skill runs an availability check. |
| "Set up SPF and DKIM records for email" | The dns skill adds the email authentication records. |
| "Create a landing page from a prompt" | The horizons skill builds a website through the AI builder. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hostinger/hostinger-agent-skills/main/skills/vps/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/hostinger/hostinger-agent-skills/main/skills/dns/SKILL.md | head -12
```

After installing, confirm `HOSTINGER_API_TOKEN` is exported (read the variable name only, never echo the value) before making a live API call.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vps | Pass | Pass | Fail |
| dns | Pass | Pass | Pass |
| domains | Pass | Pass | Warn |
| hosting | Pass | Pass | Pass |
| reach | Pass | Pass | Warn |
| billing | Pass | Pass | Pass |
| ecommerce | Pass | Pass | Pass |
| horizons | Pass | Pass | Pass |

The sample covers 8 of 8 indexed listings: 21 Pass, 2 Warn and 1 Fail verdicts. The single Fail is a Snyk result on vps; the two Warns are Snyk results on domains and reach. Review the vps skill's security page before granting it the ability to provision or modify live infrastructure.

## Limitations

- Snapshot data, verified 2026-12-20: 1,120 combined installs across 8 indexed listings; 30 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- Every skill needs a HOSTINGER_API_TOKEN bearer token; without one the skills can only explain setup and API shapes.
- The install path is Claude Code oriented (plugin marketplace), though the SKILL.md files themselves are plain markdown any agent can read.
- The vps skill carries a Snyk Fail verdict; read its security page before production use.
- The suite is a knowledge layer, not an MCP: for live API calls pair it with the official Hostinger MCP server.

## Related

- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the token in `HOSTINGER_API_TOKEN` (or a `.env` file in `.gitignore`), never paste it into a prompt; if it leaks, rotate it immediately in hPanel.
- Use `$HOSTINGER_API_TOKEN` in commands so the secret never appears in the conversation history.
- Pair the skills with the official Hostinger MCP server when you need live API calls rather than knowledge.
- Read `skills/vps/SKILL.md` fully before allowing destructive operations; the firewall and Docker patterns are worth reviewing first.
- For email deliverability, follow the dns skill's email-dns-setup.md for SPF, DKIM and DMARC rather than guessing records.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
