---
title: "VideoDB Skills - Server-Side Video Workflows Setup"
description: "video-db/skills: 2.8K combined installs across 7 indexed listings, server-side video workflows for ingest, search, edit and streaming."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/video-db-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "video", "video search", "streaming"]
---

# VideoDB Skills - Setup Guide

**Source:** [video-db/skills](https://www.skills.sh/video-db/skills) via skills.sh - 2.8K combined installs across 7 indexed listings

**GitHub:** [video-db/skills](https://github.com/video-db/skills), 160 stars, MIT license, branch main, last pushed 2026-12-01, not archived. Skills ship under skills/ plus python/SKILL.md, four slash commands and a hosted MCP server config.

**Category:** Video - server-side ingest, search, edit and streaming workflows

**Quality Tier:** 🟠 Orange. 7 of 7 skills sampled: 15 Pass, 5 Warn, 1 Fail verdicts across the three scanners.

video-db/skills teaches an agent to do video work on VideoDB's servers in plain language: ingest, understand, search, clip, edit, subtitle, transcribe and stream. The agent asks for the work and VideoDB does the processing, returning playable stream links or downloads. There are two surfaces: a hosted MCP connector for Claude, ChatGPT and any MCP client, and the skills plus Python SDK for coding agents with a shell.

The connector handles public URLs and YouTube links with 89 tools over your account, while the SDK route adds local files, AI generation, dubbing, sandbox compute and desktop capture. A free VideoDB account starts with $20 of credits, no credit card.

## Installation

```bash
npx skills add video-db/skills
```

Or in Claude Code, install the plugin, which bundles the MCP server too:

```
/plugin marketplace add video-db/skills
/plugin install videodb@videodb-skills
```

Then say "setup videodb" (or /videodb:setup in Claude Code); the agent installs the SDK (Python 3.9+, videodb>=0.5.0), asks for the API key, and saves it to the project's .env.

## What It Provides

skills.sh publishes per-skill install counts for all 7 indexed listings. The 6 most-installed listings are shown below; the remaining 1 is summarized under the table.

| Skill | Installs | Use For |
|---|---|---|
| videodb | 1,759 | Setup, the Python SDK reference, AI generation, dubbing, sandbox compute |
| video-search | 215 | Find a moment, ask a video, count what appears, search a library |
| video-clips | 215 | Clips, highlight reels, supercuts, vertical cuts, thumbnails, MP4s |
| video-subtitles | 214 | Transcripts, burned-in subtitles with styling, translation |
| video-edit | 208 | Background music, voiceover, overlays, animated captions, compositions |
| video-live | 141 | Cameras and live streams with alerts, meeting recording, screen capture |

The remaining 1 indexed listing is python (6 installs), the Python SDK reference for writing code against VideoDB.

## Why This Matters for Hermes Agents

This suite is a clear example of splitting a hosted tool into a connector plus skills. The skills hold the durable how-to (which skill matches which job, when to poll a long job, how to handle an API key), while the connector or SDK does the actual video work on servers, so an agent never downloads or transcodes locally. For a Hermes agent, that means it can search inside a meeting recording, cut a highlight reel from a prompt, burn in styled subtitles, and compose a timeline edit, all from plain language, with the skill telling it the correct tool and the correct polling pattern. The SDK route matters because it unlocks local files, AI generation, dubbing and desktop capture that the pure MCP connector cannot reach. The README also spells out its own data boundary clearly: requests, links and uploaded files leave the machine, which is the kind of disclosure an agent should surface before processing a customer's footage.

## Usage

| You say | What happens |
|---|---|
| "Find where they talk about pricing and give me one clip" | video-search locates the moment with timestamps, then video-clips cuts it |
| "Cut 1:10 to 1:40, make it vertical for Shorts, burn in white subtitles" | video-clips cuts and reframes the vertical cut while video-subtitles burns in the captions |
| "Give me the timestamped transcript, then translate it to Spanish" | video-subtitles produces the transcript and the translation |
| "Add background music and a voiceover to this composition" | video-edit layers the audio and overlays on a timeline |
| "Here is the RTSP link for my camera, alert a webhook when a person enters" | video-live connects the stream, watches it, and fires the alert |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/video-db/skills/main/skills/video-search/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| videodb | Pass | Pass | Warn |
| video-search | Pass | Pass | Warn |
| video-clips | Pass | Pass | Warn |
| video-subtitles | Pass | Pass | Warn |
| video-edit | Pass | Pass | Pass |
| video-live | Pass | Pass | Warn |
| python | Pass | Pass | Fail |

The python skill carries a Snyk Fail. Five of the six other skills carry a single Snyk Warn each (videodb, video-search, video-clips, video-subtitles, video-live), and video-edit is all Pass. Review the current verdicts on the skills.sh security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-02: 2,758 combined installs across 7 indexed listings; 160 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- The python skill carries a Snyk Fail, and five of the other six skills carry a single Snyk Warn.
- The video work happens on VideoDB's servers, so requests, links, uploaded files and the API key leave the machine; uploads are stored in the VideoDB account.
- The MCP server takes public URLs and YouTube links, not local files, and does not generate media, dub or capture the desktop; those need the SDK through a coding agent.
- The flagship videodb listing has no standalone SKILL.md in the tree (it rides the plugin manifest and slash commands), and the separate python listing overlaps its SDK-focused side.

## Related

- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [ScreenCI - Tutorial Videos From One Prompt Setup](/hermes/skills/catalog/screenci-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Say "setup videodb" once after install; the agent installs the SDK, asks for the key and writes it to .env.
- Use the connector for YouTube links and public URLs, and the SDK route when you need local files, AI generation, dubbing or desktop capture.
- Long jobs return status: processing; poll the tool named in the reply until done and never re-run the write.
- For privacy-sensitive footage, tell the agent up front that files leave the machine, since the processing happens on VideoDB's servers.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
