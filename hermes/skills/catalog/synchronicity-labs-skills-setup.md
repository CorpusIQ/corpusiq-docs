---
title: "sync. Skills - Video Lipsync and Dubbing Setup"
description: "synchronicity-labs/skills: 0.8K combined installs across 10 listings; lipsync, dubbing and talking-photo skills for the sync. labs video API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/synchronicity-labs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "video", "lipsync", "dubbing"]
---

# sync. Skills - Setup Guide

**Source:** [synchronicity-labs/skills](https://www.skills.sh/synchronicity-labs/skills) via skills.sh - 0.8K combined installs across 10 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 8 stars, MIT license, `main` branch, last pushed 2026-12-22, one skill per `skills/<name>/SKILL.md` folder with 333 files.
**Category:** Video generation (lipsync, dubbing, talking images)
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 19 Pass, 1 Warn, 10 Fail.

These are the official sync. labs (sync.so) agent skills: lipsync videos, make photos and AI characters talk, add or replace dialogue in AI-generated clips, translate and dub, fix spoken words, localize whole campaigns, run lipsync in bulk, and build the sync. API into apps. They work with Claude Code, Codex, Cursor, Gemini CLI, Hermes and any agent that reads the Agent Skills standard.

The suite is built around a hosted MCP server at `https://mcp.sync.so/mcp` where you sign in with your sync. account and have no key to copy. Every skill quotes the cost of a job before starting paid work and waits for approval, and each one ships a guide under `docs/` plus Spanish, French, Brazilian Portuguese and German translations.

## Installation

Install all skills from skills.sh:

```bash
npx skills add synchronicity-labs/skills
```

Add `--skill lipsync` to install one skill, or `--agent claude-code` to pick the agent. For Claude Code, the plugin installs the skills and connects the MCP server in one step:

```text
/plugin marketplace add synchronicity-labs/skills
/plugin install sync@sync
```

Then run `/mcp`, select `sync` and sign in. For Gemini CLI:

```bash
gemini extensions install https://github.com/synchronicity-labs/skills
```

For scripts, CI and the sync-api skill, set an API key from sync.so/settings/api-keys as `SYNC_API_KEY` instead of the interactive sign-in.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lipsync | 116 | Lip-sync one video of a real person to new speech, a re-recorded take, a song or a typed script. |
| talking-photo | 80 | Make a still photo, portrait or illustrated character talk from a typed script or your own audio. |
| setup | 77 | Connect sync. labs to the agent, check the account and get to a first lip-synced video. |
| ai-video-to-talking | 77 | Add or replace dialogue in AI-generated clips from Veo, Kling, Sora, Runway and others. |
| translate-and-dub | 76 | Translate one video's speech into other languages and re-sync the speaker's lips to the dub. |
| sync-api | 74 | Build lipsync, dubbing and talking-image generation into an app with the REST API or SDKs. |
| batch-lipsync | 74 | Lip-sync many videos at once from a CSV, spreadsheet or folder, with safe resume. |
| troubleshoot | 73 | Diagnose and recover failed, stalled or rejected sync. jobs without paying twice. |
| edit-dialogue | 72 | Change or remove a few spoken words in a single-speaker video, keeping the speaker's own voice. |
| localize-campaign | 70 | Localize a whole video campaign across languages and markets: plan, pilot, run, review. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Video post-production is exactly the kind of multi-step, cost-bearing work an agent should gate carefully, and this suite models that discipline. Every skill quotes the job cost before running paid work, waits for approval, and uses a hosted MCP server so there is no key material to leak into a prompt.

The skill boundaries are unusually precise. Each SKILL.md states what it is not for, so an agent routes a still image to talking-photo, an AI-generated clip to ai-video-to-talking, a translation to translate-and-dub, and a single mispronounced word to edit-dialogue instead of re-rendering the whole video.

The repo also ships a real eval suite with MCP mocks and behavior graders, which is worth reading as a reference for anyone building agent skills that call external APIs.

## Usage

| You say | What happens |
|---|---|
| "Lip-sync this clip to the new voiceover" | Uses lipsync to match the speaker's mouth to the audio after quoting the cost. |
| "Make this headshot say: welcome to the team" | Uses talking-photo to turn the image into a lip-synced clip from a typed script. |
| "My Veo clip has no dialogue, make her say this line" | Uses ai-video-to-talking to add the spoken line and re-sync the lips. |
| "Dub this YouTube video into Spanish" | Uses translate-and-dub to translate the speech and re-sync the lips to the dub. |
| "Change the price I say to $49" | Uses edit-dialogue to swap the few words in the speaker's own voice, no reshoot. |
| "Lipsync each row of leads.csv onto presenter.mp4" | Uses batch-lipsync to run every row within the plan's concurrency limits. |
| "Add lipsync to my Next.js app" | Uses sync-api to wire uploads, idempotency keys and webhooks into the app. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/synchronicity-labs/skills/main/skills/lipsync/SKILL.md | head -12
```

After installing, connect sync. via `/mcp` (or set `SYNC_API_KEY` for the sync-api skill) and run a single lipsync job to confirm the account and credits before batch work.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lipsync | Pass | Pass | Fail |
| talking-photo | Pass | Pass | Fail |
| setup | Pass | Pass | Fail |
| ai-video-to-talking | Pass | Pass | Fail |
| translate-and-dub | Pass | Pass | Fail |
| sync-api | Pass | Pass | Fail |
| batch-lipsync | Fail | Pass | Warn |
| troubleshoot | Pass | Pass | Fail |
| edit-dialogue | Pass | Pass | Fail |
| localize-campaign | Pass | Pass | Fail |

The sample covers 10 of 10 indexed listings. Nine skills carry a Snyk Fail, and batch-lipsync carries a Gen Agent Trust Hub Fail plus a Snyk Warn; Socket passes all ten. The skills drive a hosted MCP server and billable generation jobs, so review the security pages and confirm each cost quote before approving paid work.

## Limitations

- Snapshot data, verified 2026-12-22: 789 combined installs across 10 indexed listings; 8 GitHub stars; MIT license; last pushed 2026-12-22. Counts drift over time.
- The sync. MCP server is hosted, so the skills depend on a third-party service and an account sign-in rather than a local tool.
- Generation jobs are billable; each skill quotes cost first, but an agent still needs an approval step before spending credits.
- Nine of ten sampled skills carry a Snyk Fail and one carries a Gen Agent Trust Hub Fail; re-check the security pages before production use.
- The skill files target the sync. MCP tools, so they are only as current as the hosted server's tool set; the repo's validator flags stale tool names.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the `setup` skill first; it connects sync. and confirms the account and remaining credits before any paid job.
- Route by input type: a still image is talking-photo, a generated clip is ai-video-to-talking, and a re-dub is translate-and-dub.
- For one mispronounced word, use edit-dialogue rather than re-rendering; it keeps the speaker's own voice.
- Let batch-lipsync own the multi-row jobs; it resumes safely and quotes the whole run once instead of per video.
- For app integrations, use sync-api with an idempotency key and a `SYNC_API_KEY` env var, never a hardcoded key.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
