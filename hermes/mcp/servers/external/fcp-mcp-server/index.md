---
title: "fcp-mcp-server - Final Cut Pro Timelines and QC for Agents"
description: "MIT stdio MCP for Final Cut Pro: 15 grouped tools and 124 FCPXML operations, timeline QC, transcript edits, markers and an MCP Apps timeline view."
category: "Content Creation & Creative"
stars: "198★ github.com/DareDev256/fcp-mcp-server (MIT, created 2026-01-18, pushed 2026-12-27)"
added: 2026-12-26
source: "mcp.so submission queue issue #10813 (fcp-mcp-server, io.github.DareDev256/fcpxml-mcp-server); fcp-mcp-server 0.53.0 installed from PyPI and driven over stdio JSON-RPC on 2026-12-27 between 04:14Z and 04:25Z (initialize, tools/list, resources/list, prompts/list and eight tools/call requests against examples/sample.fcpxml fetched at 3,434 bytes); repository github.com/DareDev256/fcp-mcp-server read the same hour; official registry io.github.DareDev256/fcpxml-mcp-server 0.53.0 published 2026-12-27T00:19:01Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, video, final-cut-pro, fcpxml, editing, stdio, mcp-apps, mit]
last_updated: "2026-12-26"
---

# fcp-mcp-server

**Editing in Final Cut Pro is a timeline plus a set of decisions, and most of those decisions are readable from the FCPXML. fcp-mcp-server installs with one `uvx` line, exposes 15 grouped tools covering 124 operations, and lets an agent read a timeline, find its problems, cut by transcript and hand back a real edit - with an interactive MCP Apps timeline view on top.**

```
Server type:   Local stdio (uvx fcp-mcp-server, Python 3.10+)
serverInfo:    fcp-mcp-server 0.53.0, protocol 2025-06-18
Auth:          None (local process; reads and writes FCPXML files on disk)
Tools:         15 grouped tools, 124 actions
Resources:     7 (1 MCP App UI, 6 workflow skills)
Prompts:       5
Registry:      io.github.DareDev256/fcpxml-mcp-server 0.53.0 (published 2026-12-27T00:19:01Z)
Repository:    https://github.com/DareDev256/fcp-mcp-server (MIT, 198★)
Install:       claude mcp add fcpxml -e FCP_PROJECTS_DIR=~/Movies -- uvx fcp-mcp-server
Listed via:    mcp.so submission queue issue #10813
```

## The handshake, measured

Installed from PyPI as `fcp-mcp-server` **0.53.0** and launched over stdio. The `initialize` response named `fcp-mcp-server` **0.53.0** on protocol **2025-06-18** and advertised prompts, resources and tools, plus three MCP extensions: `io.modelcontextprotocol/ui`, `io.modelcontextprotocol/tasks` and `io.modelcontextprotocol/skills` with `directoryRead: true`. Its instructions string points at six workflow skills it serves as resources: `skill://generative-fill/SKILL.md`, `skill://organize-and-undo/SKILL.md`, `skill://push-to-final-cut/SKILL.md`, `skill://qc-and-deliver/SKILL.md`, `skill://rough-cut/SKILL.md` and `skill://transcript-edit/SKILL.md`. `resources/list` returned **7** resources, the seventh being `ui://fcp/timeline` (`text/html;profile=mcp-app`, "Interactive timeline rendered by MCP Apps hosts from the view tool's results"). `prompts/list` returned **5** prompts: `qc-check`, `youtube-chapters`, `rough-cut`, `timeline-summary` and `cleanup`.

The repository `DareDev256/fcp-mcp-server` is MIT, created 2026-01-18, **198★** at read and pushed **2026-12-27T00:12:14Z**; PyPI lists **59** releases. The official registry record `io.github.DareDev256/fcpxml-mcp-server` **0.53.0** was published **2026-12-27T00:19:01Z** (44 records in the version history). The README's compatibility line reads Final Cut Pro for Mac 10.4 to 12.4, 13.0 partly checked, Python 3.10+.

## The fifteen tools

| Tool | Actions | What it covers |
|---|---|---|
| `inspect` | 15 | Read-only timeline reads: `list_projects`, `analyze_timeline`, `analyze_pacing`, `list_clips`, `list_markers`, `list_roles`, `list_keywords`, `list_effects`, `list_templates`, `list_keyframes`, `list_speed_points`, connected and compound clips, filter by role |
| `diagnose` | 11 | Problems: `validate_timeline`, `detect_gaps`, `detect_duplicates`, `detect_flash_frames`, `detect_silence_candidates`, `detect_media_silence`, `detect_beats`, `find_short_cuts`, `find_long_clips`, `diff_timelines`, `changes_since` |
| `edit` | 27 | Timeline changes: insert, delete, trim, split, reorder, retime, `remove_media_silence`, voice isolation and EQ, replace |
| `mark` | 7 | Markers and chapters, import from SRT, VTT, transcripts and beat analysis |
| `generate` | 8 | New timeline structure from source clips: rough cuts, montages, A/B roll, templates, compound clips, multicam |
| `transcript` | 7 | Transcribe, cut by speech, caption, `edit_by_transcript`, `remove_filler_words`, `remove_retakes` |
| `deliver` | 9 | Export to other NLEs, CSV, EDL and stems, reformat, relink media, push straight into a running Final Cut Pro |
| `preview` | 6 | A 720p proxy, burn-in, a labelled clip sheet |
| `watch` | 6 | Fetch the open project or a named library, event or project from Final Cut |
| `index` | 3 | Analysis cache: `index_status`, `index_build` |
| `scenes` | 3 | Shot boundaries across every source in a timeline |
| `organize` | 12 | Bulk library logging, keywords, ratings, roles and the undo journal |
| `find` | 4 | Natural-language shot search (`find_shots`) over cached captions and transcripts |
| `view` | 2 | `view_timeline` returns lanes, clips, markers, gaps and cached captions for the inline view |
| `gen` | 4 | Generative fill, quote-then-confirm: `gen_quote` prices a job and nothing runs until `confirm=true` |

## What a call returns

The server was driven against the repository's own `examples/sample.fcpxml` (3,434 bytes, "Music Video Edit", FCPXML 1.11).

- **`inspect` `analyze_timeline`** reported `sha256` `0977db7367112c0a779561f0f275731ff003559d42ae2e18aed59f0aab1e1303` (pass as `expected_sha256` to edit that exact file), duration **00:02:00:00** (2,880 frames), **1920x1080 @ 24fps**, **9** clips, **8** edit points, average **5.97** s, median **3.00** s, shortest **250** ms, longest **30.00** s, **4.0** edits per minute, **6** markers, **4** chapters, stereo 48 kHz audio, and a diagnose line of 9 FAIL.
- **`diagnose` `validate_timeline`** returned **Verdict FAIL: 9 FAIL, 0 WARN, 3 INFO**, Health Score **10%** over nine checks. Offline media was the failing check (9 clips at named timecodes), reused source the info row (3), and the report states what it did not check: loudness, true peak, black or frozen frames, audio sync.
- **`diagnose` `detect_gaps`** returned "No gaps detected on the primary storyline (minimum: 1 frame)".
- **`inspect` `list_projects`** on a Linux host returned "Validation error: Not a valid directory: /home/hermes/Movies", because the default projects directory is `~/Movies` unless `FCP_PROJECTS_DIR` is set.
- **A wrong action name was answered with the valid list**: `mark` with `list_markers` returned "Unknown action 'list_markers' for 'mark'. Valid actions: add_marker, batch_add_markers, import_srt_markers, import_transcript_markers, import_beat_markers, snap_to_beats, edit_markers" (`list_markers` lives under `inspect`).

## Where the answers come from

This is a Python package that parses, analyses and edits FCPXML directly - no plugin and no patch in Final Cut Pro - and can talk to a running Final Cut on macOS for `watch` and `push_to_final_cut`. Its own README is candid about a staged demo recording (a mocked B-roll provider inside the demo) while the timeline app and the tool calls in it are real results. Generative fill is quote-then-confirm: `gen_quote` prices a job from fal, wan or kling models and nothing runs until `confirm=true`.

## Why this earns its place

No video-editing timeline guide existed in the external catalog: `final cut` and `fcpxml` both appear zero times in the index, and the nearest video entries are hosted generation or editing services rather than a local timeline editor. This is also the strongest submission of the window by repository signal (198★, 59 PyPI releases, active the same day):

- **It is an MCP Apps server as well as a tool server**: `ui://fcp/timeline` is a `text/html;profile=mcp-app` resource rendered by MCP Apps hosts from `view_timeline` results, with the extension declared in `initialize`.
- **The evidence is local and reproducible**: 15 tools, 124 actions, a SHA-256 on every write result and an `expected_sha256` guard that refuses an edit when the file moved under it.
- **The workflow is taught in-band**: six `skill://` resources and five prompts ship inside the server, read before a multi-step edit.

## Recorded defects and caveats

- **Errors arrive with `isError: false`.** `list_projects` with no valid directory answered `"Validation error: Not a valid directory: /home/hermes/Movies"` and a missing file answered `"File not found: ..."` both inside a result whose `isError` flag was `false`. An agent that branches on `isError` would treat these as success.
- **The not-found message doubles its own prefix**: "File not found: File not found: /nope.fcpxml".
- **`list_projects` defaults to `~/Movies`**, which does not exist on a Linux host; set `FCP_PROJECTS_DIR` explicitly.
- **Live Final Cut control needs macOS with Final Cut Pro 10.4 to 12.4** (13.0 partly checked). On this Linux host, only the FCPXML file operations were exercised; `watch` and `push_to_final_cut` were not.
- **Version naming differs between the package and the registry**: the PyPI package and `serverInfo` say **0.53.0**; the registry identifier is `io.github.DareDev256/fcpxml-mcp-server` and its older descriptions still say "62 tools" and "13 grouped tools".
- **The first fetch of the sample file from raw.githubusercontent.com answered 503** ("Backend.max_conn reached") and was retried successfully through the jsDelivr mirror; nothing in the server was at fault.

## FAQ

### How do I install it?

`claude mcp add fcpxml -e FCP_PROJECTS_DIR=~/Movies -- uvx fcp-mcp-server` from the README, or point any MCP client at `uvx fcp-mcp-server`. It is a stdio server, Python 3.10+.

### Does it need Final Cut Pro running?

No for the file operations: it read, analysed and validated an FCPXML timeline on a Linux host without Final Cut. Live project fetch and push-to-Final-Cut need macOS with Final Cut Pro 10.4 to 12.4.

### How many tools does it expose?

Fifteen grouped tools over 124 distinct operations (`inspect` carries 15 actions, `edit` 27, `organize` 12 and `diagnose` 11).

### What did the timeline check find on the sample?

On the 2-minute 1080p24 sample: health score 10%, 9 FAIL (all offline media at named timecodes), 3 INFO (reused source), 0 WARN, and it named what it does not check (loudness, true peak, black or frozen frames, audio sync).

### Is there an MCP Apps UI?

Yes. `resources/list` returns `ui://fcp/timeline` with MIME type `text/html;profile=mcp-app`, rendered by MCP Apps hosts from the `view` tool's results.

## Related guides

- [ChartAnt MCP - Charts and Maps as Image Links](/hermes/mcp/servers/external/chartant-mcp/)
- [ExifTool.io MCP - Inspect, Strip and Verify Photo Metadata](/hermes/mcp/servers/external/exiftool-io-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
