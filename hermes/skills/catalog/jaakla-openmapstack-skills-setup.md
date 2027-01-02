---
title: "OpenMapStack Skills - Reproducible GIS Analysis Setup"
description: "jaakla/openmapstack-skills: 0.3K combined installs across 9 listings; reproducible GIS analysis skills on an open geospatial stack."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jaakla-openmapstack-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "gis", "geospatial", "osm"]
---

# OpenMapStack Skills - Setup Guide

**Source:** [jaakla/openmapstack-skills](https://www.skills.sh/jaakla/openmapstack-skills) via skills.sh - 0.3K combined installs across 9 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 147 stars, MIT license, `main` branch, last pushed 2026-12-31, skills under `skills/<skill>/SKILL.md`, 1,112 files.
**Category:** Reproducible GIS analysis on an open geospatial stack (OSM, Overture, STAC, DuckDB, PostGIS, QGIS, MapLibre).
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 13 Pass, 7 Warn, 1 Fail.

OpenMapStack is a skill collection for reproducible, validated GIS analysis. The generalist skill (open-map-stack) plans multi-stage geospatial work and jointly chooses sources, compute, storage and delivery, while the specialist skills answer bounded questions in a fixed format: data discovery, spatial SQL, Sentinel-2 and raster analysis, OpenStreetMap extraction and walking-access measurement.

The suite pairs each skill with a validation layer: reproducible-gis-project compiles a project.yaml with a canonical pipeline and pinned sources, and an OpenMapStack CLI (`openmapstack`) executes, checks and validates runs. The open-first stack favors OSM, Overture, STAC, DuckDB, PostGIS, QGIS and MapLibre over proprietary tooling.

## Installation

Install every skill, or one by name, with the skills CLI (version 1.5.26):

```bash
npx skills@1.5.26 add jaakla/openmapstack-skills --skill '*' -a codex -y
npx skills@1.5.26 add jaakla/openmapstack-skills --skill open-map-stack -a codex -y
```

Keep the quotes around `*` so the shell does not expand it. Use `-a claude-code` or `-a cursor` for other agents. The repository is also a Claude Code plugin marketplace (`/plugin marketplace add jaakla/openmapstack-skills`). The optional CLI installs separately into a virtual environment:

```bash
python -m pip install 'openmapstack[geo]==0.7.0'
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| open-map-stack | 106 | Plans and executes ambiguous or multi-stage GIS work, jointly choosing sources, compute, storage and delivery. |
| open-gis | 79 | Legacy listing: no matching directory in the current tree; the README treats it as a different, older identifier. |
| spatial-sql | 52 | Writes, reviews and optimizes spatial SQL on DuckDB Spatial, PostGIS, BigQuery GIS, Snowflake or Sedona. |
| geospatial-data-discovery | 46 | Finds and assesses authoritative geospatial datasets against coverage, license and completeness requirements. |
| reproducible-gis-project | 43 | Compiles and validates a reproducible GIS project with pinned sources and a canonical pipeline. |
| sentinel-2-analysis | 1 | Turns Sentinel-2 L2A scenes into masked reflectance, indices and composites. |
| raster-analysis | 1 | Combines and summarizes rasters with grid alignment, NoData handling and zonal statistics. |
| osm-data-analysis | 1 | Extracts and counts OpenStreetMap features from a pinned, dated extract with ODbL attribution. |
| accessibility-analysis | 1 | Measures walking access at city scale from a pinned OSM extract with OSMnx and pandana. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

GIS analysis is easy to fake and hard to verify: an agent can produce a plausible map from mismatched rasters, a wrong coordinate reference system, or an unpinned data extract, and no one notices until the result is used for a decision. This suite bakes reproducibility and validation into the workflow, so a Hermes agent produces work that can be rerun and checked rather than a one-off artifact.

The routing design is the part worth copying for builders: the generalist plans and arbitrates architecture, and each specialist owns a bounded task with explicit hand-off rules, so a question about SQL syntax goes to spatial-sql while a full project goes to open-map-stack. That keeps individual answers short and correct.

The validation layer is the closing argument: reproducible-gis-project records pinned sources, an executable correction step, and a rerun path, and the CLI checks the produced artifact rather than trusting the pipeline's own report. That is the difference between a report and an audit.

## Usage

| You say | What happens |
|---|---|
| "Find authoritative elevation data for this region" | Loads geospatial-data-discovery and returns assessed sources with license and completeness. |
| "Optimize this spatial query" | Loads spatial-sql and rewrites it on the chosen engine with CRS correctness. |
| "Build a walking-access map for this city" | Loads accessibility-analysis and computes reachable destinations from a pinned OSM extract. |
| "Turn these Sentinel-2 scenes into a composite" | Loads sentinel-2-analysis and produces masked reflectance and indices. |
| "Make my GIS project reproducible" | Loads reproducible-gis-project and produces a project.yaml with a canonical pipeline. |
| "Plan a multi-stage GIS analysis" | Loads open-map-stack and chooses sources, compute, storage and delivery for the scale. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jaakla/openmapstack-skills/main/skills/open-map-stack/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jaakla/openmapstack-skills/main/skills/spatial-sql/SKILL.md | head -8
```

After installing, check the installed skills with `npx skills@1.5.26 list`. The legacy open-gis listing has no matching directory in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| open-map-stack | Pass | Pass | Warn |
| open-gis | Pass | Pass | Warn |
| spatial-sql | Pass | Pass | Warn |
| geospatial-data-discovery | Pass | Pass | Fail |
| reproducible-gis-project | Pass | Pass | Warn |
| sentinel-2-analysis | Pass | None | Warn |
| raster-analysis | not parsed | not parsed | not parsed |
| osm-data-analysis | Pass | None | Warn |
| accessibility-analysis | Pass | None | Warn |

The sample covers all 9 indexed listings, with 13 Pass, 7 Warn and 1 Fail across the parsed cells. One Snyk Fail lands on geospatial-data-discovery, three skills carry a None Socket cell (sentinel-2-analysis, osm-data-analysis, accessibility-analysis), and raster-analysis has all three cells not parsed.

## Limitations

- Snapshot data, verified 2027-01-02: 330 combined installs across 9 indexed listings; 147 GitHub stars; MIT; last pushed 2026-12-31. Counts drift over time.
- The install index outruns the tree: open-gis carries install counts and a verdict but has no matching directory in the current repository, where the README treats it as a legacy identifier.
- The OpenMapStack CLI is separate from skill installation, and native dependencies (GDAL, PROJ, QGIS, PostGIS) need external setup that the CLI only reports, not installs.
- The default example is EU-centered; the generalist's project contract names no country, so non-EU work needs explicit sources.
- Three skills carry no Socket verdict (None) and raster-analysis has no parsed verdicts, so that sample is incomplete.

## Related

- [Esri Developer Agent Skills - ArcGIS Development Setup](/hermes/skills/catalog/esri-developer-agent-skills-setup)
- [Mapbox Agent Skills - Location Development Suite Setup](/hermes/skills/catalog/mapbox-agent-skills-setup)
- [Baidu Maps JSAPI Skills - Web Map Development Setup](/hermes/skills/catalog/baidu-maps-jsapi-skills-setup)
- [Geo-Sleuth - Photo Geolocation for Agents](/hermes/skills/catalog/geo-sleuth-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with open-map-stack when the architecture is undecided; the specialists assume a chosen source and engine.
- Install only the specialist you need; each answers a bounded question without pulling in the whole suite.
- Keep the quotes around `*` in the all-skills install, or the shell expands it.
- Route OSM feature extraction to osm-data-analysis, and walking-access work to accessibility-analysis, before generalizing.
- Treat the CLI's native-dependency warnings as unverified; confirm GDAL and PostGIS availability before a production run.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
