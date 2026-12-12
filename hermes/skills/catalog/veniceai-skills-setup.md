---
title: "Venice AI Skills - API Integration Setup"
description: "Setup guide for veniceai/skills: 3.7K combined installs across 29 listings; Venice AI skills for chat, images, video, audio, auth, and billing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/veniceai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "venice ai", "api", "generative media"]
---

# Venice AI Skills - Setup Guide

**Source:** [veniceai/skills](https://www.skills.sh/veniceai/skills) via skills.sh - 3.7K combined installs across 29 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)
**GitHub:** 187 stars, MIT license, `main` branch, last pushed 2026-12-10. Twenty-eight skills under `skills/`, one folder per surface area with a SKILL.md, plus a `template/` for authoring new skills; the repo also ships Claude Code, Codex, and Cursor plugin manifests.
**Category:** Generative AI API integration (chat, images, video, audio, embeddings)
**Quality Tier:** 🟡 Beta - no Fail cells; 8 Warn cells (all Snyk) across 10 sampled verdicts.

veniceai/skills is the canonical source for Venice AI API skills, kept in sync with the Venice OpenAPI spec. Each skill is a self-contained SKILL.md that an agent loads on demand for one surface area: chat completions, image generation and editing, video, audio transcription and speech, models, auth, billing, and error handling.

The repo is also a plugin for Cursor, Claude Code, and Codex, and ships a documented integrity-check script because some skills teach an agent to sign USDC payments and handle API keys. Reference skills cover individual endpoints; a smaller workflow tier (create-image, create-video, create-audio, youtube-thumbnail, explainer-video, product-photoshoot) chains them into finished media.

## Installation

Install the skills as a Claude Code plugin from the repo's marketplace:

```text
/plugin marketplace add veniceai/skills
/plugin install venice@venice
```

Or from a shell:

```bash
claude plugin marketplace add veniceai/skills
claude plugin install venice@venice
```

To use only the skills, clone once pinned to a release and symlink into your agent skills path:

```bash
git clone --branch v0.2.0 https://github.com/veniceai/skills.git ~/src/venice-skills
ln -s ~/src/venice-skills/skills ~/.hermes/skills/venice
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| venice-models | 213 | Discover Venice models and their capabilities, constraints, and pricing via GET /models and /models/traits to pick the right model programmatically. |
| venice-auth | 204 | Authenticate with a Bearer API key or an x402 / SIWX wallet (EVM on Base or Ed25519 on Solana), covering headers, TTL, nonce rules, and error codes. |
| venice-api-overview | 203 | Load first for any Venice integration: base URL, per-endpoint auth modes, response headers, pricing model, error shape, and versioning. |
| venice-errors | 202 | Handle Venice API errors: error body shapes, every meaningful status code, rate-limit headers, the per-key error budget, and a safe backoff strategy. |
| venice-responses | 197 | Use the Alpha POST /responses endpoint: typed output blocks, tools, reasoning controls, streaming events, and differences from /chat/completions. |
| venice-chat | 196 | Call POST /chat/completions: OpenAI-compatible shape, venice_parameters, multimodal inputs, tool calls, reasoning, streaming, and structured output. |
| venice-augment | 194 | Run augmentation endpoints: extract text from documents, scrape a URL to markdown, or search via Brave, Google, or Exa. |
| venice-audio-transcription | 184 | Transcribe audio files via POST /audio/transcriptions with supported models, containers, timestamps, language hints, and the 25 MB cap. |
| venice-video | 176 | Generate videos via the async /video/quote, /video/queue, /video/retrieve, /video/complete loop, including text-to-video and image-to-video. |
| venice-image-edit | 171 | Transform existing images: prompt-driven edits, multi-image composition, upscaling, and background removal. |
| venice-audio-speech | 170 | Generate text-to-speech via /audio/speech and /audio/voices: TTS models, voices, voice cloning, formats, and streaming. |
| venice-audio-music | 167 | Generate music via the /audio/quote, /audio/queue, /audio/retrieve, /audio/complete loop. |
| venice-image-generate | 164 | Generate images via /image/generate, /images/generations, and /image/styles. |
| venice-api-keys | 160 | Manage API keys: CRUD on /api_keys, rate limits, and Web3 key generation. |
| venice-characters | 154 | Use /characters endpoints and the venice_parameters.character_slug field for character-driven responses. |
| venice-billing | 154 | Read /billing/balance, /billing/usage-history, and /billing/usage-analytics. |
| venice-crypto-rpc | 148 | Proxy EVM, Starknet, and Solana JSON-RPC through /crypto/rpc with tiered pricing. |
| venice-embeddings | 147 | Use /embeddings: models, encoding formats, and dimensions. |
| venice-x402 | 144 | Work with /x402 endpoints: wallet credits and USDC on Base and Solana. |
| my-venice-skill | 134 | Listed on skills.sh with no directory in the current tree, so its behavior is not documented in the repository. |
| venice-text-routing | 106 | Pick a Venice text model by privacy tier, capability, context size, and cost; the routing layer above /chat/completions. |

The remaining 8 indexed listings range from 16 to 22 installs.

## Why This Matters for Hermes Agents

The Venice API is large enough that a generic agent misremembers it: auth splits across Bearer keys and x402 wallet signatures, rate limits have three header families, and the video and audio flows are async quote-then-queue loops. Each skill pins one surface to the current OpenAPI spec, so an agent that loads venice-chat or venice-auth calls the real endpoint shapes instead of a hallucinated approximation.

The maintenance story is what makes this suite trustworthy for payment-adjacent work. Skills like venice-x402, venice-api-keys, and venice-crypto-rpc teach an agent to sign USDC payments and manage keys, so the repo gates every change with an integrity-check script that fails on unexpected URL hosts, wallet addresses, or shell-piped curl. A Hermes agent inherits that caution when it works from these skills.

## Usage

| You say | What happens |
|---|---|
| "Call the Venice chat endpoint for me" | venice-chat builds the POST /chat/completions request with the right parameters. |
| "Generate an image of a mountain cabin" | venice-image-generate drives /image/generate and returns the result. |
| "Make a short video from this still" | venice-create-video chains quote, queue, poll, and save into a finished MP4. |
| "Transcribe this audio file" | venice-audio-transcription posts to /audio/transcriptions with the right model and format. |
| "How do I authenticate to Venice?" | venice-auth picks between a Bearer API key and an x402 / SIWX wallet. |
| "Handle this 429 from Venice correctly" | venice-errors applies the rate-limit header families and a safe backoff. |

## Verification

Confirm skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/veniceai/skills/main/skills/venice-chat/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Eight of the 10 sampled skills carry a Warn cell on Snyk, so review those pages before relying on the skills in production.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| venice-models | Pass | Pass | Pass |
| venice-auth | Pass | Pass | Warn |
| venice-api-overview | Pass | Pass | Warn |
| venice-errors | Pass | Pass | Warn |
| venice-responses | Pass | Pass | Pass |
| venice-chat | Pass | Pass | Warn |
| venice-augment | Pass | Pass | Warn |
| venice-audio-transcription | Pass | Pass | Warn |
| venice-video | Pass | Pass | Warn |
| venice-image-edit | Pass | Pass | Warn |

The sample covers 10 of 29 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 3,733 combined installs across 29 indexed listings; 187 GitHub stars; MIT license; last pushed 2026-12-10. Counts drift over time.
- Eight of 10 sampled verdicts carry a Warn cell on Snyk, so production use should wait on a closer review of those skills.
- my-venice-skill carries an install count but has no directory in the current tree, so its behavior is not documented in the repository.
- Some skills teach USDC payment signing and API-key handling; the repo's integrity-check script gates changes, but review those skills before use.
- The Cursor and Claude Code plugin MCP servers are pinned to package versions that require Node.js 20 or later.

## Related

- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup)
- [Pippit Skills - AI Video Generation and Social Publishing](/hermes/skills/catalog/pippit-dev-pippit-skills-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load venice-api-overview first; it maps the base URL, auth modes, headers, and error shape before any endpoint work.
- Pin to a release tag and review the changelog before upgrading, since skills are derived from a moving OpenAPI spec.
- Use a dedicated inference key with a spend limit for the plugin MCP servers.
- Run `python scripts/sync_from_swagger.py` to diff your skills against the current published spec.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
