---
title: "Jank Killer MCP - Cross-Browser Scroll Jank Profiler"
description: "Three stdio tools that audit scroll jank in Chromium and Firefox and return a token-compressed hazard report."
category: "Developer Tools"
stars: "listing via chatmcp/mcpso issue #10068 (December 17, 2026)"
added: 2026-12-17
source: "chatmcp/mcpso issue #10068 (jank-killer, December 17, 2026 night sweep); npm registry jank-killer 0.1.2 installed in a scratch directory on 2026-12-17 and its stdio MCP server driven with initialize, tools/list, inspect_render_hazards and audit_scroll_jank against https://example.com"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, performance, scroll-jank, profiling, devtools, stdio]
last_updated: "2026-12-17"
---

# Jank Killer MCP

**A cross-browser (Chromium + Firefox/Gecko) UI and scroll jank profiler that returns a compact bottleneck report - about 400 tokens, per the README - so a coding agent can diagnose and fix rendering lag in one shot.**

```
Server type:   Local, stdio (npx -y jank-killer mcp)
Package:       jank-killer 0.1.2 (npm, MIT)
Tools:         3
Repository:    github.com/TheophillusMiller/jank-killer
Category:      Developer Tools
```

## The handshake, measured

Installed `jank-killer@0.1.2` from the npm registry on 2026-12-17 and started `jank-killer mcp` as a stdio server. `initialize` answered on protocol **2025-06-18** with serverInfo `jank-killer` version **0.1.2**. `tools/list` returned **3** tools: `audit_scroll_jank`, `inspect_render_hazards` and `compare_perf`.

## Three tools

Required parameters and the property list were read from the live `inputSchema`.

| Tool | Required | Optional | What it answers |
|---|---|---|---|
| `audit_scroll_jank` | `url` | `engines`, `viewport`, `dpr`, `scrollMode`, `durationMs`, `waitForSelector`, `executablePath` | Cross-browser scroll and frame-pacing audit: a compact Markdown report plus `structuredContent` with per-engine FPS, p50/p95/max frame times, long tasks, CLS, CDP paint and recalc counts, and ranked DOM/CSS render hazards |
| `inspect_render_hazards` | `url` | `viewport`, `dpr`, `waitForSelector`, `executablePath` | Fast DOM/CSS render hazard scan with ranked culprits and fixes: scroll hijack, fixed overlays, oversized SVGs, heavy blurs/shadows, layer explosions, uncomposited animations |
| `compare_perf` | `candidateUrl` | `baselineUrl` or `baselineMetrics`, `engines`, `viewport`, `dpr`, `scrollMode`, `durationMs`, `waitForSelector`, `executablePath` | Before/after performance diff: `fpsDelta`, `p95DeltaMs`, `maxDeltaMs`, `verdict` (`improved` / `regressed` / `neutral`) and `hazardDiff` |

## What it returned, driven

On **2026-12-17T10:07Z** from this host, against `https://example.com`:

- **`inspect_render_hazards`** returned **0 hazards** (0 critical), engine `chromium` labelled `Playwright Chromium`, viewport **1440x900**, `timestamp: "2026-12-17T10:07:04.937Z"`, and the body `No render hazards detected.`
- **`audit_scroll_jank`** with `durationMs: 600` (bidirectional scroll) returned a **[FAIL]** header with chromium at **60 FPS** (51 frames, avg **16.7 ms**, p50 **16.7 ms**, p95 **16.8 ms**, max **16.8 ms**), **18** frames over 16 ms, **0** jank frames over 50 ms, **0** long tasks, CLS **0**, CDP layout **0**, recalc-style **0**, paint **0**, script duration **1.9 ms**, and a chromium status of `critical` at that short duration. The **firefox** engine came back `error` on this host with a CDP protocol error (`Browser.setDownloadOptions`); the audit still returned the chromium table.

## What the README says it detects

1. Non-passive `wheel` / `touchmove` listeners and smooth-scroll hijackers (`lenis`, `has-scroll-smooth`) that disable Firefox/Gecko APZ async scrolling.
2. Full-viewport `position: fixed` overlays (80% coverage or more) that break WebRender picture caching.
3. Oversized inline `<svg>` elements (512px or more) with active transforms or filters.
4. Heavy `backdrop-filter` blurs and multi-pass `box-shadow` stacks on scrolling elements.
5. Persistent `will-change` layer explosions and oversized (over 1600px) rounded clipped GPU surfaces.
6. Uncomposited CSS animations mutating layout or paint properties (`top`, `left`, `width`, `height`, `background-position`), read via `document.getAnimations()`.

The README also publishes a vendor case study on one site claiming scroll FPS 61.8 to 106.8, CDP paints 4,989 to 1,415 (-72%) and hazards 6 to 0 after fixes; those figures are the vendor's, not reproduced here.

## Install

```json
{
  "mcpServers": {
    "jank-killer": {
      "command": "npx",
      "args": ["-y", "jank-killer", "mcp"]
    }
  }
}
```

The package also runs as a CLI: `npx jank-killer audit https://your-site.dev`, `hazards`, `compare` and `--json`. Browsers are discovered locally through `playwright-core` (no multi-GB postinstall downloads); Firefox/Gecko profiling needs Playwright's patched Firefox.

## Limits, measured

- **Firefox can fail while chromium answers.** On this Linux host the firefox engine errored with `Protocol error (Browser.setDownloadOptions)` during the audit; the result carried the chromium row and a firefox `error` row.
- **A 60 FPS audit can still be marked `critical`.** At the 600 ms duration the chromium row read 60 FPS with 18 frames over 16 ms and the engine status `critical`, and the report header read `[FAIL]` - thresholds are strict and duration-dependent.
- **Firefox needs Playwright's patched Firefox.** The README notes that a system Firefox binary (e.g. Zen) is not enough; run `npx playwright install firefox`.
- **Local only.** There is no hosted endpoint; the server runs as a stdio process and drives a local browser.
- **Hazard counts are 0 on a static page.** example.com returned no hazards and zero paints, so a real audit needs a page with content and animation.

## Where this earns its place

The catalog carries page-speed testers (GTmetrix MCP for Core Web Vitals, Lighthouse-adjacent tools) that grade a page's performance. Jank Killer is the first runtime scroll-jank profiler in the tree: it drives a real browser, measures frame pacing and layout/paint counts while scrolling, and returns CSS-selector-specific hazards with fixes, plus a `compare_perf` diff for before/after checks.

## Frequently asked

### Does it need a browser installed?

It uses `playwright-core` and discovers local Chrome, Edge or Brave binaries; Firefox/Gecko profiling needs Playwright's patched Firefox via `npx playwright install firefox`.

### What does `compare_perf` return?

`fpsDelta`, `p95DeltaMs`, `maxDeltaMs`, a verdict (`improved`, `regressed` or `neutral`) and a hazard diff, comparing a candidate URL against a baseline URL or a stored `baselineMetrics` object.

### How large is the output?

The README states about 400 tokens per audit (Markdown plus `structuredContent`), against 3,000-10,000 tokens for a typical Playwright trace.

### Is it a hosted server?

No. It is a local stdio server (`npx -y jank-killer mcp`) and a CLI from the same npm package.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [RN Agent Devtools MCP - React Native Debugging for Agents](/hermes/mcp/servers/external/rn-agent-devtools-mcp/)
- [MCP Server Discovery - December 17, 2026 (Night)](/hermes/mcp/sweeps/sweep-december17-2026-night)
