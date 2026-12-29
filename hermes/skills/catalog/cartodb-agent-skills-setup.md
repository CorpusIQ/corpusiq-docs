---
title: "CARTO Agent Skills - Location Intelligence Suite Setup"
description: "cartodb/agent-skills: 1.6K combined installs across 24 listings; agent skills for CARTO mapping, spatial SQL, and location analytics."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cartodb-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "location intelligence", "spatial sql", "gis", "carto"]
---

# CARTO Agent Skills - Setup Guide

**Source:** [cartodb/agent-skills](https://www.skills.sh/cartodb/agent-skills) via skills.sh - 1.6K combined installs across 24 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 8 stars, MIT license, `master` branch, last pushed 2026-12-22, one skill per folder (`skills/<name>/SKILL.md` with `references/`), plus `commands/carto/*.toml`, plugin manifests and a shared `skills/catalog.json`, 190 files.
**Category:** Location intelligence and geospatial analysis (CARTO mapping, spatial SQL, spatial statistics, and data warehouse integration).
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

cartodb/agent-skills is a catalog of agent skills that teach AI coding tools to drive CARTO, the cloud-native location intelligence platform, correctly: the right tool for the task, the right SQL dialect, the right job-handling patterns, and the right import shape. Each skill is a short playbook the agent loads on demand when a request matches its domain, so it produces idiomatic, working CARTO output the first time.

Skills route to the CARTO MCP server for in-conversation work and the CARTO CLI for scripting and automation. The 24 indexed listings are organized in three tiers: utility operations (auth, connect, query, explore), platform surfaces (import/export, workflows, Builder maps, app generation), and use-case patterns for common spatial analyses (hotspots, autocorrelation, GWR, enrichment, trade areas, site selection, territory planning, routing and ArcGIS migration).

## Installation

The README points to the official docs at docs.carto.com/carto-for-agents/agent-skills and to `docs/install-matrix.md` for install details, and it does not carry an explicit `npx skills add` line. Ready-made install manifests ship for Claude Code, Codex, Gemini CLI and the Skills CLI; for harnesses that only accept a web upload (Claude.ai, Gemini Enterprise), each release ships one zip per skill. The skills.sh listing command is:

```bash
npx skills add cartodb/agent-skills
```

All load paths read the same skills from a single source of truth, `skills/catalog.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| carto-site-selection | 75 | Build site selection and cannibalization workflows to score candidate locations and find twin areas. |
| carto-create-builder-maps | 75 | Author, edit, publish and validate CARTO Builder maps via the MCP server or the CLI. |
| carto-basics | 73 | First-time CARTO setup: the MCP and CLI access paths, install, authentication, profiles and async jobs. |
| carto-trade-area-analysis | 72 | Build trade area and catchment workflows with isochrones, drive times and billboard scoring. |
| carto-composite-scoring | 71 | Build composite score and index workflows: weighted scores, PCA, supervised or unsupervised scoring. |
| carto-arcgis-migration | 71 | End-to-end ArcGIS Portal / AGOL to CARTO migration: discover, migrate data, migrate maps. |
| carto-hotspot-analysis | 70 | Build Getis-Ord Gi* hotspot and spacetime hotspot workflows. |
| carto-explore-datawarehouse | 70 | Discover schemas, tables, columns and CARTO named sources in the connected warehouse. |
| carto-develop-app | 70 | Generate a CARTO + deck.gl geospatial app with layers, widgets, filters and auth. |
| carto-create-workflow | 70 | Build, schedule and operate analytics DAGs in CARTO Workflows. |
| carto-territory-planning | 69 | Build territory balancing and location allocation workflows. |
| carto-query-datawarehouse | 69 | Write spatial SQL against the connected warehouse with dialect-specific guidance. |
| carto-import-export-data | 69 | Import geospatial files, export results, and prepare tilesets for fast rendering. |

The remaining 11 indexed listings range from 11 to 68 installs.

## Why This Matters for Hermes Agents

Spatial analysis is easy to get subtly wrong: the wrong SQL dialect, the wrong job pattern, or the wrong import shape produces a result that looks right but is not. This suite packages those details as small playbooks a Hermes agent loads per request, so a mapping or analysis task lands idiomatic the first time instead of through trial and error.

The tiered layout matters for builders: utility skills cover setup and warehouse access once, platform skills cover product surfaces, and use-case skills compose them into named analyses (hotspots, trade areas, site selection) with trigger keywords. An agent routes on intent, not on a monolithic runbook.

For agents that run in chat hosts, the MCP server is the primary path for inline, in-conversation work including creating and editing maps; the CLI covers scripting, CI/CD, headless and bulk or cross-org work. Both are the same platform, and the skills encode which path fits which task.

## Usage

| You say | What happens |
|---|---|
| "Show me these points on a map" | Loads carto-render-inline-map and renders an ad-hoc deck.gl map inline in the chat. |
| "Where should we open the next store" | Loads carto-site-selection and scores candidates with cannibalization analysis. |
| "Migrate our ArcGIS Portal to CARTO" | Loads carto-arcgis-migration and runs discover, migrate-data and migrate-maps phases. |
| "Build a map from this data" | Loads carto-create-builder-maps and authors, validates and publishes a Builder map. |
| "Find hotspots in this dataset" | Loads carto-hotspot-analysis and runs Getis-Ord Gi* cluster detection. |
| "Query the warehouse with spatial SQL" | Loads carto-query-datawarehouse with dialect-specific guidance for the target warehouse. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cartodb/agent-skills/master/skills/carto-basics/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cartodb/agent-skills/master/skills/carto-create-builder-maps/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger keywords.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| carto-site-selection | Pass | Pass | Pass |
| carto-create-builder-maps | Pass | Pass | Fail |
| carto-basics | Pass | Pass | Pass |
| carto-trade-area-analysis | Pass | Pass | Warn |
| carto-composite-scoring | Pass | Pass | Pass |
| carto-arcgis-migration | Warn | Warn | Pass |
| carto-hotspot-analysis | Pass | Pass | Pass |
| carto-explore-datawarehouse | Pass | Pass | Pass |
| carto-develop-app | Pass | Pass | Warn |
| carto-create-workflow | Pass | Pass | Pass |
| carto-territory-planning | Pass | Pass | Pass |
| carto-query-datawarehouse | Pass | Pass | Pass |
| carto-import-export-data | Pass | Pass | Pass |
| carto-spatial-enrichment | Pass | Pass | Warn |
| carto-spatial-autocorrelation | Pass | Pass | Pass |
| carto-routing-od-analysis | Pass | Pass | Pass |
| carto-render-inline-map | Pass | Pass | Pass |
| carto-preview-builder-map | Pass | Pass | Warn |
| carto-manage-platform | Pass | Pass | Pass |
| carto-gwr | Pass | Pass | Pass |

The sample covers 20 of 24 indexed listings, with 53 Pass, 6 Warn and 1 Fail across the three scanners. The single Fail cell is carto-create-builder-maps (Snyk), and the six Warn cells include carto-arcgis-migration (Gen Agent Trust Hub and Socket). The four listings not sampled were carto-geocoding, carto-find-spatial-data, carto-connect-datawarehouse and carto-raster-algebra, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 1,615 combined installs across 24 indexed listings; 8 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- Only 20 of the 24 indexed listings carry a sampled security verdict above; carto-geocoding, carto-find-spatial-data, carto-connect-datawarehouse and carto-raster-algebra are unreviewed here.
- The repository's default branch is `master`, not `main`; keep that branch in any raw SKILL.md URLs.
- The README does not carry an explicit install command; it defers to the docs site and `docs/install-matrix.md`, so the `npx skills add` line above is the skills.sh listing command.
- Most workflows need a CARTO account and the CARTO MCP server or CLI authenticated against it.

## Related

- [Mapbox Agent Skills - Location Development Suite Setup](/hermes/skills/catalog/mapbox-agent-skills-setup)
- [CesiumJS Agent Skills - 3D Geospatial Suite Setup](/hermes/skills/catalog/cesiumgs-cesiumjs-skills-setup)
- [Google Maps API Skill - CLI Client Setup](/hermes/skills/catalog/tivojn-google-maps-api-skill-setup)
- [Geo-Sleuth - Photo Geolocation for Agents](/hermes/skills/catalog/geo-sleuth-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run carto-basics first: it orients on the MCP and CLI access paths and covers authentication once.
- Pick the tier that matches the job: utility for setup, platform for product surfaces, use-case for named analyses.
- Use the MCP server for inline, in-conversation work and the CLI for scripting, CI/CD and bulk or cross-org jobs.
- Preview a saved Builder map with carto-preview-builder-map before editing, and reserve carto-render-inline-map for throwaway deck.gl views.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
