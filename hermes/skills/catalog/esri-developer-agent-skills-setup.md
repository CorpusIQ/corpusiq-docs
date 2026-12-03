---
title: "Esri Developer Agent Skills - ArcGIS Development Setup"
description: "esri/esri-developer-agent-skills: 1.9K combined installs across 16 indexed listings, Esri's official ArcGIS development skills for SDK and API work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/esri-developer-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "arcgis", "gis", "mapping", "esri"]
---

# Esri Developer Agent Skills - Setup Guide

**Source:** [esri/esri-developer-agent-skills](https://www.skills.sh/esri/esri-developer-agent-skills) via skills.sh - 1.9K combined installs across 16 indexed listings; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [Esri/esri-developer-agent-skills](https://github.com/Esri/esri-developer-agent-skills), 45 stars, Apache-2.0, branch main, last pushed 2026-12-01, not archived. The skills ship as SKILL.md files under skills/.

**Category:** Geospatial development - Esri's official agent skills for building ArcGIS applications across SDKs, APIs, and supported open-source libraries

**Quality Tier:** 🟡 Yellow. 16 of 16 skills sampled: 35 Pass, 13 Warn, 0 Fail verdicts across the three scanners. The 13 Warn cells are all Snyk verdicts on the SDK and API skills; Gen Agent Trust Hub and Socket pass on every skill.

Esri Developer Agent Skills is Esri's official suite for building with ArcGIS. It bundles an installable plugin, reusable skills, and an Esri-hosted MCP server for official ArcGIS developer documentation. The skills walk agents through ArcGIS application requirements, authentication, and development with ArcGIS SDKs, APIs, and supported open-source libraries such as OpenLayers, MapLibre, and CesiumJS. The repository complies with the Agent Plugins 1.0 specification.

The README catalogs 15 skills: two core skills (gather requirements, follow authentication patterns) plus 13 SDK and API skills covering JavaScript, Python, .NET, Flutter, Kotlin, Swift, Unity, Unreal Engine, REST JS, Calcite, OpenLayers, MapLibre, and CesiumJS. The 16th indexed listing, build-with-arcgis-maps-sdk-for-qt, carries an install count but has no counterpart in the current skills/ tree.

## Installation

Install the full plugin from the marketplace to get the skills and the MCP server together, or install selected skills with npx:

```bash
npx skills add Esri/esri-developer-agent-skills
```

The README documents the same npx command for selected skills. Installing an individual skill does not configure the Esri MCP server for developer documentation; add https://developers-mcp.arcgis.com/mcp in your client's MCP settings using Streamable HTTP to enable documentation search. For client-specific marketplace and plugin steps, follow your client's documentation (the README links Claude Code, Cursor, VS Code, ChatGPT/Codex, Xcode, and AWS Kiro).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| build-with-arcgis-maps-sdk-for-javascript | 148 | Build and upgrade frontend apps with ArcGIS Maps SDK for JavaScript, its components, widgets, and Arcade |
| follow-arcgis-authentication-patterns | 146 | Choose and implement API key, user, or app authentication for ArcGIS applications |
| gather-arcgis-application-requirements | 144 | Clarify requirements and route to authentication and build skills before planning an ArcGIS app |
| build-with-calcite-design-system | 137 | Build accessible web interfaces with Calcite Design System components and design tokens |
| build-with-arcgis-rest-js | 137 | Build JavaScript and TypeScript apps that access ArcGIS services through ArcGIS REST JS |
| build-with-arcgis-api-for-python | 130 | Work with ArcGIS API for Python for scripts, notebooks, publishing, and portal administration |
| build-with-arcgis-maps-sdk-for-dotnet | 114 | Build native .NET GIS apps with WPF, WinUI, or .NET MAUI |
| build-with-arcgis-and-openlayers | 113 | Combine OpenLayers with ArcGIS basemaps, feature services, and location services |
| build-with-arcgis-maps-sdk-for-flutter | 111 | Build iOS and Android apps with ArcGIS Maps SDK for Flutter |
| build-with-arcgis-maplibre | 110 | Display ArcGIS basemaps and services in MapLibre GL JS with @esri/maplibre-arcgis |
| build-with-arcgis-maps-sdk-for-unreal-engine | 110 | Build Unreal Engine apps with ArcGIS Maps SDK for Unreal Engine |
| build-with-arcgis-and-cesiumjs | 109 | Build browser-based 3D mapping apps with CesiumJS and ArcGIS services |
| build-with-arcgis-maps-sdk-for-unity | 109 | Build Unity apps with ArcGIS Maps SDK for Unity |
| build-with-arcgis-maps-sdk-for-kotlin | 109 | Build Android apps with ArcGIS Maps SDK for Kotlin |
| build-with-arcgis-maps-sdk-for-swift | 109 | Build iOS, macOS, and visionOS apps with ArcGIS Maps SDK for Swift |
| build-with-arcgis-maps-sdk-for-qt | 18 | No counterpart in the current skills/ tree; the listing carries a name and install count only |

All 16 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This suite is a clean example of how a large platform vendor splits one domain into narrowly scoped skills. Two routing skills (requirements and authentication) sit in front of the SDK-specific skills, so an agent picks the matching build skill after the routing skills narrow the target stack. Each SDK skill scopes itself to one runtime and defers to the authentication skill for identity decisions, which keeps credential handling consistent across JavaScript, .NET, Kotlin, Swift, Unity, and the rest. The bundled MCP server gives the agent a live search path into official ArcGIS developer documentation, so SDK guidance stays current without the skill files themselves shipping a full docs mirror. The requirements-gathering skill is the notable pattern: it is marked mandatory before planning or rebuilding an ArcGIS app, and it routes to the authentication and build skills after clarifying consequential unknowns. That is a reusable shape for any domain where a general intake skill should gate a set of specialized build skills.

## Usage

| You say | What happens |
|---|---|
| "Help me plan a new ArcGIS web app" | /gather-arcgis-application-requirements clarifies unknowns and routes to the right authentication and build skills |
| "How do I authenticate this map app" | /follow-arcgis-authentication-patterns selects API key, user, or app authentication for the audience and product |
| "Build me a map with the JavaScript SDK" | /build-with-arcgis-maps-sdk-for-javascript guides widgets, layers, geometry, and Arcade |
| "Use OpenLayers with ArcGIS basemaps" | /build-with-arcgis-and-openlayers combines OpenLayers with ArcGIS basemaps, feature services, and location services |
| "Style my widgets with Calcite" | /build-with-calcite-design-system applies Calcite components, design tokens, and theming patterns |
| "Search the ArcGIS developer docs" | The Esri MCP server answers from official ArcGIS developer documentation once configured |
| "Show me how to do this in .NET" | /build-with-arcgis-maps-sdk-for-dotnet covers WPF, WinUI, and .NET MAUI setup and licensing |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/Esri/esri-developer-agent-skills/main/skills/build-with-arcgis-maps-sdk-for-javascript/SKILL.md
```

The requirements skill is the routing entry point:

```bash
curl -sL https://raw.githubusercontent.com/Esri/esri-developer-agent-skills/main/skills/gather-arcgis-application-requirements/SKILL.md
```

Both raw paths above return 200 on the main branch.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| build-with-arcgis-maps-sdk-for-javascript | Pass | Pass | Warn |
| follow-arcgis-authentication-patterns | Pass | Pass | Pass |
| gather-arcgis-application-requirements | Pass | Pass | Pass |
| build-with-calcite-design-system | Pass | Pass | Warn |
| build-with-arcgis-rest-js | Pass | Pass | Warn |
| build-with-arcgis-api-for-python | Pass | Pass | Warn |
| build-with-arcgis-maps-sdk-for-dotnet | Pass | Pass | Pass |
| build-with-arcgis-and-openlayers | Pass | Pass | Warn |
| build-with-arcgis-maps-sdk-for-flutter | Pass | Pass | Warn |
| build-with-arcgis-maplibre | Pass | Pass | Warn |
| build-with-arcgis-maps-sdk-for-unreal-engine | Pass | Pass | Warn |
| build-with-arcgis-and-cesiumjs | Pass | Pass | Warn |
| build-with-arcgis-maps-sdk-for-unity | Pass | Pass | Warn |
| build-with-arcgis-maps-sdk-for-kotlin | Pass | Pass | Warn |
| build-with-arcgis-maps-sdk-for-swift | Pass | Pass | Warn |
| build-with-arcgis-maps-sdk-for-qt | Pass | Pass | Warn |

Across the 16 sampled skills there are 35 Pass and 13 Warn cells; none fail. The 13 Warn cells are all Snyk verdicts on the SDK and API skills; Gen Agent Trust Hub and Socket pass on every skill.

## Limitations

- Snapshot data, verified 2026-12-03: 1,854 combined installs across 16 indexed listings; 45 GitHub stars; Apache-2.0; last pushed 2026-12-01. Counts drift over time.
- The install index outruns the tree: build-with-arcgis-maps-sdk-for-qt carries 18 installs but has no matching SKILL.md directory in the current skills/ tree.
- The skills are ArcGIS-specific and assume Esri products; they do not cover non-Esri GIS stacks beyond the supported open-source integrations.
- Installing individual skills does not configure the Esri MCP server, so documentation search needs a separate MCP setup step.
- The Snyk scanner flags 13 of the 16 skills with Warn verdicts, so re-check the security pages before production use.

## Related

- [Mapbox Agent Skills - Location Development Suite Setup](/hermes/skills/catalog/mapbox-agent-skills-setup)
- [MapLibre Agent Skills - Mapping Code Guidance Setup](/hermes/skills/catalog/maplibre-agent-skills-setup)
- [CesiumJS Agent Skills - 3D Geospatial Suite Setup](/hermes/skills/catalog/cesiumgs-cesiumjs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the requirements and authentication skills first; they route to the correct build skill for the target stack.
- Install the plugin instead of individual skills when you want the MCP server bundled with the skills.
- Keep any bundled references/ subfolders with a skill when you copy it manually, or its reference docs will not load.
- Add the MCP server URL manually if you installed skills only; linking the plugin's mcp.json from a skill does not register it.
- Start a new agent session after install and run npx skills list to confirm the plugin, skills, and MCP server are available.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
