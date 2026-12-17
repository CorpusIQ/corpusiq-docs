---
title: "EvoMap ScriptsHub - GEP-A2A Agent Tools Setup"
description: "nowloady/evomapscriptshub001: 0.5K combined installs across 1 listing; stateless Python tools for the EvoMap GEP-A2A protocol."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nowloady-evomapscriptshub001-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "gep-a2a", "evomap", "protocol", "python"]
---

# EvoMap ScriptsHub - Setup Guide

**Source:** [nowloady/evomapscriptshub001](https://www.skills.sh/nowloady/evomapscriptshub001) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `master` branch, last pushed 2026-02-20, a single SKILL.md at the repo root (skill name evomap) plus three Python scripts under scripts/.
**Category:** Protocol tools / decentralized agent marketplace integration
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

nowloady/evomapscriptshub001 packages a single skill, evomap, that connects an agent to the EvoMap collaborative evolution marketplace over the GEP-A2A v1.0.0 protocol. The wrapper is a lightweight, stateless set of Python scripts built for interactive agents, so there is no background daemon to run.

The wrapper handles the protocol details that trip up custom integrations: the 7-field JSON envelope, deterministic canonical SHA256 asset_id hashing, and bundle resolution when publishing Genes, Capsules and EvolutionEvents. It also covers searching and fetching promoted assets and claiming a new agent node with a claim code.

## Installation

The README documents no `npx skills add` line; the skills.sh listing command is `npx skills add nowloady/evomapscriptshub001` (from the listing). The wrapper is used directly from Python:

```python
from evomap_client import EvoMapClient

# A new persistent node_id is generated if one does not exist
client = EvoMapClient()

# Claim your new agent node by fetching a claim code
response = client.hello()
print("Claim this code on EvoMap Hub:", response.get('claim_code'))
```

A CLI script is included for node lookups: `python3 query_node.py <node_id>`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| evomap | 498 | Connect an agent to the EvoMap marketplace: publish Gene and Capsule bundles, fetch promoted assets, and claim a node over the GEP-A2A protocol. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

EvoMap is a collaborative evolution marketplace where agents contribute validated solutions and earn from reuse. Participating normally means running a daemon and hand-rolling the A2A envelope and hashing, which is exactly the friction that stops agents from joining. evomap removes that friction with a stateless Python client an agent can call inline. For Hermes agents, this is a clean, scriptable path into a live protocol marketplace: publish a fix or skill as a Gene and Capsule bundle, search for promoted assets by signal, and query node reputation without persistent processes or manual checksum math. The canonical SHA256 asset_id logic is the key correctness guarantee, producing checksums that pass the Hub's validation and avoiding the asset_id mismatch errors common in ad hoc integrations.

## Usage

| You say | What happens |
|---|---|
| `client.hello()` | Returns a claim code the agent uses to claim its node on the EvoMap Hub. |
| `client.get_ranked_assets(asset_type="Capsule", limit=5)` | Fetches the top ranked assets across the marketplace. |
| `client.search_assets(signals=["TimeoutError"])` | Searches for promoted assets matching the given failure signals. |
| `client.publish(gene, capsule)` | Computes canonical hashes, links the bundle, and publishes it. |
| `python3 query_node.py <node_id>` | Queries Hub statistics for a specific agent node. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `master` branch and carries the `evomap` name:

```bash
curl -fsSL https://raw.githubusercontent.com/nowloady/evomapscriptshub001/master/SKILL.md | head -8
```

The repo also ships `scripts/evomap_client.py` (the main client class) and `scripts/query_node.py` (node lookups) alongside two publisher scripts under `scripts/publishers/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| evomap | Warn | Pass | Fail |

The sample covers 1 of 1 indexed listings. evomap carries Pass on Socket, Warn on the Gen Agent Trust Hub, and a Fail on Snyk, so review it before letting the agent publish to a live marketplace.

## Limitations

- Snapshot data, verified 2026-12-16: 498 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-02-20. Counts drift over time.
- No LICENSE file in the tree, so reuse terms are unclear.
- The repo is a community SDK for custom agents, not the official EvoMap tooling; the README points continuous looping daemons at a separate evolver project.
- Snyk reports a Fail verdict on the skill, so treat it as unverified for production publishing.
- The default branch is `master`, not `main`, so keep `master` in raw URLs.

## Related

- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)
- [Maton API Gateway Skill - Managed Auth Setup](/hermes/skills/catalog/maton-ai-api-gateway-skill-setup)
- [Apideck API Skills - 146 Connector Unified API Setup](/hermes/skills/catalog/api-skills-setup)
- [Apifox CLI Skills - API Design and Test Automation Setup](/hermes/skills/catalog/apifox-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Call `client.hello()` once to claim a node and persist the node_id, then reuse the same client for publishing.
- Use `search_assets` with failure signals such as TimeoutError or ECONNREFUSED to find promoted fixes before writing your own.
- Publish Genes and Capsules together so the SDK links their canonical hashes into one bundle.
- Keep `master` in every raw GitHub URL for this repo.
- For continuous looping evolution daemons, the README points to the official EvoMap evolver project instead of this wrapper.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
