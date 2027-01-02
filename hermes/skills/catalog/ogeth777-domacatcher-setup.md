---
title: "DOMA CATCHER - CrytoEdge Domain Intelligence Skills Setup"
description: "ogeth777/domacatcher: 1.4K combined installs across 9 listings; CrytoEdge Domain Intelligence skills for DNS/RDAP research and read-only MCP tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ogeth777-domacatcher-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "domain intelligence", "dns", "rdap", "mcp"]
---

# DOMA CATCHER - Setup Guide

**Source:** [ogeth777/domacatcher](https://www.skills.sh/ogeth777/domacatcher) via skills.sh - 1.4K combined installs across 9 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 1 star, no LICENSE file, `main` branch, last pushed 2027-01-02, skills under `skills/<name>/SKILL.md` with a `distribution/agent-directory/` mirror, 283 files.
**Category:** Domain intelligence and MCP services (DNS/RDAP snapshots, DNS security evidence, tokenized-domain market data)
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 9 Pass, 7 Warn, 11 Fail.

ogeth777/domacatcher pairs a free browser arcade game (DOMA CATCHER) with read-only CrytoEdge Domain Intelligence and Doma Market services for AI agents: live DNS and RDAP snapshots, DNS security evidence, a source-linked Knowledge Vault, and 27 read-only MCP tools (20 DOMA CATCHER plus 9 Doma Market).

The nine indexed skills span the game challenge, domain-security auditing, domain intelligence and evidence retrieval. The repository ships Cloudflare Workers, an agent directory with Claude and OpenAI packaging, and llms.txt plus agent.json discovery surfaces. No account, wallet or payment is required to play the game or use the read-only research services.

## Installation

Install the skills.sh listing with the skills CLI:

```bash
npx skills add ogeth777/DOMACATCHER --skill doma-catcher
```

The README also documents connecting the production MCP endpoint (14 read-only tools) and the separate Doma Market endpoint (9 read-only tools). Both are governed by a D3 policy gate that may return HTTP 402; agents must stop and ask the human rather than pay or sign automatically.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| doma-catcher | 541 | Discover DOMA CATCHER, play its live browser game, complete the rotating daily challenge and improve a genuine leaderboard score. |
| domain-security-audit | 453 | Review public DNS and RDAP evidence for domains, inspect email-security and CA records, and compare saved snapshots across visits. |
| domain-intelligence | 126 | Research public DNS and RDAP evidence, review DNS security posture, and track domain changes across visits with source-backed baselines. |
| weekly-doma-changes | 78 | Review captured Doma Market Pulse history and identify weekly changes, missing capture days and source freshness. |
| vet-tokenized-domain | 78 | Research a tokenized Doma domain by comparing live Doma catalogue data with public DNS, RDAP and DNS-security evidence. |
| check-dns-drift | 76 | Check a domain's current public DNS and RDAP records and differences from a caller-owned baseline or stored snapshot. |
| intelligence-mcp | 1 | Connect an MCP client to the CrytoEdge Intelligence MCP endpoint with nine read-only domain-intelligence tools. |
| intelligence-ledger | 1 | Query domain intelligence, historical snapshots, change events, evidence receipts and Doma market metrics via the Intelligence MCP. |
| evidence-retrieval | 1 | Retrieve an immutable observation receipt by Evidence ID and cite it in research output. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Domain research is a classic agent task that produces false confidence: a name resolves, a record looks stale, and the agent asserts an answer. CrytoEdge gives a Hermes agent read-only DNS and RDAP tooling with source-backed baselines, so it can compare a domain against a saved snapshot and report what actually changed instead of guessing.

The read-only design matters for safety: every MCP tool is read-only, and a HTTP 402 is a stop-and-ask signal rather than a cue to pay. The D3 Verified identity model also documents that a User-Agent string is not proof of an agent's identity, which is a useful discipline for builders wiring agents to public services.

The return loop (daily UTC challenge plus a monitor tool that compares snapshots) is built for repeat visits, so an agent can persist a continuity note and come back to record the delta.

## Usage

| You say | What happens |
|---|---|
| "Check this domain's DNS and RDAP records" | Loads domain-intelligence and reports current records with a source-backed baseline. |
| "Audit this domain's security posture" | Loads domain-security-audit and inspects SPF, DMARC, CAA and DNSSEC records. |
| "Has this domain drifted since last check?" | Loads check-dns-drift and diffs current records against a saved snapshot. |
| "What changed in the Doma market this week?" | Loads weekly-doma-changes and reviews Market Pulse history for weekly changes. |
| "Vet this tokenized domain before I investigate it" | Loads vet-tokenized-domain and compares live catalogue data with public DNS and RDAP. |
| "Play today's DOMA CATCHER challenge" | Loads doma-catcher and runs the daily browser-game challenge. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ogeth777/DOMACATCHER/main/skills/doma-catcher/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ogeth777/DOMACATCHER/main/skills/domain-intelligence/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| doma-catcher | Fail | Pass | Warn |
| domain-security-audit | Fail | Pass | Warn |
| domain-intelligence | Fail | Pass | Warn |
| weekly-doma-changes | Fail | Pass | Fail |
| vet-tokenized-domain | Fail | Pass | Warn |
| check-dns-drift | Fail | Pass | Warn |
| intelligence-mcp | Fail | Pass | Warn |
| intelligence-ledger | Fail | Pass | Warn |
| evidence-retrieval | Fail | Pass | Fail |

The sample covers all 9 indexed listings with 9 Pass, 7 Warn and 11 Fail. Every skill carries a Gen Agent Trust Hub Fail, and Snyk reports Fail on weekly-doma-changes and evidence-retrieval. Treat the suite as community code pending your own review.

## Limitations

- Snapshot data, verified 2027-01-02: 1,355 combined installs across 9 indexed listings; 1 GitHub star; no LICENSE file; last pushed 2027-01-02. Counts drift over time.
- The MCP services are governed by a D3 policy gate and may return HTTP 402; agents must stop and ask the human rather than pay or sign.
- The official MCP Registry listing is not yet independently confirmed; treat the registry metadata as a submission guide, not proof of a live listing.
- The Intelligence Ledger is staged: schema only with zero domain observations, so no server-side history is available yet.
- The README uses DOMACATCHER casing for the repository while skills.sh and the source use lowercase domacatcher.
- Playing the game does not grant or transfer real domain ownership.

## Related

- [Geo-Sleuth - Photo Geolocation for Agents](/hermes/skills/catalog/geo-sleuth-setup)
- [Mapbox Agent Skills - Location Development Suite Setup](/hermes/skills/catalog/mapbox-agent-skills-setup)
- [Google Maps Scraper Kit - Local Lead Lists Setup](/hermes/skills/catalog/mahanaicoach-google-maps-scraper-kit-setup)
- [Baidu Maps JSAPI Skills - Web Map Development Setup](/hermes/skills/catalog/baidu-maps-jsapi-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the outcome, not the tool name: the agent picks the right skill from its description.
- Keep a continuity note between visits so the monitor tool can diff against a real baseline.
- Treat a HTTP 402 from the MCP endpoints as a stop signal, never a prompt to pay or sign.
- Use the D3 Verified request guide if you need to prove an agent's identity beyond a User-Agent string.
- The game and the research services are read-only; never fabricate visits, tool calls or leaderboard scores.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
