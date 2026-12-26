---
title: "Open Knowledge Format - OKF Agent Skills"
description: "open-knowledge-format/open-knowledge-format: 0.3K combined installs across 2 listings; OKF knowledge-bundle authoring and consumption skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/open-knowledge-format-open-knowledge-format-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "knowledge format", "okf", "data catalog"]
---

# Open Knowledge Format - Setup Guide

**Source:** [open-knowledge-format/open-knowledge-format](https://www.skills.sh/open-knowledge-format/open-knowledge-format) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 889 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-15, two skills under `skills/` (okf-generate, okf-consume) plus Claude, Codex and Antigravity plugin manifests, 148 files.
**Category:** Knowledge documentation format (Open Knowledge Format v0.3) authoring and consumption for agents
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 2 Warn, 1 Fail.

The Open Knowledge Format (OKF) is a vendor-neutral way to represent catalog knowledge as plain markdown files with YAML frontmatter. This repository is primarily about the OKF v0.3 specification; the two agent skills exist to make the format tangible: okf-generate writes, migrates and validates bundles, while okf-consume answers questions from a bundle and reports each concept's trust tier, freshness and attestation status.

The repo also ships a proof-of-concept reference agent (a BigQuery and web pass that mints concept docs), a self-contained interactive visualizer, and ready-to-browse sample bundles for GA4, Stack Overflow, Bitcoin and Acme Retail. The skills install as a plugin in Claude Code, Codex or Antigravity.

## Installation

`npx skills add open-knowledge-format/open-knowledge-format` is the skills.sh listing command; the README documents plugin-marketplace installs and a pip dev install instead of a skills CLI line:

```bash
npx skills add open-knowledge-format/open-knowledge-format
```

From the README, the plugin routes are: Claude Code `/plugin marketplace add open-knowledge-format/open-knowledge-format` then `/plugin install okf@open-knowledge-format`; Codex `codex plugin marketplace add open-knowledge-format/open-knowledge-format` then `codex plugin add okf@open-knowledge-format`; Antigravity `agy plugin install https://github.com/open-knowledge-format/open-knowledge-format`. The reference agent installs separately with `python3.13 -m venv .venv` and `pip install -e .[dev]`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| okf-generate | 161 | Create, update, migrate, repair or validate an OKF v0.3 bundle and record a verification. |
| okf-consume | 150 | Answer questions from a bundle and report the trust tier, freshness and attestation status per concept. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Knowledge bases drift into stale, untrusted prose unless the metadata is structured. OKF puts trust, provenance and freshness into frontmatter, so a Hermes agent can state where a concept came from, who verified it and when it expires, and can attest that a number was computed by an approved query rather than invented. That turns an agent-maintained corpus from a pile of markdown into a queryable, version-controlled catalog.

For builders, the two skills split the work cleanly: okf-generate for writing and repairing bundles, okf-consume for answering from them with trust tiers. Because the format is plain files in git, the bundles inherit review, diffs and blame without any proprietary runtime, and the visualizer renders any bundle to a single shareable HTML file.

## Usage

| You say | What happens |
|---|---|
| "Document my tables and metrics in OKF" | Loads okf-generate and writes the bundle with provenance fields. |
| "Is this metric still current?" | Loads okf-consume and reports the freshness and status of the concept. |
| "Validate my bundle" | Loads okf-generate and runs the conformance check. |
| "Where did this number come from?" | Loads okf-consume and reports the attested computation and source. |
| "Fix my bundle to the v0.3 spec" | Loads okf-generate and migrates or repairs the bundle. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/open-knowledge-format/open-knowledge-format/main/skills/okf-generate/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/open-knowledge-format/open-knowledge-format/main/skills/okf-consume/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| okf-generate | Pass | Pass | Warn |
| okf-consume | Fail | Warn | Pass |

The sample covers both indexed listings, with 3 Pass, 2 Warn and 1 Fail across the three scanners. The single Fail lands in okf-consume (Gen Agent Trust Hub); the Warn cells are okf-generate (Snyk) and okf-consume (Socket).

## Limitations

- Snapshot data, verified 2026-12-25: 311 combined installs across 2 indexed listings; 889 GitHub stars; Apache-2.0; last pushed 2026-12-15. Counts drift over time.
- okf-consume carries a Gen Agent Trust Hub Fail, so review it before relying on its trust-tier output in production.
- The skills are a proof-of-concept producer and consumer pair around the format; the format, not the agent, is the core contribution.
- Generating bundles with the reference agent needs BigQuery and Gemini credentials, and the web pass needs a seed list.
- The format is at v0.3 and still evolving; check SPEC.md before building a large bundle.

## Related

- [Documentation Governance - Docs Skill for Agents Setup](/hermes/skills/catalog/mercatorproj-documentation-governance-setup)
- [Callicrate Skills - AGENTS.md & Documentation Authoring](/hermes/skills/catalog/callicrate-skills-setup)
- [LLM Wiki - Local Knowledge API Client Setup](/hermes/skills/catalog/llm-wiki-skill-setup)
- [Wiki Spaces Skills - Nestable Wiki for Coding Agents Setup](/hermes/skills/catalog/anfreire-wiki-spaces-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use okf-generate to write and repair bundles, and okf-consume to answer from them; the README distinguishes the two explicitly.
- Put trust and freshness in frontmatter from the first doc so the corpus stays answerable later.
- Read SPEC.md before designing a large bundle; the format is minimal but has required keys.
- Render a bundle to viz.html for a quick, shareable review artifact.
- Treat the reference agent as a demonstration, not a production pipeline.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
