---
title: "Baidu Maps JSAPI Skills - Web Map Development Setup"
description: "baidu-maps/jsapi-skills: 0.9K combined installs across 4 listings; Baidu Map JSAPI skills for web map development, 3D maps and map UI components."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/baidu-maps-jsapi-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "baidu maps", "web maps", "3d maps", "map ui"]
---

# Baidu Maps JSAPI Skills - Setup Guide

**Source:** [baidu-maps/jsapi-skills](https://www.skills.sh/baidu-maps/jsapi-skills) via skills.sh - 0.9K combined installs across 4 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 47 stars, no LICENSE file, `main` branch, last pushed 2026-12-23, one skill per folder under `skills/` (four folders), 118 files.
**Category:** Baidu Map JSAPI web development (2D/2.5D WebGL maps, 3D map visualization, map UI components)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 11 Pass, 1 Warn, 0 Fail.

baidu-maps/jsapi-skills is an official Baidu Map collection of AI assistant skills for the Baidu Map JavaScript API (JSAPI). The four indexed listings cover WebGL 2D/2.5D map development (bmap-jsapi-gl), the 4.0 API with visualization dashboards and custom styles (bmap-jsapi-v4), the MapV-Three 3D map library (indexed as bmap-jsapi-three) and the lightweight UI component kit (jsapi-ui-kit). Skills ship one per folder under `skills/`, each with a SKILL.md index and a `references/` tree of API docs.

The README is in English (with a Chinese translation) and documents both a skills CLI install and a manual clone-and-symlink route for Claude Desktop and Cursor.

## Installation

Recommended via the skills CLI:

```bash
npx skills add baidu-maps/jsapi-skills
```

The manual route clones the repository (or unzips a release asset), then symlinks each skill folder into the agent's skills directory:

```bash
git clone https://github.com/baidu-maps/jsapi-skills.git
cd jsapi-skills
ln -sfn "$(pwd)/skills/bmap-jsapi-gl" ~/.claude/skills/bmap-jsapi-gl
```

The README repeats the same symlink pattern for Cursor (`~/.cursor/skills/`) and covers all four skill folders.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bmap-jsapi-gl | 349 | Baidu Map JSAPI WebGL (BMapGL) development: map initialization, overlays, events, layers, routing and geocoding for 2D/2.5D maps. |
| jsapi-ui-kit | 266 | Baidu Map UI components: PlaceSearch, PlaceDetail, PlaceAutocomplete and RoutePlan for quick map interface building. |
| bmap-jsapi-three | 249 | MapV-Three 3D map visualization on three.js: base maps, 3D models, geo data, LBS services, GIS analysis, measurement and editing. |
| bmap-jsapi-v4 | 51 | Baidu Map JavaScript API 4.0: BMapVisual dashboards, heatmaps, track playback, custom basemap styles and TypeScript integration. |

No indexed listings fall below the table cutoff; all 4 appear above.

## Why This Matters for Hermes Agents

Baidu Map JSAPI is the dominant mapping SDK for Chinese web apps, and its API surface is large and versioned (WebGL BMapGL versus the 4.0 BMap namespace). The failure mode for an agent is mixing versions or inventing overlay options. These skills pin the exact API for each version, so a Hermes agent generates code that matches the loader and namespace it is actually using.

The 4.0 skill carries the dashboard and data-visualization workflows (heatmaps, flight lines, track playback, area masking) that a plain code assistant would otherwise improvise. The UI kit supplies ready place-search and route components instead of hand-rolled autocomplete, and the MapV-Three skill extends the same stack to 2D/3D integrated maps and digital twins, which is a different library with different initialization.

## Usage

| You say | What happens |
|---|---|
| "Show a marker and info window on a Baidu map" | Loads bmap-jsapi-gl and returns the BMapGL init, marker and info-window code. |
| "Make a map dashboard with heatmaps and track playback" | Loads bmap-jsapi-v4 and uses BMapVisual recipes for the dashboard layers. |
| "Add place search and route planning to my map page" | Loads jsapi-ui-kit and returns PlaceSearch and RoutePlan component usage. |
| "Build a 3D digital twin of this district" | Loads bmap-jsapi-three and scaffolds the MapV-Three 3D scene. |
| "Hide everything outside this administrative boundary" | Loads bmap-jsapi-v4 and applies the administrative district mask. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/baidu-maps/jsapi-skills/main/skills/bmap-jsapi-gl/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/baidu-maps/jsapi-skills/main/skills/jsapi-ui-kit/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/baidu-maps/jsapi-skills/main/skills/mapv-three-skill/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bmap-jsapi-gl | Pass | Pass | Pass |
| jsapi-ui-kit | Pass | Pass | Pass |
| bmap-jsapi-three | Pass | Pass | Pass |
| bmap-jsapi-v4 | Pass | Pass | Warn |

All four sampled skills passed every scanner except one Warn on bmap-jsapi-v4 in Snyk; there are no Fail cells.

## Limitations

- Snapshot data, verified 2026-12-30: 915 combined installs across 4 indexed listings; 47 GitHub stars; no LICENSE file; last pushed 2026-12-23. Counts drift over time.
- The indexed listing bmap-jsapi-three maps to the `skills/mapv-three-skill/` folder; the two names differ.
- The README notes the repository may use per-skill licenses but ships no LICENSE file of its own.
- Maps need a Baidu Map API key (ak); the get-ak reference covers obtaining one.
- The reference docs are version-specific, so an agent must match the loader version to the skill it loads.

## Related

- [Mapbox Agent Skills - Location Development Suite Setup](/hermes/skills/catalog/mapbox-agent-skills-setup)
- [MapLibre Agent Skills - Mapping Code Guidance Setup](/hermes/skills/catalog/maplibre-agent-skills-setup)
- [Google Maps API Skill - CLI Client Setup](/hermes/skills/catalog/tivojn-google-maps-api-skill-setup)
- [Google Maps Scraper Kit - Local Lead Lists Setup](/hermes/skills/catalog/mahanaicoach-google-maps-scraper-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Match the skill to the loader: bmap-jsapi-gl for BMapGL WebGL, bmap-jsapi-v4 for the 4.0 BMap namespace.
- Set up a Baidu Map API key (ak) before generating code; the get-ak reference walks through it.
- Install one folder at a time with the symlink route so you do not pull the full 3D and UI kits for a simple map.
- For data dashboards, start from the bmap-jsapi-v4 BMapVisual recipes instead of hand-writing visualization layers.
- Re-check the map API version when a generated snippet fails; mixing WebGL and 4.0 APIs is the most common breakage.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
