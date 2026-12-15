---
title: "9Router Skills - AI Gateway and Model Routing Setup"
description: "Setup guide for decolua/9router: 1.7K combined installs across 9 listings; chat, image, video, TTS, STT, embeddings and web fetch skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/decolua-9router-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "ai gateway", "model routing"]
---

# 9Router Skills - AI Gateway and Model Routing Setup

**Source:** [decolua/9router](https://www.skills.sh/decolua/9router) via skills.sh - 1.7K combined installs across 9 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 33,448 stars, MIT license, `master` branch, last pushed 2026-12-13. Each skill is a single `skills/<name>/SKILL.md`; the `9router` index skill covers setup and points to eight endpoint skills (chat, web search, image, web fetch, TTS, STT, embeddings, video).

**Category:** AI gateway and model routing

**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 17 Pass, 10 Warn, 0 Fail.

decolua/9router is a self-hosted AI router that connects coding tools to 40+ providers through an OpenAI-compatible endpoint, and its nine skills expose that gateway to an agent. The `9router` index skill covers setup and points to eight endpoint skills, one per capability: chat, web search, image, web fetch, TTS, STT, embeddings, and video.

Each endpoint skill wraps a single 9Router REST route, so the agent calls a provider-agnostic endpoint and lets the router handle model selection, auto-fallback across subscription, cheap, and free tiers, and token saving. The README pitches the free and cheap routing and token savings as headline features; treat those claims as the project's own.

## Installation

The gateway itself installs as an npm package; the skills install from the repository tree.

```bash
npm install -g 9router
9router
```

The dashboard opens at http://localhost:20128, and the OpenAI-compatible API sits at http://localhost:20128/v1. Point your coding tool at that endpoint and copy the API key from the dashboard.

Manual install for the skills: clone the repository and copy the skill folders into your agent's skills directory.

```bash
git clone https://github.com/decolua/9router.git
cp -r 9router/skills/* <agent-skills-dir>/
```

Each skill is a single `skills/<name>/SKILL.md` on the `master` branch. Install the `9router` index skill alongside any endpoint skill you use, since the index skill covers setup and points to the capability skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| 9router | 275 | Index skill that covers gateway setup and points to the eight capability skills. |
| 9router-web-search | 238 | Web and X search through one endpoint spanning Tavily, Exa, Brave, Serper and more. |
| 9router-image | 214 | Image generation through OpenAI, Gemini Imagen, DALL-E, FLUX, MiniMax and more. |
| 9router-web-fetch | 197 | Fetching a URL into markdown, text or HTML via Firecrawl, Jina Reader, Tavily Extract and Exa. |
| 9router-chat | 175 | Chat and code generation in OpenAI or Anthropic format with streaming and auto-fallback. |
| 9router-tts | 164 | Text-to-speech through OpenAI, ElevenLabs, Deepgram, Edge TTS, Google TTS and more. |
| 9router-stt | 159 | Speech-to-text transcription through Whisper, Groq, Gemini, Deepgram and others. |
| 9router-embeddings | 152 | Vector embeddings for RAG and semantic search through OpenAI, Gemini, Mistral and more. |
| 9router-video | 118 | Video generation through xAI Grok Imagine with an async submit, poll and download flow. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Multimodal agents usually need a different SDK, key, and endpoint per capability. decolua/9router collapses chat, images, audio, video, search, and embeddings into one OpenAI-compatible endpoint, and its nine skills give a Hermes agent the exact call shape for each route. The endpoint skills are provider-agnostic: each wraps a single /v1 route and lets the router pick the model, with auto-fallback across subscription, cheap, and free tiers plus token saving. For operators running a self-hosted gateway, the `9router` index skill doubles as the setup doc, pointing to the capability skills and the NINEROUTER_URL configuration.

## Usage

| You say | What happens |
|---|---|
| "Ask the model a question" | The chat skill calls /v1/chat/completions or /v1/messages with streaming and auto-fallback. |
| "Generate an image of X" | The image skill calls /v1/images/generations and returns the rendered result. |
| "Transcribe this audio file" | The STT skill calls /v1/audio/transcriptions. |
| "Read this text aloud" | The TTS skill calls /v1/audio/speech. |
| "Search the web for X" | The web-search skill calls /v1/search. |
| "Fetch this URL as markdown" | The web-fetch skill calls /v1/web/fetch and returns markdown or text. |
| "Embed these documents for RAG" | The embeddings skill calls /v1/embeddings and returns vectors. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `master` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/decolua/9router/master/skills/9router/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| 9router | Pass | Warn | Warn |
| 9router-web-search | Pass | Warn | Warn |
| 9router-image | Pass | Pass | Pass |
| 9router-web-fetch | Pass | Warn | Warn |
| 9router-chat | Pass | Warn | Pass |
| 9router-tts | Pass | Pass | Pass |
| 9router-stt | Pass | Warn | Pass |
| 9router-embeddings | Pass | Warn | Pass |
| 9router-video | Pass | Warn | Pass |

The sample covers 9 of 9 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,692 combined installs across 9 indexed listings; 33,448 GitHub stars; MIT license; last pushed 2026-12-13. Counts drift over time.
- All 9 listings are sampled; seven show a Socket Warn and four show a Snyk Warn, with only 9router-image and 9router-tts clean across all three scanners.
- The endpoint skills assume a running 9Router instance at the configured endpoint; each targets a single /v1 route and does not call a provider directly.
- The README pitches the router's free and cheap provider tiers and token savings; treat those claims as the project's own and verify quotas against your own usage.
- The repository is a full gateway application (over 2,100 files); the nine skills are a small skills/ subtree within it.

## Related

- [OmniRoute Skills - 70.9K AI Gateway Suite Setup](/hermes/skills/catalog/omniroute-skills-setup)
- [OpenRouter Agent Skills - Agent Builder](/hermes/skills/catalog/openrouter-agent-skills-setup)
- [New API Skills - AI Gateway Management Setup](/hermes/skills/catalog/quantumnous-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the gateway first and confirm the dashboard loads before wiring the endpoint skills to it.
- Install the `9router` index skill alongside the endpoint skills, since it holds the setup steps and points to each capability.
- Read each endpoint skill's SKILL.md on the `master` branch before running it against your gateway.
- Keep an eye on the free and cheap tiers: their quotas and availability shift, and the router's fallback order depends on them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
