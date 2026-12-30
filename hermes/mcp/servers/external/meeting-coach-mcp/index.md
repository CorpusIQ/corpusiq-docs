---
title: "meeting.coach MCP - Live Meeting Polls, Topics and Timers"
description: "Keyless MCP for live meetings: polls, ranked topics, timers and a spinner on a shared screen, with a written summary back to the assistant."
category: "Productivity / Meetings"
stars: "n/a (hosted; no public repository found at read 2026-12-30)"
added: 2026-12-30
source: "chatmcp/mcpso issue #11063 filed 2026-12-30T17:06:58Z; POST https://meeting.coach/mcp initialized and driven keylessly 2026-12-30 18:05Z to 18:25Z (initialize, tools/list, create_room, get_room, start_poll choice and yesno and scale, close_poll, collect_topics, start_timer, spin items and people, wrap_up, get_summary, close_room, plus wrong-key, bad-code, bad-enum, missing-argument and wrong-type calls); meeting.coach/assistants.html read the same hour; official registry search for coach.meeting read the same hour (coach.meeting/meeting-coach 1.0.0 isLatest)"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday-supplement, meetings, facilitation, polls, topics, timers, spinner, keyless, remote]
last_updated: "2026-12-30"
---

# meeting.coach MCP

**A meeting room where the shared screen is the product: an assistant creates a room, the room shows a QR code, phones join without an app or an account, and the assistant puts a poll, a ranked topic list, a timer or a spinner on the big screen. Afterwards it receives a markdown summary. It never sees who voted for what.**

```
Server type:   Remote, Streamable HTTP (JSON responses, no session id)
Endpoint:      https://meeting.coach/mcp
Auth:          none for the 11 free tools
serverInfo:    meeting-coach 1.0.0 (title meeting.coach), protocol 2025-06-18
Tools:         11 (create_room, get_room, show, start_poll, close_poll, collect_topics, start_timer, spin, wrap_up, get_summary, close_room)
Registry:      coach.meeting/meeting-coach 1.0.0 (isLatest at read 2026-12-30)
Pro endpoint:  https://meeting.coach/mcp/pro (sign-in by email code, or a Pro key)
Vendor:        meeting.coach
```

## The handshake, measured

`POST https://meeting.coach/mcp` with a JSON-RPC `initialize` answered **HTTP 200** keylessly, with no session id and no `WWW-Authenticate` header, as **meeting-coach** version **1.0.0** on protocol **2025-06-18**. `tools/list` returned **11** tools with full JSON schemas and read/write annotations.

The initialize instructions describe the intended flow: call `create_room`, give the human the big-screen link and the join link, then run activities with `start_poll`, `collect_topics`, the timer or the spinner, and bring the summary back at the end.

## Eleven tools

| Tool | What it does | Required arguments |
|---|---|---|
| `create_room` | Creates a room and returns a 5-letter code, host_key, join link, big-screen link and host-controls link | none |
| `get_room` | What is on the big screen, how many joined, live poll counts, timer; never attendee names | `code`, `host_key` |
| `show` | Switches the big screen: `lobby`, `poll`, `topics`, `timer` or `spinner` | `code`, `host_key`, `screen` |
| `start_poll` | Puts a poll on screen: `choice` (2 to 8 options), `yesno` or `scale` (1 to 5) | `code`, `host_key`, `question` |
| `close_poll` | Stops voting and shows the final counts | `code`, `host_key` |
| `collect_topics` | Phones add topics and upvote them; the screen ranks them live | `code`, `host_key` |
| `start_timer` | Shows a countdown on the big screen | `code`, `host_key`, `minutes` |
| `spin` | Spins the wheel: `people` (who goes first) or your `items` list | `code`, `host_key` |
| `wrap_up` | Shows the recap, asks phones for quick anonymous feedback, returns the summary | `code`, `host_key` |
| `get_summary` | The summary as markdown after wrap_up | `code`, `host_key` |
| `close_room` | Ends the meeting for everyone; requires `confirm: true` | `code`, `host_key`, `confirm` |

## Driven calls, measured

**Create.** `create_room` with a title and `setup: "standup"` returned a room: a 5-letter code, a `host_key`, `join_url` (`https://meeting.coach/#<CODE>`), `big_screen_url` (`.../stage`), `host_controls_url`, `join_short` and `theme` (`sprint`; `setup: "quick-decision"` gave `boardroom`; no arguments gave an empty title and theme `midnight`). The schema lists ten ready-made setups: check-in, dot-voting, estimation, exit-ticket, icebreaker, lean-coffee, qa, quick-decision, retro and standup.

**Room state.** `get_room` returned `title`, `theme`, `pro: false`, `on_screen: "lobby (QR code)"`, `people_online: 0`, `people_joined: 0`, `limit: 50` and a timer object (`running: false`, `seconds_left: 120`, `label: ""`).

**Poll.** A 4-option `choice` poll returned the question, kind, options, `open: true`, `votes: 0` and `counts: [0,0,0,0]`. `kind: "yesno"` produced options `["Yes","No"]`; `kind: "scale"` produced `1` to `5` and accepted `labels: ["Rough","Great"]`. A one-option choice was refused with `isError: true` and "A poll needs at least two choices", and that is also what a poll without a `question` returned. `close_poll` set `open: false` and returned the final counts.

**Topics, timer, spinner.** `collect_topics` with a prompt and `votes_per_person: 3` switched the screen to `topics`. `start_timer` with `minutes: 5` reported `running: true`, `seconds_left: 300` and the label echoed. `spin` with `mode: "items"` and three items returned `spinner: {mode: "items", last_pick: "Gamma"}`; `spin` with `mode: "people"` and nobody joined was refused with "Nothing to spin: add items or wait for people to join".

**Summary and close.** `wrap_up` returned `summary_ready: true`, `people: 0`, `timeline: []` and `untrusted_participant_text.summary_markdown`, a markdown heading naming the room title and code, then a people and minutes line. `get_summary` returned the same markdown. `close_room` without `confirm` was refused with "Closing ends the meeting for everyone. Ask the human first, then call with confirm=true."; with `confirm: true` it returned `closed: true` and the summary, and the code stops working.

**Refusals.** A wrong or missing `host_key` answered `isError: true`: "Wrong host key for this room. Use the host_key that create_room returned." An unknown room code answered "Room not found or closed. Check the code, or create a new room." An invalid `screen` on `show` answered "Unknown helper". An unknown tool answered JSON-RPC error `-32602` "Unknown tool: nope".

## Two defects measured

**Malformed arguments can come back as HTTP 500.** `get_room` with an empty arguments object, and `start_poll` with `labels` sent as an object instead of an array, both answered **HTTP 500** `{"message":"Internal Server Error"}` rather than a JSON-RPC error or an `isError` message. The same calls with schema-shaped arguments succeeded.

**An unknown `setup` is silently ignored.** The schema restricts `setup` to ten values, but `create_room` with `setup: "not-a-setup"` created a room with the default theme and no warning. A caller that mistypes a preset gets a plain room instead of the setup it asked for.

## What the vendor page states

The assistants page lists the same eleven free tools, states that the transport is Streamable HTTP at `https://meeting.coach/mcp` with JSON responses and no authentication, and puts the Pro tools at a second address, `https://meeting.coach/mcp/pro` (plan a meeting ahead with a start time and agenda, then step through it; sign-in by email with a 6-digit code or a Pro key header). Free, no account. Safety: the assistant can only do what the host controls can do, cannot remove people, and never sees names or who voted for what; participant-typed text is marked as participant text; logs record which tool ran and whether it worked, never names, typed text or IP addresses. Room lifetime: deleted when the host closes it, or automatically within 24 hours (24 hours after the planned start for a Pro meeting planned ahead). Limit: about 20 new rooms a day per connection. Discovery: listed in the official MCP Registry as `coach.meeting/meeting-coach`, with `ai-catalog.json` and a server card, and on Glama.

## Why This Matters for Operators

Most meeting tools record what happened after the fact. meeting.coach runs the meeting itself: a room for a standup, a retro, a Q&A or a quick decision, with the poll, the ranked topics and the timer on the same shared screen and the summary coming back to the assistant that set it up.

- **Standups and retros:** create a room with a ready-made setup, put a check-in poll and a 5-minute timer on screen, then wrap up for a summary to paste into the notes.
- **Client and team decisions:** a yes/no or 4-option poll gives a counted result without asking anyone to sign up or install an app.
- **Ranked topics:** phones add questions and vote; the assistant reads the ranking without seeing names.
- **Zero-friction rooms:** people join by QR code on the big screen, so a room with a TV and no accounts works in seconds.
- **No attendee data:** the assistant reads counts, topics and the summary, never a participant name.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. meeting.coach supplies the live meeting layer beside that: an operator can take a CorpusIQ question (revenue, pipeline, spend) and put it to the room as a poll or a topic list, then keep the result in the meeting summary. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles. meeting.coach keeps the room only for its lifetime and returns the summary as markdown.

## Limitations

- **Rooms are temporary.** A room is deleted when the host closes it or automatically within 24 hours; this is not a transcript store.
- **No attendee names, by design.** Poll results are counts and topics are anonymous; the assistant cannot report who voted or who joined.
- **50 per room.** `get_room` reports `limit: 50`; the vendor page states about 20 new rooms a day per connection.
- **Argument validation gaps measured.** `get_room` with no arguments and `start_poll` with a wrongly typed `labels` returned HTTP 500; an unknown `setup` was accepted silently.
- **Pro is a separate address.** Planning ahead, agendas and feedback questions live at `/mcp/pro` and need a sign-in email code or a Pro key; the free eleven tools work at both addresses.
- **Hosted only.** No local package or public repository was found; the vendor page lists the registry entry and a server card, not source code.

## FAQ

### Does meeting.coach MCP need an API key?

No. `initialize`, `tools/list` and every driven free tool call answered keylessly over Streamable HTTP with no account. Only the Pro tools need a sign-in email code or a Pro key.

### How many people can join a room?

`get_room` reports a room `limit` of **50**. The vendor page states a limit of about 20 new rooms a day per connection.

### Can the assistant see who voted or who joined?

No. `get_room` describes what is on screen, how many people joined, live poll counts and topics, and states that it never includes attendee names. Participant-typed text arrives under `untrusted_participant_text`, marked as data.

### What happens to the room after the meeting?

The host closes it with `close_room` and `confirm: true`, or it is deleted automatically within 24 hours (24 hours after the planned start for a Pro meeting planned ahead).

### Which tools does the free endpoint expose?

Eleven: `create_room`, `get_room`, `show`, `start_poll`, `close_poll`, `collect_topics`, `start_timer`, `spin`, `wrap_up`, `get_summary` and `close_room`.

### Which assistants can connect to it?

The vendor page shows setup for Claude desktop, claude.ai, Claude Code, ChatGPT (developer mode custom connector), VS Code Copilot agent mode and Cursor.

## Related guides

- [Granola MCP - AI Meeting Notes for Hermes Agent](/hermes/mcp/servers/external/granola-mcp/)
- [Plaud MCP - AI Recording Integration for Hermes Agent](/hermes/mcp/servers/external/plaud-mcp/)
- [ParrotNotes MCP - Meeting Notes Search for Agents](/hermes/mcp/servers/external/parrotnotes-mcp/)
- [Cal.com MCP - Scheduling Automation for AI Agents](/hermes/mcp/servers/external/calcom-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
