---
title: "Eos Programmer MCP - Stage Lighting Console Control"
description: "Natural-language programming for ETC Eos stage lighting consoles over OSC, with AI cues held in a sandbox list until you promote them."
category: "Hardware / Stage Lighting"
stars: "1 (GitHub 2026-12-22; MIT, version 0.1.2, Python 3.12+)"
added: 2026-12-22
source: "chatmcp/mcpso issue #10487 (Eos Programmer, December 22, 2026 midday supplement); https://github.com/hufcat05/eos-programmer cloned at 0.1.2 and the stdio server driven the same day over 2025-06-18 initialize, tools/list (51 tools), prompts/list (2) and resources/list (11), a USITT ASCII show fixture loaded, and a sandbox scene recorded against the repository's own OSC test double; README and CHANGELOG read 2026-12-22"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday-supplement, stage-lighting, theater, etc-eos, osc, hardware, stdio]
last_updated: "2026-12-22"
---

# Eos Programmer MCP

**A theater with an ETC Eos console and nobody to program it is the venue this server is written for. It speaks OSC to the console over TCP, builds a typed show model from the live desk, a USITT ASCII export and a venue area map, turns a plain-language request into Eos command-line syntax, and records the result into a sandbox cue list that reaches the show only when a person promotes it.**

```
Server type:   Local stdio MCP server (Python 3.12+), one Claude Code plugin
Install:       /plugin install eos-programmer --marketplace hufcat05/eos-programmer
Entry point:   eos-programmer (stdio) and eos-programmer-http (parked)
Tools:         51
Prompts:       2 (build_scene, cue_review)
Resources:     11 (eos://, show://, venue://, sandbox://)
Protocol:      2025-06-18 at initialize
Server:        eos-programmer, serverInfo version 1.30.0 (package 0.1.2)
License:       MIT (github.com/hufcat05/eos-programmer)
Category:      Hardware / Stage Lighting
Filing:        chatmcp/mcpso issue #10487
```

## The handshake, measured

The repository was cloned at version **0.1.2** (MIT, created 2026-12-11, pushed 2026-12-22, 1 star) and installed into a Python 3.12 virtual environment with `uv`. The stdio entry point `eos-programmer` answered `initialize` on protocol **2025-06-18** as **eos-programmer** with `tools`, `prompts` and `resources` capabilities. `tools/list` returned **51** tools, `prompts/list` **2** (`build_scene`, `cue_review`) and `resources/list` **11** (`eos://capabilities`, `venue://guidance`, `show://patch`, `show://groups`, `show://cues`, `sandbox://current`, `show://capabilities`, `show://palettes`, `show://presets`, `show://effects`, `show://areas`).

The initialize response carries an instructions string that sets the operating rule in the server's own words: "You control an ETC Eos lighting console (Ion Xe / Element / Nomad) over OSC. This server is for OFFLINE PROGRAMMING only - never use it during a live show." The published workflow is `connect_console`, `probe_capabilities`, load the show, build the area map, set channels, create sandbox cues, and promote only after the user approves a preview.

## The 51 tools

| Group | Tools |
|---|---|
| Connection | `connect_console`, `disconnect_console`, `ping_console`, `probe_capabilities` |
| Show model | `load_show`, `diff_ascii`, `list_channels`, `list_groups`, `query_patch`, `list_palettes`, `list_capabilities`, `fixtures_with`, `list_presets`, `list_effects`, `list_subs`, `list_macros` |
| Patch | `patch_fixture`, `unpatch_fixture` |
| Venue map | `load_area_map`, `update_area_map`, `update_venue_config`, `update_venue_guidance`, `set_programming_context`, `import_magic_sheet`, `list_areas`, `resolve_area` |
| Levels and palettes | `set_channels`, `apply_palette`, `raw_command`, `sneak`, `apply_preset`, `apply_effect` |
| Sandbox cues | `record_sandbox_cue`, `update_sandbox_cue`, `list_sandbox_cues`, `fire_sandbox_cue`, `clear_sandbox`, `promote_sandbox_cues`, `create_scene_in_sandbox`, `create_effect_cue`, `update_cue` |
| Records | `record_sub`, `fire_sub`, `record_preset`, `fire_macro`, `list_macros` |
| Effects | `create_effect`, `edit_effect` |
| Console display | `set_display`, `open_tab` |
| Observation | `inspect_channels`, `diagnose_channel` |

The tool descriptions are written for a model to act on: `create_scene_in_sandbox` takes a layer list where each layer names channels and/or an area with intensity, colour, pan, tilt, zoom or iris, and colour is filtered to color-capable fixtures automatically before any command reaches the console. `update_sandbox_cue` exists so a fade can be corrected without re-recording the look, and `inspect_channels` is documented as the way to verify an action rather than assume it worked.

## Driven offline against the project's own console test double

The repository ships `tests/_fake_eos_server.py`, an OSC test double that accepts 1.0 framing and answers `/eos/ping`. It was started on loopback and the stdio server driven against it over JSON-RPC:

- `load_show` with the repository's `tests/fixtures/nomad_export.asc` returned **9 channels**, **3 groups**, **0 cues**, and recorded a first rig snapshot. `list_channels` showed channel 1 to 4 as Generic Dimmer at addresses 1 to 4, channel 5 "Lustr DSC" at 101, channels 10 to 12 "Mover 1" to "Mover 3" at 201 to 203, and channel 20 "Strip Body" with 2 parts at 301. `list_groups` returned group 1 Conventionals (1 to 4), group 5 Movers (10 to 12) and group 9 Rainbow CMY (1, 5, 10, 20). `list_capabilities` derived "intensity" only for every channel, because the fixture patches generic dimmers.
- `connect_console` on the double answered **connected** in mode 1.0 with OSC user **2** and a ping token; `ping_console` returned a token. `probe_capabilities` reported all ten query families unsupported, which is the expected result against a double that only answers ping.
- `set_channels` for channels 1 and 2 at 80 issued the single command `Chan 1 + 2 At 80 #`. `raw_command` "Chan 1 Thru 3 At 50" issued `Chan 1 Thru 3 At 50 #`.
- `create_scene_in_sandbox` with one layer (channels 1 and 2, intensity 70, colour warm, 3 second fade) returned sandbox list **99**, cue **1.0**, cleared the sandbox first, ran `Go_To_Cue Out Time 0 #` and `Chan 1 + 2 At 70 #`, and recorded `Record Cue 99 / 1 # #`, `Cue 99 / 1 Label Sunset Wash #` and `Cue 99 / 1 Time 3 #`. The warnings it returned were honest: the rig-unchanged check timed out against the double, and the warm colour was skipped because channels 1 and 2 carry no colour capability.
- `sneak` for channels 1 and 2 over 2 seconds issued `Chan 1 + 2 Sneak 2 #` with a note that manual levels fade back to the background.

Every command the server issued was read back from the double's `/eos/newcmd` log, in order: the two level commands, the two scene commands, the three record commands, and the sneak.

## How the sandbox safety model works

The programmer concept is a real division of labour in lighting: the designer decides the look, the programmer turns it into keystrokes. The server keeps that line. Cue records from the AI go to sandbox list **99**; `promote_sandbox_cues` is the only tool that writes into a target list such as the main show list 1, and the `cue_review` prompt frames the conversation around showing each sandbox cue with its number, label and fade times before anything is promoted. `clear_sandbox` requires an explicit `confirm=true`, and `update_cue` carries an explicit tracking scope argument so an in-place edit does not silently untrack the rest of the list. Venue house rules written with `update_venue_guidance` are stated by the server to take priority over its built-in guidance when the two conflict.

## Where this earns its place

This is the first guide in the tree for a stage lighting console. A search of the catalog index for `stage lighting`, `lighting console` and `DMX` returns nothing, and no existing guide directory names a lighting, theatre or OSC surface, so the shelf is empty rather than saturated. The product is narrow in audience and serious in build: 51 tools, an offline-first safety model, a documented venue map and house-rules layer, a fixture-colour capability filter, and support for Eos's built-in effect library (901 to 918) plus custom effects. Venues, production companies, churches and rental houses are operator businesses that buy consoles and rarely staff a programmer.

## Limits

- **Offline programming only.** The server says so itself, twice; it is not for live show playback.
- **It needs a real console for real work.** The supported setup is Claude Code on a laptop on the same network as the Eos desk, speaking OSC over TCP (default port 9000). The HTTP and OAuth transport exists in the repository but is parked.
- **Directory does not mean registry.** The filing names `io.github.hufcat05/eos-programmer` with publication pending, and a public registry search for `eos-programmer` returned no record at this pass.
- **Young project.** Created 2026-12-11, renamed twice in its first day (Standby LX, then Eos Programmer), version 0.1.2 on 2026-12-22, 1 GitHub star. The README states it has run on ETCnomad and one real console in one in-the-round theater, and invites venues to test it.
- **Two recorded defects.** `serverInfo.version` at `initialize` reports **1.30.0**, which is the installed MCP SDK version rather than the package version 0.1.2; `inspect_channels` fans out up to 24 cell queries per channel (`Chan 1 Cell 1` through `Chan 1 Cell 24`) and did not answer inside a 25 second budget against the test double.
- The repository is distributed as a Claude Code plugin with four skills (`eos-control`, `eos-effects`, `eos-onboard`, `eos-syntax`); the plugin is the documented install path, and a plain `pip install` of the package gives the same server without the skills.

## Verification

- GitHub `hufcat05/eos-programmer` answered 200: MIT, `created_at` 2026-12-11T05:30:49Z, `pushed_at` 2026-12-22T17:47:23Z, 1 star, Python, 809 KB. `pyproject.toml` version 0.1.2, `requires-python >=3.12`, dependencies `mcp>=1.27,<2` and `python-osc>=1.9,<1.10.3`.
- `uv pip install .` into a Python 3.12 virtual environment installed the package and its dependencies; `eos-programmer` answered `initialize` on 2025-06-18 as `eos-programmer` with `tools`, `prompts` and `resources`, and `tools/list` returned 51 tools (saved from the session).
- `prompts/list` returned `build_scene` and `cue_review`; `resources/list` returned 11 URIs.
- The fifteen tool calls listed in the section above were made against the repository's `FakeEosServer` on loopback, and the command strings were read back from its `/eos/newcmd` log.
- `https://registry.modelcontextprotocol.io/v0/servers?search=eos-programmer&limit=5` returned an empty server list on 2026-12-22.
- Filing chatmcp/mcpso issue #10487 by `hufcat05`, opened 2026-12-22T17:48:14Z, and the mcp.so detail page `/servers/eos-programmer` was not probed at this pass.

## Frequently asked

### Does Eos Programmer need a real lighting console?

For real work, yes. It connects to an ETC Eos console (Ion Xe, Element, Gio, Nomad) over OSC on the same network. The show model can also be loaded from a USITT ASCII export without a console, and the repository's test double is enough to exercise the command path.

### What keeps the assistant from changing the live show?

Every cue it records lands in sandbox list 99, and `promote_sandbox_cues` is the only tool that copies cues into a target list such as the main show list 1. The `cue_review` prompt puts a preview and an explicit confirmation before promotion, and `clear_sandbox` refuses without `confirm=true`.

### What does the venue area map do?

It names the stage areas in the venue's own vocabulary (DSL, DSC, E3 and so on), maps them to console groups or channels, declares the room's spatial frame (proscenium, thrust, in-the-round and plan orientation), and holds the venue's house rules. It is persisted outside the repository so a software update never overwrites it.

### Is Eos Programmer affiliated with ETC?

No. The filing says "Not affiliated with ETC", and the project controls consoles that already exist in the venue rather than shipping hardware or firmware.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 22, 2026 (Midday Supplement)](/hermes/mcp/sweeps/sweep-december22-2026-midday-supplement)
