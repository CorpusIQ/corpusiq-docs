---
title: "AIVoiceDB MCP - ElevenLabs Voice Casting and Dec 31 Cutoff"
description: "Keyless MCP server for ElevenLabs voice casting: match voice IDs by use case, measure WPM pacing and flag the 19 Default voices retiring Dec 31."
category: "Media / Voice AI"
stars: "0 (remote Streamable HTTP, keyless; seven tools, all seven driven)"
added: 2026-12-23
source: "chatmcp/mcpso issue #10530 (AIVoiceDB, December 23, 2026 night sweep); https://aivoicedb.com/mcp driven 2026-12-23 over a keyless 2025-03-26 initialize, tools/list (seven tools) and nine tools/call requests; aivoicedb.com and ElevenLabs' Default voices help page read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, voice, elevenlabs, tts, casting, migration, keyless, remote]
last_updated: "2026-12-23"
---

# AIVoiceDB MCP

**Ask an assistant which ElevenLabs voice to use and it names one it cannot measure; ask it which of your voice IDs stop working on December 31 and it will guess. This server keeps a 17-voice auditioned catalog with measured speaking rates, a casting matcher, and a scanner for the 19 Default voice IDs ElevenLabs retires on December 31, 2026.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://aivoicedb.com/mcp
Server:        aivoicedb, version 1.2.0
Protocol:      2025-03-26
Auth:          none (no key, no account, no OAuth)
Tools:         7
Website:       https://aivoicedb.com
Registry:      io.github.aivoicedb/aivoicedb 1.2.0 isLatest (1.0.0 Dec 4, 1.1.0 Dec 13, 1.2.0 Dec 16)
Listed on:     the mcp.so submission queue as #10530
Disclosure:    the server states it creates and promotes some catalog voices and may earn rewards when they are used
```

## The handshake, measured

`initialize` answered **200** with no credential and no `WWW-Authenticate` header, on protocol **2025-03-26**, as **aivoicedb** version **1.2.0**, with tools and resources capabilities. The instructions string carries its own disclosure: independent resource, not affiliated with ElevenLabs; creates and promotes some catalog voices and may earn rewards when they are used; read-only casting and migration.

## The seven tools

| Tool | Required | What it returns |
|---|---|---|
| `browse_voices` | none | The 17-voice catalog, filterable by category, quality tier and sort order: slug, voice ID, measured WPM, quality tier, accent, gender, library adds, annual characters, best-for and skip-for |
| `match_voices` | `use_case` | Ranked voice IDs for a casting brief with optional tone, gender, accent, quality and WPM bounds, plus an audition URL |
| `get_voice` | `slug_or_id` | One voice: casting specs, measured WPM, tradeoffs, recommended settings and a Python snippet |
| `check_deprecated_voice_ids` | `text` | Scans pasted IDs or snippets for the Default voice IDs retiring December 31, 2026, with severity, official replacement and upgrade candidates |
| `get_dec31_replacement` | `name_or_id` | A retiring Default voice's official replacement by name or ID, with curated upgrade options |
| `plan_voice_integration` | `platform` | A configuration plan for Vapi, Retell or n8n: candidate voices with model and voice ID config and a patch recipe |
| `estimate_script_duration` | none | Spoken duration and ElevenLabs character count for a script across the 17 voices at measured WPM, ranked against a target length |

## Driven: all seven, keyless

- `browse_voices` returned **17** voices. First: **Tim Hook** (`apOzcbHULxCnvWfHPd41`), **215 WPM**, HQ, **4,482** library adds, **19,505,835** annual characters. With `category: "agents"` it returned **4** voices, grouped by use case.
- `match_voices` for "Vapi support agent for a dental clinic" returned **3** voices: Joseph (177 WPM), Marcus (206 WPM) and Logan, plus an audition URL. `get_voice` **marcus** gave voice ID `egdQA558M1sKeWXK6DIf`, 206 WPM, **5,153** adds, **18,616,091** characters a year, and recommended settings: `eleven_v4`, stability 0.5, similarityBoost 0.78, style 0.25, speed 1, with a Python snippet.
- `check_deprecated_voice_ids` on a string containing `JBFqnCBsd6RMkjVDRZzb` and `TX3b3Tq2bS0lSLlNYYjQ` returned **1** hit: **George**, severity `critical_dec31`, cutoff 2026-12-31, official replacement **Eldrin - Crisp British Baritone** (`6WwXjDDEMyNmFG95zycZ`), with upgrades Colby, Jake and Seth. The second ID was not matched.
- `get_dec31_replacement` **Brian** returned old ID `nPczCjzI2devNBz1zQrb`, official replacement **Sawyer - Midnight Storyteller** (`8dEUmyPMdDdK91vboYih`), and the note that Voice Library API use needs a paid ElevenLabs plan.
- `get_dec31_replacement` **Adam** returned status `default_unlisted`: ElevenLabs still returns Adam as a Default voice and says all Default voices expire December 31, 2026, but its replacement table does not list Adam; the suggested alternative is flagged `unconfirmed_third_party_id: true`.
- `estimate_script_duration` on a **15-word** script gave **80** characters: Summer (125 WPM) at **7 seconds**, Don (161 WPM) and Revenant (160 WPM) at **6 seconds**, each with its delta from a 30-second target.
- `plan_voice_integration` for `vapi` on "calm customer support" returned `status: audition_options` with Joseph's config (`11labs`, `eleven_flash_v2_5`, `8fcyCHOzlKDlxh1InJSf`), a local-patch recipe and the guard that no synthesis or availability check was performed.

## Cross-check against ElevenLabs

ElevenLabs' own help page, read the same day, says: "All our Default voices will expire on December 31, 2026, and they will no longer be accessible after this date." Its replacement table carries **19** rows and matches the server's mapping for the rows checked: **George** to **Eldrin - Crisp British Baritone** (`6WwXjDDEMyNmFG95zycZ`) and **Brian** to **Sawyer - Midnight Storyteller** (`8dEUmyPMdDdK91vboYih`). There is no **Adam** row on that table, which is what the server's `default_unlisted` status reports.

## Recorded caveats

- **The directory is commercial.** The server's own disclosure says AIVoiceDB creates and promotes some catalog voices and may earn rewards when they are used. The catalog is 17 hand-auditioned voices, not the ElevenLabs library.
- **No audio previews on the rows checked.** `preview_audio_url` was `null` on every voice returned; the share URL opens the voice on ElevenLabs.
- **The catalog's own last-verified date is 2026-12-07**, and the replacement mapping says it was checked 2026-12-16. Both dates are inside the server's responses.
- **A second public ID was ignored without a message.** The scan matched George and said nothing about the other ID it was given.

## Where this earns its place

First guide in the tree for **ElevenLabs voice casting and the December 31 Default voice cutoff**. The catalog index returns no match for `elevenlabs` beyond a shelf mention. With the cutoff eight days out, the useful questions are concrete: which of my configured voice IDs stop working, what replaces each, and how long a script runs in the voice I pick.

## Limits

- **One vendor's voice library, 17 voices.** Not a full ElevenLabs catalog, and not other TTS providers.
- **No synthesis.** Nothing here generates audio or confirms a voice is available on your account; the server says so itself.
- **Voice Library API use needs a paid ElevenLabs plan**, per the server and ElevenLabs' help page.
- **Second-hand policy.** The December 31, 2026 date and the replacement table are ElevenLabs policy; the server mirrors them.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and all seven tools answered keyless over Streamable HTTP.

### Which voice IDs stop working on December 31, 2026?

ElevenLabs' 19 Default voices with a listed Infinity replacement, plus Default voices with no listed replacement such as Adam and Bella. Paste your IDs or config snippet into `check_deprecated_voice_ids`; `get_dec31_replacement` maps each retiring name to its replacement.

### What does `estimate_script_duration` measure?

It divides the script into a spoken duration at each voice's measured words per minute (125 to 215 across the catalog) and counts ElevenLabs characters for the same text.

### Does it generate audio?

No. Read-only planning, casting and migration; the share links open the voice on ElevenLabs.

## Related guides

- [VoiceLabs MCP - TTS, Voice Cloning and Transcription](/hermes/mcp/servers/external/voicelabs-mcp/)
