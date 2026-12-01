---
title: "Deepgram Skills - Speech and Voice Agent Suite"
description: "deepgram/skills: 2.4K combined installs. Agent skills for Deepgram speech-to-text, text-to-speech, voice agents and audio intelligence."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/deepgram-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "speech-to-text", "text-to-speech", "voice agents"]
---

# Deepgram Skills - Setup Guide

**Source:** [deepgram/skills](https://www.skills.sh/deepgram/skills) via skills.sh - 2.4K combined installs across 13 indexed listings; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [deepgram/skills](https://github.com/deepgram/skills), 28 stars, no license file, branch main, last pushed 2026-11-05, not archived. Skills live in skills/<name>/SKILL.md at the repo root, with the api and self-hosted skills adding references/ directories.

**Category:** Voice AI Development - speech-to-text, text-to-speech, voice agents and audio intelligence

**Quality Tier:** 🟡 all thirteen sampled listings pass Socket, twelve pass Gen Agent Trust Hub, and eleven pass Snyk; setup-mcp fails Gen Agent Trust Hub while examples and voice-agent warn on Snyk.

Deepgram's official skills teach an AI coding tool how to build with the Deepgram platform: transcription, speech synthesis, real-time voice agents, audio and text intelligence, and self-hosted deployments. The suite is agent-agnostic plain markdown, some hand-written and some generated from Deepgram's OpenAPI and AsyncAPI specs.

The thirteen indexed listings span the product contracts. The speech-to-text and text-to-speech entry points each resolve a model family (Nova vs Flux STT, Aura vs Flux TTS), get a first request working, then route to the api, docs, recipes, starters and examples skills for the full reference rather than duplicating it.

## Installation

```bash
npx skills add deepgram/skills --skill speech-to-text
npx skills add deepgram/skills --skill text-to-speech
npx skills add deepgram/skills --skill voice-agent
```

Or install every skill in the repository:

```bash
npx skills add deepgram/skills
```

The installer detects the agents on your machine. To target agents explicitly, pass -a with the agent name (claude-code, codex, cursor):

```bash
npx skills add deepgram/skills -a codex -a cursor --skill api
```

Claude Code can also register the repository as a plugin marketplace:

```
/plugin marketplace add deepgram/skills
/plugin install deepgram@deepgram-agent-skills
```

That installs the skills as slash commands (/deepgram:speech-to-text, /deepgram:voice-agent and so on). The same marketplace serves SDK-specific plugins such as deepgram-python-sdk.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| docs | 441 | Finding the right Deepgram documentation for any task |
| starters | 384 | Cloning a ready-to-run demo app in your language and framework |
| setup-mcp | 380 | Setting up a Deepgram MCP server for your AI coding tool |
| recipes | 354 | Minimal runnable snippets for one feature and one language |
| examples | 348 | Third-party integration examples for Twilio, LiveKit, LangChain and more |
| speech-to-text | 93 | Transcribing audio with Nova or Flux STT |
| text-to-speech | 77 | Turning text into spoken audio with Aura or Flux TTS |
| voice-agent | 64 | Building a real-time voice agent over the Voice Agent API WebSocket |
| audio-intelligence | 58 | Analyzing audio for sentiment, topics, intents and entities |
| text-intelligence | 56 | Analyzing existing text with the Read API |
| cli | 56 | Driving Deepgram from the terminal with deepctl |
| self-hosted | 55 | Running Deepgram on infrastructure you control |
| browser-agent | 54 | Running a Deepgram voice agent in the browser with the Browser Agent SDK |

No indexed listings fall below the 50-install threshold; all 13 appear above.

## Why This Matters for Hermes Agents

The Deepgram suite is a reference for how a vendor can teach a general agent its whole product surface through small, composable skills. Each skill owns one decision: speech-to-text picks Nova or Flux STT and gets a first request working, then routes to the api, docs and recipes skills instead of duplicating them. The voice-agent skill condenses a WebSocket contract, barge-in and function calling into one focused document, and the browser-agent skill separates four SDK packages by layer so an agent can pick the right one. For a Hermes agent builder, the routing pattern is the lesson: thin entry points that resolve a model or endpoint choice and defer reference detail to dedicated skills, rather than one monolithic reference.

## Usage

| You say | What happens |
|---|---|
| "transcribe this file" | speech-to-text picks Nova or Flux STT and gets a first request working |
| "turn this into a voice" | text-to-speech picks Aura or Flux TTS for a correct first request |
| "build a voice agent" | voice-agent walks the Voice Agent API WebSocket, barge-in and function calling |
| "analyze what was said" | audio-intelligence layers summarize, sentiment, topics and intents on /v1/listen |
| "run a voice agent in the browser" | browser-agent picks among four Browser Agent SDK packages |
| "set up the MCP server" | setup-mcp offers the CLI proxy, the standalone package or the hosted docs MCP |

## Verification

After install, confirm the skill directories landed in your agent's skills directory (Codex writes each skill to .agents/skills/<skill>/):

```bash
ls .agents/skills/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/deepgram/skills/main/skills/speech-to-text/SKILL.md
```

The repo is plain markdown: each skill is a folder under skills/ with a SKILL.md, and the api and self-hosted skills add a references/ directory of supporting docs.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| docs | Pass | Pass | Pass |
| starters | Pass | Pass | Pass |
| setup-mcp | Fail | Pass | Pass |
| recipes | Pass | Pass | Pass |
| examples | Pass | Pass | Warn |
| speech-to-text | Pass | Pass | Pass |
| text-to-speech | Pass | Pass | Pass |
| voice-agent | Pass | Pass | Warn |
| audio-intelligence | Pass | Pass | Pass |
| text-intelligence | Pass | Pass | Pass |
| cli | Pass | Pass | Pass |
| self-hosted | Pass | Pass | Pass |
| browser-agent | Pass | Pass | Pass |

Across the thirteen sampled skills the three scanners returned 36 Pass, 2 Warn and 1 Fail.

## Limitations

- Snapshot data, verified 2026-11-30: 2,420 combined installs across 13 indexed listings; 28 GitHub stars; no license file; last pushed 2026-11-05. Counts drift over time.
- The api skill (the full API reference generated from Deepgram's OpenAPI and AsyncAPI specs) lives in the tree at skills/api/SKILL.md but carries no indexed listing or install count on skills.sh.
- Install counts are skills.sh metrics and may not reflect actual repository usage.
- Security verdicts are a point-in-time sample of thirteen skills; re-check before production use. setup-mcp carries a Gen Agent Trust Hub Fail.
- The repository has no license file, so treat it as source-available rather than permissively licensed.

## Related

- [Vapi Skills - Voice AI Agent Building Setup](/hermes/skills/catalog/vapi-skills-setup)
- [LiveKit Agent Skills - Voice Agent Lifecycle](/hermes/skills/catalog/livekit-agent-skills-setup)
- [Noiz AI Skills - Voice and Speech for Agents](/hermes/skills/catalog/noizai-skills-setup)
- [elevenlabs Skills](/hermes/skills/catalog/elevenlabs)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the entry-point skills first (speech-to-text, text-to-speech, voice-agent), then add docs and api for reference depth.
- The skills route to each other, so install the full set rather than one skill in isolation.
- SDK-specific skills (Python, JavaScript, Go, Rust, Java, .NET) live in separate deepgram/*-sdk repositories, not this one.
- The setup-mcp skill covers every MCP path, including the credential-free hosted docs server.
- Keep the Deepgram API key in the environment (DEEPGRAM_API_KEY); the browser-agent skill covers keeping it out of client-side code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
