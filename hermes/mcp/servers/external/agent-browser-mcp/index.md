---
title: "Agent Browser MCP Server - CorpusIQ Docs"
description: "Setup and usage guide for Agent Browser MCP Server. Part of the Hermes resource directory. URL: https://github.com/codeChap/mcp-server-agent-browser."
last_updated: 2026-12-27
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/agent-browser-mcp/"
robots: "index,follow"
tags: ["mcp server", "model context protocol", "hermes mcp"]

---

# Agent Browser MCP Server

**URL:** https://github.com/codeChap/mcp-server-agent-browser
**Base:** https://github.com/vercel-labs/agent-browser
**Category:** Browser Automation
**Priority:** LOW

## What It Does for Operators

MCP server wrapping Vercel's agent-browser CLI. It gives any MCP client a real Chromium browser - navigate pages, click elements by selector or `@ref` from a snapshot, fill forms, read the accessibility tree, take screenshots - for web scraping and automation that requires JavaScript rendering.

## Installation

Rust stdio server. Requires the agent-browser CLI first:

```bash
cargo install agent-browser
agent-browser install

# Build the server
cargo build --release
# Binary: target/release/mcp-server-agent-browser
```

The CLI also installs from npm (`npm install -g agent-browser`, then `agent-browser install`) or Homebrew (`brew install agent-browser`). Point the MCP client at the binary:

```json
{
  "mcpServers": {
    "agent-browser": {
      "command": "/path/to/mcp-server-agent-browser"
    }
  }
}
```

Optional config at `~/.config/mcp-server-agent-browser/config.toml` (headed, persist, namespace, command_timeout_secs, idle_timeout, download_dir, allowed_domains, agent-browser path).

## Key Tools

44 `browser_*` tools. The typical loop:

| Tool | Description |
|------|-------------|
| `browser_navigate` | Navigate to a URL (plus `browser_go_back`, `browser_go_forward`, `browser_reload`) |
| `browser_snapshot` | Accessibility-tree snapshot with `@refs` (`-i` for interactive only) |
| `browser_click` / `browser_fill` | Click elements and fill text inputs by selector or `@ref` |
| `browser_get_text` | Element or page text, with an optional regex pattern and context lines |
| `browser_screenshot` / `browser_pdf` | Capture page screenshots and PDFs |
| `browser_evaluate` | Execute JavaScript in the page |
| `browser_wait` | Wait for load, URL, text or a selector |
| `browser_doctor` | Check the CLI, config, display and daemon state without launching Chrome |

The remaining tools cover typing and key presses, hover, scroll, select and check, upload and download, cookies and sessions, console/network reads, and `browser_close`.

## Operator Use Cases

1. **Web scraping** - extract data from JavaScript-heavy sites
2. **Competitive monitoring** - screenshot and analyze competitor pages
3. **Form automation** - fill and submit web forms
4. **Visual testing** - automated screenshot comparison

## CorpusIQ Angle

Overlaps with Playwright-based browser automation. The Vercel agent-browser is lighter weight and cloud-native. For operators already in the Vercel ecosystem, this is a natural fit.

## Limitations

- Requires the agent-browser CLI (Chromium via Playwright); no web search inside the wrapper
- Beta status per the project README
- Headed mode is ignored while a headless daemon is already running; run `browser_close` first
- Writes (screenshot, PDF, download) must target a relative path, `/tmp`, or the configured download directory

---
**Discovered:** July 24, 2026 via mcpservers.org /all page
**Repo:** codeChap/mcp-server-agent-browser (wraps vercel-labs/agent-browser)
