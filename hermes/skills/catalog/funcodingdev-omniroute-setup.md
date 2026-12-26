---
title: "OmniRoute Skills - Free AI Gateway Setup"
description: "funcodingdev/omniroute: 1.7K combined installs across 26 listings; a free AI gateway routing 160+ providers through one OpenAI-compatible endpoint."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/funcodingdev-omniroute-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "ai gateway", "model routing", "token compression", "mcp"]
---

# OmniRoute Skills - Setup Guide

**Source:** [funcodingdev/omniroute](https://www.skills.sh/funcodingdev/omniroute) via skills.sh - 1.7K combined installs across 26 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-05-22, 18 gateway capability skills under `skills/<name>/SKILL.md` plus 8 CI/CD workflow skills under `.agents/skills/<name>/SKILL.md`, 4,256 files.
**Category:** AI gateway and model routing (one OpenAI-compatible endpoint, 160+ providers, token compression, MCP and A2A)
**Quality Tier:** 🟠 Orange. 20 of 26 sampled skills, 3 scanners each: 47 Pass, 11 Warn, 2 Fail.

funcodingdev/omniroute is a free AI gateway that exposes a single OpenAI-compatible endpoint across 160+ providers (50+ free), so Claude Code, Codex, Cursor, Cline and Copilot can use free Claude, GPT and Gemini models without writing provider boilerplate. Its skill suite splits the gateway into 18 task-scoped capability skills plus 8 CI/CD workflow skills. The headline feature is stacked RTK and Caveman token compression (15-95% savings) with smart auto-fallback, MCP and A2A servers, multimodal APIs, and Desktop and PWA clients.

The skills.sh index counts 26 listings, of which 20 are sampled for security verdicts. Five skills have no equivalent in other AI routers: mcp (37 MCP tools), a2a (5 A2A skills), routing (14 combos and strategies), compression (RTK plus Caveman) and monitoring (circuit breakers and latency percentiles).

## Installation

Install and run the gateway first:

```bash
npm install -g omniroute
omniroute
```

The dashboard opens at `http://localhost:20128` and the API at `http://localhost:20128/v1`. Connect at least one provider, create an API key from the Endpoints page, then point any OpenAI-compatible coding tool at that base URL.

`npx skills add funcodingdev/omniroute` is the skills.sh listing command; the README carries none. The repo's `skills/README.md` instead tells an agent to fetch the relevant `SKILL.md` manifest URL directly, and the per-skill manifests document setup, endpoints and error codes. A Docker install (`docker run ... diegosouzapw/omniroute:latest`) and pnpm (`pnpm install -g omniroute`) are documented as alternates.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| omniroute | 456 | Entry point and setup: one OpenAI-compatible endpoint for chat, image, TTS, STT, embeddings, web search, web fetch, MCP and A2A. |
| omniroute-routing | 63 | Create and configure routing combos with 14 strategies and Auto-combo 9-factor scoring plus fallback chains. |
| omniroute-compression | 63 | Configure RTK, Caveman and stacked token compression to save 60-90% of context tokens. |
| omniroute-cli | 59 | Entry point for the omniroute CLI: install, global flags, output formats and an index of CLI capability skills. |
| omniroute-monitoring | 57 | Monitor system health, provider circuit breakers, per-provider latency and quota usage with budget guards. |
| omniroute-web-search | 56 | Live web search proxying Tavily, Brave Search, SerpAPI and Exa with auto-fallback. |
| omniroute-tts | 55 | Text-to-speech via the /v1/audio/speech format with auto-fallback across OpenAI TTS, ElevenLabs, Azure and Google Cloud TTS. |
| omniroute-mcp | 55 | A built-in MCP server with 37 tools (chat, embeddings, memory, skills, providers, routing, audit) over SSE, stdio and HTTP. |
| omniroute-chat | 55 | Chat and code generation via /v1/chat/completions or /v1/messages with SSE streaming and auto-fallback combos. |
| omniroute-web-fetch | 54 | Fetch a URL and convert it to clean markdown, proxying Jina Reader, Firecrawl or a raw HTML strip. |
| omniroute-stt | 54 | Speech-to-text via /v1/audio/transcriptions with auto-fallback across Whisper, AssemblyAI, Deepgram and Azure STT. |
| omniroute-image | 54 | Image generation via /v1/images/generations with auto-fallback across DALL-E, Stable Diffusion, Flux and Imagen. |
| omniroute-embeddings | 54 | Vector embeddings via /v1/embeddings with auto-fallback across text-embedding-3-large, Voyage, Cohere, Gemini and Jina. |
| omniroute-a2a | 54 | An A2A JSON-RPC 2.0 server with 5 skills (smart-routing, quota-management, provider-discovery, cost-analysis, health-report). |
| omniroute-cli-providers | 53 | Manage provider connections, API keys and routing combos from the CLI: add, list, test, remove and rotate. |
| omniroute-cli-eval | 53 | Run and manage eval suites from the CLI: create suites, run benchmarks, watch results and compare model scorecards. |
| omniroute-cli-cloud | 53 | Control cloud coding agents (OpenAI Codex, Devin, Jules) from the CLI: create tasks, track status and approve plans. |
| omniroute-cli-admin | 53 | Manage the OmniRoute server lifecycle via CLI: start, stop, restart, diagnostics, backup and tunnel management. |

The remaining 8 indexed listings range from 43 to 45 installs.

## Why This Matters for Hermes Agents

Most agents default to a single paid provider. A gateway like OmniRoute gives a Hermes agent one stable OpenAI-compatible endpoint with automatic fallback across 160+ providers, so a rate limit or outage on one provider does not stall a run. The 50+ free providers matter for builders who run long agent sessions: free Claude, GPT and Gemini models behind one endpoint cut spend without code changes.

Token compression is the second lever. RTK compresses command and tool output, Caveman compresses prose, and stacked mode runs both to save 15-95% of context tokens, which extends how far a session can go before it hits the context window. The routing and monitoring skills close the loop: combos spread load and fail over automatically, while circuit breakers and p50/p95/p99 latency keep one slow provider from silently degrading every request.

For agents that need multimodal or sub-agent plumbing, the suite covers image, TTS, STT, embeddings, web search and web fetch through the same endpoint, plus an MCP server with 37 tools and an A2A server for multi-agent pipelines.

## Usage

| You say | What happens |
|---|---|
| "Route my coding agent through free models" | Loads omniroute, starts the gateway and points the IDE at the local endpoint with an auto-fallback combo. |
| "Cut my token spend on long sessions" | Loads omniroute-compression and enables stacked RTK plus Caveman mode to shrink context tokens. |
| "Search the web for current pricing" | Loads omniroute-web-search and returns live results via Tavily or Brave with auto-fallback. |
| "Transcribe this audio file" | Loads omniroute-stt and runs /v1/audio/transcriptions with fallback across Whisper, AssemblyAI and Deepgram. |
| "Benchmark two models before I pick one" | Loads omniroute-cli-eval, runs an eval suite and compares the scorecards. |
| "Add OmniRoute as an MCP server in Cursor" | Loads omniroute-mcp and exposes the 37 tools over SSE, stdio or HTTP. |

## Verification

Confirm two skill manifests exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/funcodingdev/omniroute/main/skills/omniroute/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/funcodingdev/omniroute/main/.agents/skills/review-prs/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| omniroute | Pass | Warn | Fail |
| omniroute-routing | Pass | Pass | Pass |
| omniroute-compression | Pass | Pass | Pass |
| omniroute-cli | Warn | Pass | Pass |
| omniroute-monitoring | Pass | Pass | Pass |
| omniroute-web-search | Pass | Warn | Warn |
| omniroute-tts | Pass | Warn | Pass |
| omniroute-mcp | Fail | Pass | Warn |
| omniroute-chat | Pass | Pass | Pass |
| omniroute-web-fetch | Pass | Warn | Warn |
| omniroute-stt | Pass | Pass | Pass |
| omniroute-image | Pass | Pass | Pass |
| omniroute-embeddings | Pass | Pass | Pass |
| omniroute-a2a | Pass | Pass | Pass |
| omniroute-cli-providers | Warn | Pass | Pass |
| omniroute-cli-eval | Warn | Pass | Pass |
| omniroute-cli-cloud | Pass | Pass | Pass |
| omniroute-cli-admin | Warn | Pass | Pass |
| capture-release-evidences-cx | Pass | Pass | Pass |
| deploy-vps-local-cx | Pass | Pass | Pass |

The sample covers 20 of 26 indexed listings, with 47 Pass, 11 Warn and 2 Fail across the three scanners. The two Fail cells land in omniroute (Snyk) and omniroute-mcp (Gen Agent Trust Hub). The other 6 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 1,748 combined installs across 26 indexed listings; 5 GitHub stars; MIT; last pushed 2026-05-22. Counts drift over time.
- Only 20 of the 26 indexed listings carry a sampled security verdict above; the other 6 are unreviewed here.
- The 8 lowest listings are CI/CD workflow skills under `.agents/skills/` indexed with a `-cx` suffix; the gateway capability skills live under `skills/`.
- The SKILL.md manifests reference upstream diegosouzapw/OmniRoute URLs, so this repo appears to mirror that upstream.
- Running the gateway needs Node and the npm package; the README installs the server, not the individual skills.

## Related

- [9Router Skills - AI Gateway and Model Routing Setup](/hermes/skills/catalog/decolua-9router-setup)
- [OpenRouter Agent Skills - Agent Builder](/hermes/skills/catalog/openrouter-agent-skills-setup)
- [New API Skills - AI Gateway Management Setup](/hermes/skills/catalog/quantumnous-skills-setup)
- [Kong AI Marketplace - Konnect Gateway Skills Setup](/hermes/skills/catalog/kong-ai-marketplace-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the gateway first (`npm install -g omniroute`), then fetch only the capability skill your job needs from the skills index.
- Start with the Free Stack combo on the dashboard to round-robin the free providers before adding any paid keys.
- Enable stacked RTK plus Caveman compression for long sessions so context stays within budget.
- Rely on omniroute-monitoring circuit breakers so one slow provider fails over instead of stalling the run.
- Point every IDE at the same `http://localhost:20128/v1` base URL; any string works as the local API key.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
