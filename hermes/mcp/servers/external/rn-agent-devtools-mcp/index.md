---
title: "RN Agent Devtools MCP - React Native Debugging for Agents"
description: "Nine stdio tools that inspect a running React Native WebView, compare iOS and Android screens and shrink build logs."
category: "Developer Tools"
stars: "listing via chatmcp/mcpso issue #10061 (December 17, 2026)"
added: 2026-12-17
source: "chatmcp/mcpso issue #10061 (rn-agent-devtools, December 17, 2026 night sweep); npm registry rn-agent-devtools 0.1.2 installed in a scratch directory on 2026-12-17 and its stdio MCP server driven with initialize and tools/list (9 tools)"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, react-native, debugging, mobile, devtools, stdio]
last_updated: "2026-12-17"
---

# RN Agent Devtools MCP

**React Native debugging for coding agents: look inside the WebView of a running app, compare the iOS and Android screens, and shrink native build logs to the errors. One npm package ships it as a CLI, a Claude Code skill and a stdio MCP server.**

```
Server type:   Local, stdio (rn-agent-devtools mcp)
Package:       rn-agent-devtools 0.1.2 (npm, MIT), Node 20+
Tools:         9
Repository:    github.com/lumpen-mya/rn-agent-devtools
Category:      Developer Tools
```

## The handshake, measured

Installed `rn-agent-devtools@0.1.2` from the npm registry on 2026-12-17 and started `rn-agent-devtools mcp` as a stdio server. `initialize` answered on protocol **2025-06-18** with serverInfo `rn-agent-devtools` version **0.1.0** (the package version is 0.1.2 - the serverInfo string trails it). `tools/list` returned **9** tools.

A `webview_targets` call on this Linux host returned `isError: true` with the body `adb not found. Install Android platform-tools and put adb on PATH.` - a clean refusal, not a crash: the Android WebView tools require `adb`.

## Nine tools

Required parameters were read from the live `inputSchema`; optional ones from the same schemas.

| Tool | Required | What it answers |
|---|---|---|
| `webview_targets` | none (`serial` optional) | Lists Android apps with a debuggable WebView and their pages (`*` = visible) |
| `webview_eval` | `expression` | Evaluates a JS expression inside the WebView page and returns the JSON value; promises are awaited |
| `webview_console` | none (`waitMs`, `level`, `app`, `page` optional) | Console messages and uncaught exceptions from the WebView page (stored ones plus those logged during `waitMs`) |
| `webview_dom` | none (`selector`, `boxes`, `maxChars` optional) | Compact outline of the visible DOM: headings, links, buttons, inputs, fixed/sticky elements and text |
| `webview_insets` | none | Safe-area diagnostics: `env(safe-area-inset-*)` as the WebView sees it, injected CSS variables, viewport and color-scheme state |
| `webview_screenshot` | `path` | Screenshots the WebView page to a PNG file and returns its path |
| `screen_capture` | `platform`, `path` | Screenshots the whole device screen (Android via adb, or a booted iOS simulator) |
| `screen_compare` | `a`, `b` (`outPath`, `width`, `threshold` optional) | Compares two screenshots at a common width: diff percent and the vertical bands that differ; optionally writes an a / b / diff side by side |
| `build_summarize` | `path` | Summarises a Gradle / xcodebuild / CocoaPods / Metro log into failing tasks and errors with `file:line` |

## What the README says it covers

- **WebView interiors.** The README's stated difference from other React Native agent tools: those see the React Native JS runtime only, not what runs inside `react-native-webview`.
- **How the WebView attach works:** every Android WebView with debugging enabled listens on an abstract socket `webview_devtools_remote_<pid>`; the tool finds it, `adb forward`s it to a free port, speaks the Chrome DevTools Protocol and removes the forward afterwards. Frozen background apps are detected and brought to the foreground; unauthorized devices are skipped with a hint.
- **Screen compare** returns a diff percent and the vertical bands ("y 0-6%: status bar or safe area"), not a wall of pixels: the README's example compares iOS and Android at 540x1170 and reports 8.4% of pixels differing, mostly the top and bottom bands.
- **Build logs:** `build run -- ./gradlew assembleDebug` (or `build summarize [file|-]` for an existing log) returns the failed task and `kotlin` errors as `file:line` entries; `--json` gives structured output.
- **Three entry points, one package:** the CLI, a Claude Code skill (`rn-agent-devtools install-skill`, or `npx skills add lumpen-mya/rn-agent-devtools`) and the stdio MCP server.

## Install

```bash
npm i -g rn-agent-devtools
rn-agent-devtools install-skill
claude mcp add rn-agent-devtools -- rn-agent-devtools mcp
```

Requires Node 20+; WebView and Android commands need `adb`; iOS screen capture needs macOS with Xcode.

## Limits, measured

- **Needs a device and adb.** On a host without `adb` the WebView tools return `isError: true` with `adb not found. Install Android platform-tools and put adb on PATH.`
- **iOS WebView support is on the roadmap.** The README lists iOS simulator WebView (WebKit Inspector protocol) as future work; iOS `screen_capture` uses `xcrun simctl io booted screenshot` and is implemented but not verified on macOS.
- **serverInfo says 0.1.0 while the npm package is 0.1.2** - quote the package version when pinning.
- **Local only.** There is no hosted endpoint; the server runs as a stdio process on the machine that has the device attached.
- **No WebView data without a debuggable WebView.** The tool attaches to Android WebViews that have debugging enabled; it does not instrument the app.

## Where this earns its place

The catalog carries Chrome DevTools MCP (control and inspect a live Chrome browser), Next.js DevTools MCP (Vercel) and a runtime error tracker that mentions React Native. None of them reaches inside a `react-native-webview` on an Android device or collapses Gradle and xcodebuild logs to `file:line` errors. This is the catalog's first React Native app-debugging surface, and it ships as a stdio server, a CLI and an agent skill from one MIT npm package.

## Frequently asked

### Does it need an Android device?

For the WebView tools, yes: they talk to a debuggable Android WebView through `adb` (the host needs Android platform-tools on PATH). Without `adb` the call answers `isError` with that instruction. `build_summarize` and `screen_compare` work on log and image files without a device.

### Is there a hosted endpoint?

No. It is a local stdio MCP server: `rn-agent-devtools mcp`.

### What does `screen_compare` return?

A diff percent plus the vertical bands that differ (for example the status bar or safe-area band), and optionally an a / b / diff PNG.

### Which build systems are recognised?

Gradle, Kotlin/Java, CMake, xcodebuild, CocoaPods and Metro, per the README.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 17, 2026 (Night)](/hermes/mcp/sweeps/sweep-december17-2026-night)
