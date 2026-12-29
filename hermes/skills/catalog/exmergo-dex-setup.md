---
title: "Dex Skills - Explore, Transform and Maintain Setup"
description: "exmergo/dex: 0.2K combined installs across 3 listings; Dex skills that explore, transform and maintain dbt projects and semantic layers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/exmergo-dex-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "analytics engineering", "dbt", "semantic layer"]
---

# Dex Skills - Setup Guide

**Source:** [exmergo/dex](https://www.skills.sh/exmergo/dex) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 172 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-29, skills under `skills/<name>/SKILL.md` (with a `claude/skills/<name>/SKILL.md` mirror), 1,962 files.
**Category:** Analytics engineering (database exploration, dbt and semantic-layer transformation and maintenance)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 2 Warn, 1 Fail.

Dex lets an agent build analytics: explore, transform and maintain a dbt project and semantic layer against a database, warehouse or DuckDB file. Built by Exmergo, the three skills connect the agent to the exmergo-dex-core engine, which holds the guardrails (SELECT-only reads, cost-surfaced scans, PII kept out of context, reviewable diffs) behind a small command contract.

The suite targets the highest-cost analytics errors: writing SQL against columns or grain the agent has not verified. explore forces inspection before querying, transform authors models as reviewable plans validated against the real schema, and maintain detects drift between the project and the warehouse.

## Installation

Install Dex for any agent:

```bash
npx skills add exmergo/dex
```

For Claude Code, run the two commands inside Claude Code, one at a time: `/plugin marketplace add exmergo/exmergo-agent-plugins` then `/plugin install dex@exmergo`. For Codex:

```bash
npx skills add exmergo/dex --agent codex
```

Dex needs `uv` on your PATH (0.13.4 or later); no agent installs it for you. Run it from your project directory so it finds its `.dex/config.yml`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| explore | 59 | Inventory and profile a database, verify joins and run read-only SQL probes. |
| transform | 57 | Author and refactor dbt models, tests and semantic-layer metrics. |
| maintain | 57 | Detect schema, volume, grain and metric drift and propose fixes. |

No indexed listings fall below the table cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Analytics is full of silent failure modes: a join that fans out after the source changes, a key that mixes id schemes, personal data leaking into context. Dex converts these from surprises into checkable facts, because the agent verifies schema, grain and join keys before it writes SQL, and the engine flags PII by column before it reaches the model.

The guardrail model is the transferable part for Hermes builders: reads are SELECT-only, metered scans quote cost before spend, and every project change lands as a diff the human reviews. That is a template for any agent that touches a live data system.

The three-skill split also mirrors a healthy agent loop: explore before you write, transform with validation, maintain as the source drifts, which keeps a pipeline correct over time instead of only at build time.

## Usage

| You say | What happens |
|---|---|
| "What is actually in this warehouse?" | Loads explore and returns inventory, column profiles and an ER diagram. |
| "Build a staging model for this table" | Loads transform, validates the edit against the schema and returns a diff. |
| "Define a revenue metric" | Loads transform and authors the semantic-layer metric as a plan. |
| "These numbers look too high" | Loads maintain and finds schema, volume, grain or metric drift. |
| "Did anything change when it broke?" | Loads maintain and compares the project against the last snapshot. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/exmergo/dex/main/skills/explore/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/exmergo/dex/main/skills/transform/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| explore | Pass | Pass | Warn |
| transform | Pass | Pass | Fail |
| maintain | Pass | Pass | Warn |

All 3 indexed listings were sampled, with 6 Pass, 2 Warn and 1 Fail across the three scanners. The single Fail (Snyk) lands in transform, and explore and maintain carry a Warn on Snyk.

## Limitations

- Snapshot data, verified 2026-12-28: 173 combined installs across 3 indexed listings; 172 GitHub stars; Apache-2.0; last pushed 2026-12-29. Counts drift over time.
- Dex needs `uv` on the PATH and an agent with a local shell, so it does not run in claude.ai chat.
- The first command installs the engine, which takes tens of seconds on a cold uv cache.
- A Snyk Fail lands on transform; review its security page before relying on it in production.
- The install index and the repo tree diverge slightly: the same three skills also appear under a `claude/skills/` mirror.

## Related

- [Amplitude Agent Skills - Product Analytics Setup](/hermes/skills/catalog/amplitude-agent-skills-setup)
- [Lightdash Skills - Agentic BI and Analytics Setup](/hermes/skills/catalog/lightdash-lightdash-setup)
- [Omni Agent Skills - Analytics Semantic Layer Setup](/hermes/skills/catalog/exploreomni-omni-agent-skills-setup)
- [Metabase Skills - BI and Dashboard Agent Suite](/hermes/skills/catalog/metabase-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Warm Dex once after installing to skip the cold uv-cache wait on first run.
- Let explore run before any transform task; writing SQL against unverified columns is the failure the suite exists to prevent.
- Review every plan before applying it, since transform returns diffs rather than mutating the project.
- Pin `.dex/snapshot.json` with `--values-free` when the repository must not publish data values.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
