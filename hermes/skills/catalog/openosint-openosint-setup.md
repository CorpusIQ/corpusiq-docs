---
title: "OpenOSINT Skills - OSINT Agent and MCP Setup"
description: "openosint/openosint: 0.3K combined installs across 2 listings; passive OSINT reconnaissance and exposure grading for domains, IPs and organizations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openosint-openosint-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "osint", "security research", "mcp"]
---

# OpenOSINT Skills - Setup Guide

**Source:** [openosint/openosint](https://www.skills.sh/openosint/openosint) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 2,122 stars, MIT license, `main` branch, last pushed 2026-12-21, two skills under `skills/<name>/SKILL.md` in a Python OSINT agent repo with a web UI and entity graph (743 files).
**Category:** OSINT / security research
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

OpenOSINT is an open-source OSINT agent for investigators and security researchers: 21 public-source tools behind a natural-language interface, an MCP server and a Claude Code plugin. It is passive by default, so no API keys are needed to start, and it runs as real Python code rather than shelling out to a black box.

The two indexed skills are thin on-ramps into that engine. `osint` performs passive reconnaissance and exposure checks for a domain, IP or organization, and `exposure` grades a domain's external exposure A-F across email authentication, TLS, registration and security headers. Active checks that touch the target require an explicit `--allow-active` opt-in.

## Installation

The README installs the tool via uv or pip and adds the skills via the skills CLI:

```bash
uvx openosint web
```

Or `pip install openosint` (Python 3.10+). For the agent skills, any Agent Skills client:

```bash
npx skills add OpenOSINT/OpenOSINT
```

For Claude Code, add the plugin marketplace and install the `openosint` plugin, then invoke `osint` with a target. The MCP server runs with `uvx --from openosint openosint-mcp`; add it to any MCP client (Claude Desktop, Claude Code, Cursor). No API keys are required for the default passive flow.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| osint | 145 | Passive reconnaissance and exposure checks for a domain, IP or organization: DNS, RDAP, WHOIS, email auth, TLS, headers, news and search dorks. |
| exposure | 136 | Grade a domain's external exposure A-F across email authentication, TLS, registration and security headers. No API key needed. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

OpenOSINT is a good example of a safety-by-default agent surface. Agents and MCP clients are only offered tools that query third-party sources or compute locally; anything that touches the target or sends many requests from your IP stays off until the user opts in with `--allow-active`, and is not even listed in an MCP client's tool list. That distinction between passive and active is a design worth copying for any agent that talks to the internet.

The skill also asks the agent to cite the tool call behind each finding, so an investigation report shows which check produced which claim. Combined with an entity graph that keeps statement-level provenance and a review queue, the project treats verification and source-tracking as core features rather than afterthoughts. For security or research agents that produce claims about third parties, that is the right posture.

## Usage

| You say | What happens |
|---|---|
| "Look up this domain" | osint runs passive DNS, RDAP, WHOIS, email auth and header checks and cites each tool call. |
| "How exposed is this domain?" | exposure grades email authentication, TLS, registration and headers A-F. |
| "Find accounts tied to this email" | osint runs holehe and related tools, flagging the noisy or unverified sources. |
| "Investigate this IP" | osint resolves hostname, ASN and city, with optional geolocation tools. |
| "Who owns this domain?" | osint pulls RDAP and WHOIS registration data. |
| "Check what is in a breach for this user" | osint queries breach sources where a key is configured. |
| "Give me a graph of these entities" | The engine materializes a FollowTheMoney graph with statement-level provenance. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/OpenOSINT/OpenOSINT/main/skills/osint/SKILL.md | head -12
```

After installing, run a keyless check to confirm the engine works:

```bash
uvx openosint --allow-active exposure example.com
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| osint | Pass | Pass | Fail |
| exposure | Pass | Pass | Warn |

The sample covers both indexed listings: 4 Pass, 1 Warn and 1 Fail. `osint` carries a Snyk Fail and `exposure` a Snyk Warn; both pass the Gen Agent Trust Hub and Socket. Review the dependency surface before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 281 combined installs across 2 indexed listings; 2,122 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- Passive does not mean private or anonymous: every service you query sees the query, and the project's own disclaimer limits use to targets you own or are permitted to assess.
- Active checks (TLS, headers, and anything touching the target) need an explicit `--allow-active` opt-in and are hidden from MCP clients until then.
- Live search results and some geolocation tools need third-party keys (Bright Data, IP2Location, LeakCheck, Shodan and others).
- Some bundled lookup tools (sherlock, holehe, sublist3r, phoneinfoga) run as local binaries you install yourself and are flagged noisy or unverified.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [ChatCut Agent Plugin - AI Video Editor for Agents Setup](/hermes/skills/catalog/chatcut-inc-agent-plugin-setup)
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start passive: `uvx openosint web` runs the full interface with no keys configured.
- Use `--allow-active` only for targets you own or are permitted to assess; without it, only passive checks run.
- Keys go in the web UI Settings, `~/.openosint/config.env`, or the environment.
- Set `OPENOSINT_INVESTIGATION_ONLY=1` to switch off the board-invite note and non-investigation contacts.
- Cite the tool call behind each finding; the skill asks for it, but nothing enforces it, so make it a habit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
