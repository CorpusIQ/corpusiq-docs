---
title: "Obscura - Headless Browser for AI Agents Setup"
description: "h4ckf0r0day/obscura: 0.5K combined installs across 1 listing; a Rust headless browser for stealth scraping, screenshots, CDP, MCP and web extraction."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/h4ckf0r0day-obscura-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "headless browser", "web scraping", "stealth", "cdp"]
---

# Obscura - Setup Guide

**Source:** [h4ckf0r0day/obscura](https://www.skills.sh/h4ckf0r0day/obscura) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 45,275 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-23, a Rust workspace with the skill at `skills/obscura/SKILL.md` alongside the engine crates, CLI, docs and tests, 605 files.
**Category:** Web scraping and headless browsing
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Obscura is a headless browser engine written in Rust for web scraping and AI agent automation. It runs JavaScript through V8, owns the DOM and rendering pipeline, and exposes a Chrome DevTools Protocol endpoint for Puppeteer and Playwright, without launching a Chromium process. The repo ships a skill at `skills/obscura/SKILL.md` that teaches an agent to operate and validate the engine across its CLI, CDP, MCP, rendering and stealth workflows.

The skill covers JavaScript page loading, stealth browsing, anti-fingerprinting, tracker blocking, screenshots and visual comparison, CDP automation, screencasting, PDF export, MCP browser interaction and web extraction. Rendering and stealth are first-class, complementary capabilities: release archives and the Docker image include rendering, and the stealth build adds a consistent browser fingerprint plus a built-in tracker-domain blocklist.

## Installation

The README carries no `npx skills add` line; `npx skills add h4ckf0r0day/obscura` is the skills.sh listing command. The engine itself installs as a standalone binary from the release archives:

```bash
curl -LO https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz
tar xzf obscura-x86_64-linux.tar.gz
./obscura fetch https://example.com --eval "document.title"
```

Prebuilt archives cover Linux (x86_64 and ARM64), macOS (Apple Silicon and Intel) and Windows, and require no Chrome or Node.js. A Docker image is also available:

```bash
export OBSCURA_CDP_TOKEN="$(openssl rand -hex 32)"
docker run -d --name obscura -p 127.0.0.1:9222:9222 -e OBSCURA_CDP_TOKEN h4ckf0r0day/obscura
```

To build from source, clone the repo and run `cargo build --release -p obscura-cli --bins --features render`; the stealth build adds BoringSSL and needs CMake, Clang and libclang-dev. The skill file itself sits at `skills/obscura/SKILL.md` in the repo.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| obscura | 490 | Operate and validate Obscura for stealth browsing, screenshots, CDP automation with Puppeteer or Playwright, MCP interaction and web extraction. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Hermes agent that needs to load JavaScript pages, capture screenshots or drive a browser against anti-bot defenses usually reaches for a full Chromium stack. Obscura gives the same capture and automation surface in a lightweight Rust engine that embeds V8, so an agent can fetch, evaluate and screenshot a page without a heavyweight browser process.

The stealth capability is the practical reason to reach for it: per-session fingerprint randomization, masked `navigator.webdriver`, native function masking and a 3,520-domain tracker blocklist make scraping jobs survive where a stock headless browser is detected. The skill tells the agent how to enable stealth at runtime and when the wreq/BoringSSL transport is required.

For builders, the CDP endpoint matters because it keeps existing tooling working: connect Puppeteer with `puppeteer-core` or Playwright with `connectOverCDP`, and the agent reuses the code it already has. The MCP server adds a browser tool surface for Claude Desktop and Cursor, so the engine plugs into agent runtimes directly.

## Usage

| You say | What happens |
|---|---|
| "Scrape this page's title" | Runs `obscura fetch <url> --eval "document.title"` and returns the evaluated value. |
| "Screenshot this page" | Runs `obscura fetch <url> --screenshot page.png` on a render-enabled build. |
| "Drive it with Playwright" | Starts `obscura serve --port 9222` and connects over CDP with playwright-core. |
| "Scrape in stealth mode" | Adds `--stealth` so anti-fingerprinting and tracker blocking apply to the fetch. |
| "Expose a browser to the agent" | Runs `obscura mcp` for stdio or `obscura mcp --http --port 8080` for HTTP. |
| "Scrape many URLs at once" | Runs `obscura scrape url1 url2 --concurrency 25 --format json` for parallel workers. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/h4ckf0r0day/obscura/main/skills/obscura/SKILL.md | head -8
```

After installing, check the binary answers `obscura --help`, then run a single fetch against a public page to confirm the engine works before pointing it at real targets.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| obscura | Pass | Pass | Warn |

The single sampled skill carries Pass on the Gen Agent Trust Hub and Socket scanners and a Warn on Snyk. Review the Snyk finding before relying on the skill in production; the engine itself blocks fetches to private and internal IPs by default (SSRF protection) unless you explicitly pass `--allow-private-network`.

## Limitations

- Snapshot data, verified 2026-12-27: 490 combined installs across 1 indexed listing; 45,275 GitHub stars; Apache-2.0; last pushed 2026-12-23. Counts drift over time.
- Obscura is not a bundled Chrome build: long-tail CSS, some Web APIs, native media, GPU and compositor effects, and platform font rasterization can differ from Chromium.
- The stealth build requires the render,stealth feature set and the wreq/BoringSSL transport; building it needs CMake, Clang and libclang-dev.
- Local dev servers need `--allow-private-network` (or `OBSCURA_ALLOW_PRIVATE_NETWORK=1`), since private IPs are blocked by default.
- Only one skill is indexed and sampled; the single-verdict security picture is thinner than a multi-skill suite.

## Related

- [Lightpanda Agent Skill - Headless Browser for Agents](/hermes/skills/catalog/lightpanda-agent-skill-setup)
- [Crawl4AI Skill - Web Crawling and Scraping Setup](/hermes/skills/catalog/lancelin111-crawl4ai-skill-setup)
- [Scrapfly Skills - Web Scraping Suite Setup](/hermes/skills/catalog/scrapfly-skills-setup)
- [Scrapling - Web Scraping Framework Skill](/hermes/skills/catalog/scrapling-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `--dump original` for images, JSON and other non-HTML resources; it bypasses the JS and DOM layer.
- Raise `OBSCURA_SCRIPT_DEADLINE_MS` for heavy single-page apps that need more time to boot before firing data requests.
- Pair a render-enabled build with `--stealth` for the full fingerprint and tracker protection on scrape jobs.
- Start with a deterministic fixture before testing real sites, and treat pixel diffs as a regression tripwire rather than a verdict.
- Keep the CDP token in an environment variable and publish the server to loopback only, never to every interface.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
