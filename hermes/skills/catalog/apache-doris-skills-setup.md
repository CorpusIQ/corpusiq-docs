---
title: "Apache Doris Skills - Table Design and Debug Setup"
description: "apache/doris-skills: 0.6K combined installs across 16 listings; agent skills for Doris table design, sizing and diagnostics."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/apache-doris-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "apache doris", "olap", "database", "sql"]
---

# Apache Doris Skills - Setup Guide

**Source:** [apache/doris-skills](https://www.skills.sh/apache/doris-skills) via skills.sh - 0.6K combined installs across 16 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 56 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-18, skills under `skills/<name>/SKILL.md` with a nested debug domain suite and a verify/ regression harness (237 files).
**Category:** OLAP database / Apache Doris
**Quality Tier:** 🟡 Yellow. 16 of 16 sampled skills, 3 scanners each: 41 Pass, 7 Warn, 0 Fail.

Agent skills for Apache Doris packages Apache Doris kernel knowledge in the open SKILL.md format, vendor-neutral and usable by Claude Code, Cursor, Codex, Cline, Amp and others. It covers two kinds of work: working with a cluster (table design, sizing, production diagnosis, profile reading) and working on Doris itself (contributor workflows against an apache/doris source checkout).

The 16 indexed listings split into four cluster-side skills (doris-best-practices, doris-architecture-advisor, doris-debug, doris-profile-reader), a ten-skill debug domain suite nested under doris-debug (query, import, compaction, node, materialized-view, tablet, deployment, data-lake, resource-isolation, cloud), and two contributor-side skills (doris-pr-description, doris-repo-review). A third contributor-side skill, develop-with-evidence, is in the tree but not indexed on skills.sh.

## Installation

The open skills CLI auto-discovers every skill in the repository and bundles their references/ and scripts/:

```bash
npx skills add apache/doris-skills
```

Or copy them in manually:

```bash
cp -r skills/* ~/.claude/skills/
```

The cluster-side skills pair with the optional `doriscli` CLI (the "hands" that runs SQL and fetches query profiles as JSON), installable with `npm install -g @apache-doris/doriscli`. Without it, the skills fall back to plain MySQL-protocol SQL plus the FE HTTP API.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| doris-best-practices | 154 | Table design, cluster sizing and runtime query best practices. |
| doris-architecture-advisor | 139 | Workload-aware architecture design with decision frameworks. |
| doris-profile-reader | 135 | Interpret query runtime profiles and triage bottlenecks. |
| doris-debug | 101 | Production diagnostics router to the right doris-debug-* skill. |
| doris-repo-review | 72 | CI-style review of an apache/doris PR from a local clone. |
| doris-pr-description | 22 | Write or check a Doris PR title and description against the standard. |
| doris-debug-resource-isolation | 3 | Workload Group and resource tag queue starvation. |
| doris-debug-tablet | 2 | Tablet and replica health, version skew and clone backlog. |
| doris-debug-query | 2 | Slow, hanging or timing-out queries. |
| doris-debug-node | 2 | FE/BE OOM, crash or false Alive. |
| doris-debug-materialized-view | 2 | Sync MV rollup miss or async MTMV refresh and rewrite issues. |
| doris-debug-import | 2 | Stream, Broker and Routine Load issues and Group Commit WAL pile-up. |
| doris-debug-deployment | 2 | FE/BE startup failures and port conflicts. |
| doris-debug-data-lake | 2 | External catalog issues for Hive, Iceberg, Paimon and Hudi. |
| doris-debug-compaction | 2 | Compaction -235 and too-many-versions errors. |
| doris-debug-cloud | 2 | Storage-compute separation (cloud mode) issues. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

The hard part of Apache Doris is not the SQL but the decisions around it: which data model, how to bucket and partition, whether a slow query is a plan problem or a tablet problem. This skill set encodes that decision logic, and it separates the "what to do" (best practices and architecture advisor) from the "what broke" (a symptom router plus ten domain-specific debug skills).

The contributor side is equally disciplined: a change flows from develop-with-evidence while written, through doris-pr-description when opened, to doris-repo-review when reviewed, connected by a handoff file so the PR description is written from evidence gathered during development rather than reconstructed from the diff. The verify/ harness regression-tests the cluster-side claims against a live cluster and doriscli, which is uncommon for a skill repository and worth copying for any agent-facing reference that makes factual claims.

## Usage

| You say | What happens |
|---|---|
| "Design tables for a 2 TB/day clickstream workload" | doris-architecture-advisor chooses the design, then doris-best-practices checks the DDL. |
| "Review this DDL before I ship it" | doris-best-practices applies its pre-flight checklist to the CREATE TABLE. |
| "Imports keep failing with -235" | doris-debug routes to its compaction domain skill. |
| "Why is this query slow? here is the profile" | doris-profile-reader triages the bottleneck from the profile. |
| "Fix this bug and open a PR for it" | develop-with-evidence implements, then doris-pr-description writes and checks the PR. |
| "/doris-repo-review https://github.com/apache/doris/pull/66807" | doris-repo-review runs the CI-style review locally. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/apache/doris-skills/main/skills/doris-best-practices/SKILL.md | head -12
```

Confirm the skill layout at `skills/<name>/SKILL.md` on the `main` branch, then optionally run the bundled self-test for the PR description checker: `python3 skills/doris-pr-description/scripts/check_pr.py --self-test`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| doris-best-practices | Pass | Pass | Pass |
| doris-architecture-advisor | Pass | Pass | Pass |
| doris-profile-reader | Pass | Pass | Pass |
| doris-debug | Pass | Pass | Warn |
| doris-repo-review | Pass | Pass | Warn |
| doris-pr-description | Pass | Pass | Warn |
| doris-debug-resource-isolation | Pass | Pass | Warn |
| doris-debug-tablet | Pass | Pass | Warn |
| doris-debug-query | Pass | Pass | Warn |
| doris-debug-node | Pass | Pass | Pass |
| doris-debug-materialized-view | Pass | Pass | Pass |
| doris-debug-import | Pass | Pass | Pass |
| doris-debug-deployment | Pass | Pass | Warn |
| doris-debug-data-lake | Pass | Pass | Pass |
| doris-debug-compaction | Pass | Pass | Pass |
| doris-debug-cloud | Pass | Pass | Pass |

The sample covers all 16 indexed listings. It carries no Fail verdicts; seven listings carry a Snyk Warn, and every Gen Agent Trust Hub and Socket cell passes. The contributor-side skills run git, gh and python3 against a source checkout, so review their scripts before granting them GitHub write access.

## Limitations

- Snapshot data, verified 2026-12-20: 644 combined installs across 16 indexed listings; 56 GitHub stars; Apache-2.0 license; last pushed 2026-12-18. Counts drift over time.
- The cluster-side skills depend on doriscli for structured SQL and profile access; without it they fall back to MySQL-protocol SQL and the FE HTTP API.
- develop-with-evidence is in the tree but not indexed on skills.sh, so its install count is not reflected in this snapshot.
- Cluster lifecycle, billing and networking are deliberately out of scope and deferred to the platform's cluster-management console.
- Seven listings carry a Snyk Warn; there are no Fail verdicts.

## Related

- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [Astro Skills - Island Architecture for Agents](/hermes/skills/catalog/astrolicious-astro-setup)
- [Confluent Agent Skills - Kafka and Flink Skill Suite](/hermes/skills/catalog/confluent-agent-skills-setup)
- [Harper Agent Skills - Harper Development Skills Setup](/hermes/skills/catalog/harperfast-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read doris-architecture-advisor before doris-best-practices when designing from a workload; the advisor picks the model and the practices check the DDL.
- Run the doris-best-practices pre-flight checklist on every CREATE TABLE the advisor produces.
- Keep CLI-CONTRACT.md and doriscli in sync if you extend the skills; that file is the contract for commands and JSON fields.
- Use doris-debug as the single entry point for production symptoms and let it route to the right domain skill.
- For contributor work, let develop-with-evidence leave a handoff file so doris-pr-description is written from evidence rather than reconstructed from the diff.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
