---
title: "CesiumJS Agent Skills - 3D Geospatial Suite Setup"
description: "cesiumgs/cesiumjs-skills: 4.4K combined installs. Curated CesiumJS agent skills covering 3D Tiles, camera, imagery, terrain and shaders."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cesiumgs-cesiumjs-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "cesiumjs", "3d geospatial", "webgl"]
---

# CesiumJS Skills - Setup Guide

**Source:** [cesiumgs/cesiumjs-skills](https://www.skills.sh/cesiumgs/cesiumjs-skills) via skills.sh - 4.4K combined installs across 15 indexed listings; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [cesiumgs/cesiumjs-skills](https://github.com/cesiumgs/cesiumjs-skills), 199 stars, Apache-2.0 license, branch main, last pushed 2026-09-14, not archived. Skills live in skills/<name>/SKILL.md at the repo root.

**Category:** 3D Geospatial Development - CesiumJS domain skills for globe rendering, 3D Tiles, camera control, imagery, terrain and shaders

**Quality Tier:** 🟢 all fifteen sampled listings pass Gen Agent Trust Hub, Socket and Snyk.

CesiumJS is an open-source 3D geospatial engine for rendering globes and maps in the browser. This pack, published under the CesiumGS GitHub organization, collects 14 domain skills plus a bootstrap orientation skill, together covering ~551 public symbols across the CesiumJS v1.143 API surface.

Each domain skill owns one area of the library: camera control, 3D Tiles loading, imagery and terrain, primitives, entities, materials, shaders, spatial math, interaction, models and particles, time properties, and core utilities. A bootstrap skill, using-cesiumjs-skills, maps the 14 domains and explains how passive activation selects the right one when a CesiumJS request arrives. The repository also ships as a Claude Code plugin with a SessionStart hook and a Chrome DevTools MCP integration for browser-based verification.

## Installation

The skills follow the Agent Skills open standard, so they install the same way as any other skills pack. Copy or symlink the skills/ directory into your workspace, and they are discovered automatically from skills/<name>/SKILL.md.

For Claude Code, install the official plugin from the terminal:

```bash
claude plugin marketplace add CesiumGS/cesiumjs-skills
```

Or from inside Claude Code:

1. Type /plugin and press Enter
2. Select Add Marketplace
3. Enter CesiumGS/cesiumjs-skills
4. Type /plugin again, select Install Plugin, and choose cesiumjs-skills

After installing, run /reload-plugins to activate the skills in the current session. The plugin also carries a SessionStart hook and a Chrome DevTools MCP server (configured in .mcp.json) for browser-based verification.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cesiumjs-camera | 330 | Camera positioning, flyTo and lookAt animation, and navigation constraints |
| cesiumjs-viewer-setup | 328 | Initializing the Viewer or CesiumWidget, widgets, Ion tokens and scene setup |
| cesiumjs-3d-tiles | 313 | Loading 3D Tiles and Mapbox Vector Tiles, styling, voxels and point clouds |
| cesiumjs-spatial-math | 311 | Cartesian3, Cartographic, Matrix4 and Quaternion coordinate math |
| cesiumjs-interaction | 303 | ScreenSpaceEventHandler, picking and modifier-key input handling |
| cesiumjs-primitives | 301 | Low-level Primitive and GeometryInstance rendering and draw batching |
| cesiumjs-terrain-environment | 287 | TerrainProvider, globe, atmosphere, sky, fog and lighting |
| cesiumjs-entities | 286 | The Entity API and GeoJSON, KML, CZML and GPX data sources |
| using-cesiumjs-skills | 281 | Bootstrap orientation that maps the 14 domain skills and their activation |
| cesiumjs-models-particles | 277 | Models, glTF/GLB loading, edge display and particle systems |
| cesiumjs-imagery | 277 | ImageryProvider base maps, WMS, WMTS, Bing and split-screen compare |
| cesiumjs-materials-shaders | 274 | Fabric materials, PBR image-based lighting and post-processing effects |
| cesiumjs-core-utilities | 271 | Resource, Color, Event, RequestScheduler and helper functions |
| cesiumjs-time-properties | 269 | Clock, JulianDate and time-dynamic entity properties |
| cesiumjs-custom-shader | 265 | CustomShader GLSL bodies and EXT_structural_metadata feature IDs |

All 15 indexed listings clear the 260-install threshold and appear in the table above.

## Why This Matters for Hermes Agents

CesiumJS is one of the most widely used open-source 3D geospatial engines, and this is the publisher's own skill set for it. Rather than one monolithic skill, it splits the v1.143 API surface into 14 domain skills, each owning a slice of the library: camera control, 3D Tiles loading, imagery and terrain, primitives, entities, materials, shaders, spatial math, interaction, models and particles, time properties, and core utilities. A bootstrap skill, using-cesiumjs-skills, maps the domains and explains how passive activation selects the right one when a CesiumJS request arrives. For a Hermes agent builder, the suite is a clean reference for decomposing a large library into name-level skills with explicit use-when triggers, and for keeping a shared orientation skill on top of them. The domain map in docs/DOMAINS.md assigns every public class, function and enum to exactly one skill, which is a useful pattern for keeping a large skill family non-overlapping.

## Usage

| You say | What happens |
|---|---|
| "Initialize a Cesium viewer with an Ion token" | cesiumjs-viewer-setup loads, covering Viewer/CesiumWidget and scene configuration |
| "Load a 3D Tileset with styling and pick features on click" | cesiumjs-3d-tiles and cesiumjs-interaction activate for tilesets and picking |
| "Position the camera and fly to these coordinates" | cesiumjs-camera activates with flyTo, lookAt and setView guidance |
| "Add imagery and terrain, then compare two base maps side by side" | cesiumjs-imagery and cesiumjs-terrain-environment cover providers and split-screen |
| "Write a custom GLSL shader for a model with feature IDs" | cesiumjs-custom-shader loads for shader bodies and EXT_structural_metadata |
| "Add dynamic entities from a GeoJSON file with a time slider" | cesiumjs-entities and cesiumjs-time-properties cover data sources and clocks |
| "Convert between screen, world and Cartesian coordinates" | cesiumjs-spatial-math activates with matrix and coordinate conversion guidance |

## Verification

For a workspace install, confirm the skills directory is present and the domain skills are laid out as expected:

```bash
ls skills/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/cesiumgs/cesiumjs-skills/main/skills/cesiumjs-camera/SKILL.md
```

The repo is small and human-readable: each of the 14 domain skills is a directory under skills/ with a SKILL.md, plus the using-cesiumjs-skills bootstrap and a docs/DOMAINS.md symbol map. On Claude Code, finish with /reload-plugins to activate the plugin.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cesiumjs-camera | Pass | Pass | Pass |
| cesiumjs-viewer-setup | Pass | Pass | Pass |
| cesiumjs-3d-tiles | Pass | Pass | Pass |
| cesiumjs-spatial-math | Pass | Pass | Pass |
| cesiumjs-interaction | Pass | Pass | Pass |
| cesiumjs-primitives | Pass | Pass | Pass |
| cesiumjs-terrain-environment | Pass | Pass | Pass |
| cesiumjs-entities | Pass | Pass | Pass |
| using-cesiumjs-skills | Pass | Pass | Pass |
| cesiumjs-models-particles | Pass | Pass | Pass |
| cesiumjs-imagery | Pass | Pass | Pass |
| cesiumjs-materials-shaders | Pass | Pass | Pass |
| cesiumjs-core-utilities | Pass | Pass | Pass |
| cesiumjs-time-properties | Pass | Pass | Pass |
| cesiumjs-custom-shader | Pass | Pass | Pass |

Across the fifteen sampled skills the three scanners returned 45 Pass, 0 Warn and 0 Fail.

## Limitations

- Snapshot data, verified 2026-11-30: 4,373 combined installs across 15 indexed listings; 199 GitHub stars; Apache-2.0 license; last pushed 2026-09-14. Counts drift over time.
- The skills target CesiumJS v1.143 specifically; the domain map in docs/DOMAINS.md assigns symbols to that version, so newer API additions may not be covered yet.
- The suite is oriented to browser-based CesiumJS development; it does not cover Cesium for Unreal or other non-web Cesium runtimes.
- Install counts are skills.sh metrics and may not reflect actual repository usage.
- Security verdicts are a point-in-time sample of fifteen skills; re-check before production use.

## Related

- [Mapbox Agent Skills - Location Development Suite Setup](/hermes/skills/catalog/mapbox-agent-skills-setup)
- [Three.js Agent Skills - 3D & WebGL Suite Setup](/hermes/skills/catalog/threejs-agent-skills-setup)
- [Three Agent Skills - Three.js and R3F Standards](/hermes/skills/catalog/three-agent-skills-setup)
- [Three.js Game Skills - 3D Game Development Suite Setup](/hermes/skills/catalog/threejs-game-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole suite rather than a single skill: the 14 domain skills partition the API, and the bootstrap skill routes requests to the right one.
- Start from using-cesiumjs-skills to see how passive activation maps a CesiumJS request to the correct domain skill.
- Keep docs/DOMAINS.md handy: it assigns every public class, function and enum to exactly one skill, so there is no overlap between domains.
- If you build with Claude Code, prefer the plugin install so the SessionStart hook and Chrome DevTools MCP integration come along for browser-based verification.
- These skills target CesiumJS v1.143; check the domain map for any API added after that release.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
