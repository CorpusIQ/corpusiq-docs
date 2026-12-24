---
title: "Vela Skills - Financial Charting Skills Setup"
description: "luxalgo/vela: 1.6K combined installs across 9 listings; agent skills for building and extending financial charts with the Vela engine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/luxalgo-vela-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "financial charts", "trading", "typescript", "webgl"]
---

# Vela Skills - Setup Guide

**Source:** [luxalgo/vela](https://www.skills.sh/luxalgo/vela) via skills.sh - 1.6K combined installs across 9 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 1,796 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-23, six skills under `skills/<name>/SKILL.md` and three UI-kit skills under `packages/vela-ui/skills/<name>/SKILL.md`, 955 files.
**Category:** Financial charting and trading UI for the web (chart building, data providers, indicators, drawing tools, plugins and theming).
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 26 Pass, 1 Warn, 0 Fail.

luxalgo/vela is the open-source core of Vela by LuxAlgo, a fast, extensible financial charting library for the web. It ships a headless chart driven entirely from code, a native WebGL2 renderer with a canvas2d fallback, a batteries-included workspace, and a public plugin SDK, plus nine agent skills that teach an agent how to build, extend and theme charts.

The nine skills cover the full surface: building charts and workspaces, wiring data providers, adding indicators, using drawing tools, extending with the plugin SDK, upgrading between versions, and the three vela-ui skills for using, theming and writing components.

## Installation

Install the library itself:

```bash
npm install @luxalgo/vela
```

To hand the skills to an agent, use the listing and then link the ones shipped in node_modules:

```bash
npx skills add LuxAlgo/Vela
npx skills experimental_sync
```

The Pine Script addon is `@luxalgo/vela-pinets`, licensed separately under AGPL-3.0.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| building-vela-charts | 178 | Build financial charts with Vela, from a bare chart to a multi-chart VelaWorkspace grid. |
| using-vela-drawing-tools | 177 | Configure and drive Vela's drawing tools: trend lines, Fibonacci, patterns and annotations. |
| using-vela-data-providers | 177 | Feed Vela charts with market data from Binance, Coinbase, Hyperliquid or your own provider. |
| adding-vela-indicators | 177 | Add indicators: 70+ built-in studies, Pine Script via vela-pinets, or custom TypeScript. |
| extending-vela-with-plugins | 176 | Extend Vela through the plugin SDK: buttons, panels, overlays, chart types and drawing tools. |
| upgrading-vela | 175 | Upgrade a project from Vela 0.9 to 0.10 and fix the breaking changes. |
| theming-vela-ui | 165 | Theme Vela charts and vela-ui components with createTheme, tokens and CSS restyles. |
| using-vela-ui-components | 164 | Build interface pieces with the vela-ui component kit: menus, dialogs, forms and charts. |
| writing-vela-ui-components | 163 | Write new vela-ui components with the authoring helpers, or customize a kit component. |

All 9 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Building a financial chart from scratch means re-solving data feeds, indicator math, drawing interactions and a renderer, which is a large surface for an agent to get subtly wrong. These skills encode Vela's own patterns, so a Hermes agent can add a chart, wire live data and register custom tools against a proven API instead of improvising.

The headless, port-based design matters for agents too: data providers, scripting engines and renderers all plug in behind public ports and can be swapped without touching the rest, which maps onto how an agent should structure generated code. The plugin SDK lets an agent add a feature through a registration call rather than forking the library or reaching into the DOM.

## Usage

| You say | What happens |
|---|---|
| "Add a candlestick chart to my web app" | building-vela-charts sets up a bare Vela chart or a VelaWorkspace grid. |
| "Wire live Binance data into the chart" | using-vela-data-providers registers a provider and routes symbols. |
| "Add RSI and MACD indicators" | adding-vela-indicators adds built-in studies or a Pine Script engine. |
| "Give users drawing tools" | using-vela-drawing-tools configures the toolbar and chart.drawings. |
| "Add a custom menu action" | extending-vela-with-plugins registers it through the plugin SDK. |
| "Make the chart match our brand" | theming-vela-ui applies createTheme tokens and restyles. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/LuxAlgo/Vela/main/skills/building-vela-charts/SKILL.md | head -10
curl -fsSL https://raw.githubusercontent.com/LuxAlgo/Vela/main/packages/vela-ui/skills/theming-vela-ui/SKILL.md | head -10
```

After installing, confirm the skills appear under `.claude/skills/` or `.agents/skills/`, and check the library loads with `npm install @luxalgo/vela`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| building-vela-charts | Pass | Pass | Pass |
| using-vela-drawing-tools | Pass | Pass | Pass |
| using-vela-data-providers | Pass | Pass | Warn |
| adding-vela-indicators | Pass | Pass | Pass |
| extending-vela-with-plugins | Pass | Pass | Pass |
| upgrading-vela | Pass | Pass | Pass |
| theming-vela-ui | Pass | Pass | Pass |
| using-vela-ui-components | Pass | Pass | Pass |
| writing-vela-ui-components | Pass | Pass | Pass |

The sample covers all 9 indexed listings: 26 Pass and 1 Warn across the three scanners. One skill carries a Snyk Warn (using-vela-data-providers), so read its skills.sh security page before relying on it. Note the Pine Script addon is AGPL-3.0 and licensed separately from Vela's Apache-2.0.

## Limitations

- Snapshot data, verified 2026-12-24: 1,552 combined installs across 9 indexed listings; 1,796 GitHub stars; Apache-2.0; last pushed 2026-12-23. Counts drift over time.
- The Pine Script addon (@luxalgo/vela-pinets) is AGPL-3.0 and licensed separately from Vela itself.
- Vela ships no scripting engine by default, so Pine or custom scripts need a separate addon or a custom ScriptingEngine port.
- Every chart renders a Vela attribution watermark by default; removing it requires equivalent visible attribution elsewhere.
- One skill carries a Snyk Warn verdict, so review it before production use.

## Related

- [AI Design Components - Full-Stack Skill Suite Setup](/hermes/skills/catalog/ai-design-components-setup)
- [GTM Co-Founder - Go-to-Market Skills Setup](/hermes/skills/catalog/aidevgtm-gtm-cofounder-setup)
- [OpenAkita Skills - Multi-Agent AI Assistant Setup](/hermes/skills/catalog/openakita-openakita-setup)
- [Droid Tings - Agent Skills and Droids Setup Guide](/hermes/skills/catalog/ovachiever-droid-tings-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the workspace for a full chart app in one call, and the headless core when you want full control.
- Register a data provider per venue; providers, symbols and routing all live behind one public port.
- Prefer the plugin SDK over forking Vela or reaching into its DOM.
- Remember the Pine addon is AGPL-3.0, so check your license obligations before shipping it.
- Keep the attribution watermark visible or provide equivalent attribution on the same page.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
