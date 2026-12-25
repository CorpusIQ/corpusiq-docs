---
title: "RisingWave Agent Skills - Streaming SQL Setup"
description: "risingwavelabs/agent-skills: 0.2K combined installs across 2 listings; streaming SQL and best-practice skills for RisingWave pipelines."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/risingwavelabs-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "streaming sql", "risingwave", "materialized views", "cdc"]
---

# RisingWave Agent Skills - Setup Guide

**Source:** [risingwavelabs/agent-skills](https://www.skills.sh/risingwavelabs/agent-skills) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 9 stars, NOASSERTION license metadata (in-repo Apache-2.0 LICENSE), `main` branch, last pushed 2026-04-13, two skills in `skills/<name>/SKILL.md`, 34 files.
**Category:** Streaming SQL and stream processing (RisingWave)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

risingwavelabs/agent-skills ships the official agent skills for RisingWave, the streaming SQL database. Two skills cover the core reference and 14 best-practice rules, so an agent adopts the RisingWave concepts that differ from standard PostgreSQL: port 4566, CREATE SOURCE versus CREATE TABLE, EMIT ON WINDOW CLOSE, watermark semantics and BACKGROUND_DDL.

The skills follow the open agentskills.io specification and work with Claude Code, GitHub Copilot, Cursor, Windsurf, Gemini CLI and 18+ other agents. The repo is small, with both listings sampled clean across all three scanners.

## Installation

```bash
npx skills add risingwavelabs/agent-skills
```

Install one skill by name:

```bash
npx skills add risingwavelabs/agent-skills --skill risingwave
npx skills add risingwavelabs/agent-skills --skill risingwave-best-practices
```

As a Claude Code plugin:

```bash
claude plugin marketplace add risingwavelabs/agent-skills
claude plugin install risingwave@risingwave-agent-skills
claude plugin install risingwave-best-practices@risingwave-agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| risingwave | 109 | Core RisingWave reference: connections, the MCP server, sources, materialized views, sinks, CDC and time windows. |
| risingwave-best-practices | 108 | 14 best-practice rules for schema design, materialized views, CDC, sink configuration and performance. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

RisingWave speaks the PostgreSQL wire protocol, but its streaming model is different enough that a generic SQL agent makes wrong calls: treating a source like a table, missing EMIT ON WINDOW CLOSE on a temporal query, or misconfiguring a sink. These skills teach the agent the distinctions before it writes SQL, so pipelines build correctly the first time.

For builders, the split is clean: the risingwave skill is the reference for connections, the source-to-materialized-view-to-sink pattern, CDC ingestion and time-windowed aggregations; the best-practices skill is the review layer, with 14 rules prioritized by impact from CRITICAL to MEDIUM. Load both when designing, then re-run best-practices as a review before shipping a pipeline.

## Usage

| You say | What happens |
|---|---|
| "Create a Kafka source and count events per minute" | Loads risingwave and builds a source plus a time-windowed materialized view. |
| "Set up PostgreSQL CDC into RisingWave" | Loads risingwave and configures CDC ingestion joined with a stream. |
| "Why is my EMIT ON WINDOW CLOSE view not producing output?" | Loads risingwave and checks watermark and emission semantics. |
| "Create an Iceberg sink for my fraud detection view" | Loads risingwave and configures the sink. |
| "Review this pipeline for best practices" | Loads risingwave-best-practices and applies the 14 impact-ranked rules. |
| "Debug a slow backfill" | Loads risingwave-best-practices and checks the performance rules. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/risingwavelabs/agent-skills/main/skills/risingwave/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/risingwavelabs/agent-skills/main/skills/risingwave-best-practices/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| risingwave | Pass | Pass | Pass |
| risingwave-best-practices | Pass | Pass | Pass |

Both sampled skills pass all three scanners, with 6 Pass, 0 Warn and 0 Fail. Both indexed listings are sampled, so there is no unreviewed tail.

## Limitations

- Snapshot data, verified 2026-12-25: 217 combined installs across 2 indexed listings; 9 GitHub stars; NOASSERTION license metadata (in-repo LICENSE is Apache-2.0); last pushed 2026-04-13. Counts drift over time.
- GitHub reports NOASSERTION for the license even though the repo ships an Apache-2.0 LICENSE and the README and SKILL.md files state Apache-2.0.
- The last push was 2026-04-13, so the skills may lag newer RisingWave releases.
- Only two skills are provided: a broad reference and a best-practices review layer, with no per-feature skills.

## Related

- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [Angular Best Practices - Agent Rules and Library Skills](/hermes/skills/catalog/angular-best-practices-setup)
- [Harper Agent Skills - Harper Development Skills Setup](/hermes/skills/catalog/harperfast-skills-setup)
- [React Native Update Skill - OTA Update Integration Setup](/hermes/skills/catalog/react-native-update-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install both skills together; the reference skill teaches the concepts and the best-practices skill reviews the result.
- Remember port 4566 and the source-to-materialized-view-to-sink pattern before writing any RisingWave SQL.
- Run risingwave-best-practices as a review pass before shipping a pipeline, not just at design time.
- Keep the RisingWave MCP server connected when the agent needs live catalog introspection.
- Check the RisingWave docs for version drift, since the repo's last push predates some releases.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
