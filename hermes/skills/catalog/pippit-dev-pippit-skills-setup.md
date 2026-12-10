---
title: "Pippit Skills - AI Video Generation and Social Publishing"
description: "pippit-dev/pippit-skills: 3.5K combined installs across 3 indexed listings; end-to-end agent skill for Pippit AI video generation and publishing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pippit-dev-pippit-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "social publishing"]
---

# Pippit Skills - Setup Guide

**Source:** [pippit-dev/pippit-skills](https://www.skills.sh/pippit-dev/pippit-skills) via skills.sh - 3.5K combined installs across 3 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [pippit-dev/pippit-skills](https://github.com/pippit-dev/pippit-skills), 6 stars, MIT license, branch main, last pushed 2026-05-25, not archived. A single skill lives under skills/pippit-skill/SKILL.md with nest/ and publish/ Python helper scripts under scripts/; the xyq-nest-skill and pippit-one-stop-skill listings have no matching directory in the tree.

**Category:** End-to-end Pippit platform skill: AI video generation, media editing, overseas social publishing and analytics.

**Quality Tier:** 🟡 Yellow. 7 Pass, 2 Warn, 0 Fail across 3 sampled skills.

pippit-skills provides a single end-to-end agent skill for the Pippit creative platform. It connects an agent runtime to Pippit's AI image and video generation, media editing, generated asset downloads, overseas social publishing, scheduled task management and social video analytics. Pippit is an AI creative platform from ByteDance/CapCut for creators and agents; the skill passes user requests to Pippit, polls task progress, downloads generated outputs and manages supported social publishing workflows.

The skill ships two groups of helpers: nest/ for creation (submit_run, get_thread, download_results, upload_file, save_access_key) and publish/ for scheduling (batchcreate_schedule_task, list_schedule_task, update_schedule_task, delete_schedule_task, list_videos, list_user_platform_account, upload_file, save_access_key). Requests use Bearer token authentication from a PIPPIT_ACCESS_KEY environment variable.

## Installation

```bash
npx skills add https://github.com/Pippit-dev/pippit-skills.git --skill pippit-skill -y -g
```

Set an access key before using the skill:

```bash
export PIPPIT_ACCESS_KEY="your-access-key"
```

Requests use Bearer authentication (`Authorization: Bearer <PIPPIT_ACCESS_KEY>`), or you can store the key locally with the skill's save_access_key.py helper.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xyq-nest-skill | 2,823 | Top listing on the skills.sh index with no matching skill directory or README entry in the repository; not independently verifiable from the source. |
| pippit-skill | 669 | End-to-end Pippit flow: AI creative generation and editing, generated asset downloads, overseas social video publishing, scheduling, task CRUD and analytics. |

The remaining 1 indexed listing has 12 installs.

## Why This Matters for Hermes Agents

pippit-skills is a single-skill integration, so it costs one description in the agent's context. The skill models the full lifecycle of a creative workflow: submit a run, poll its thread, download generated assets, then schedule and manage publishing across TikTok, Facebook Page and Instagram. It separates creation helpers under nest/ from publishing helpers under publish/, so an agent can wire only the half it needs. Authentication is explicit: a PIPPIT_ACCESS_KEY environment variable feeds Bearer authentication, and save_access_key.py persists the key locally. For an agent builder, this is a compact reference for wrapping a third-party REST platform with plain Python helpers the agent can invoke directly instead of hallucinating curl calls.

## Usage

| You say | What happens |
|---|---|
| Generate a video from this image | The skill submits a run to Pippit, polls the thread for progress, then downloads the generated asset locally. |
| Schedule this video to TikTok next week | The publish helpers create a scheduled task against the connected account. |
| List my scheduled posts | list_schedule_task.py returns the current publish tasks. |
| Set up my Pippit access key | save_access_key.py stores the key locally for Bearer authentication. |
| How did my last video perform | list_videos.py and the analytics path return performance data for review. |
| Which platform accounts do I have connected | list_user_platform_account.py lists the connected TikTok, Facebook Page and Instagram accounts. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/pippit-dev/pippit-skills/main/skills/pippit-skill/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/pippit-dev/pippit-skills
```

The SKILL.md path and the skills.sh source page resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xyq-nest-skill | Pass | Pass | Warn |
| pippit-skill | Pass | Pass | Pass |
| pippit-one-stop-skill | Pass | Pass | Warn |

3 of 3 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 3,504 combined installs across 3 indexed listings; 6 GitHub stars; MIT license; last pushed 2026-05-25. Counts drift over time.
- The top listing, xyq-nest-skill (2,823 installs), has no matching skill directory in the repository tree and no entry in the README; only pippit-skill is described in the source, so xyq-nest-skill and pippit-one-stop-skill cannot be verified from the repo.
- Only pippit-skill carries an install command in the README; the other two listings are not documented there.
- The skill requires a Pippit access key and uses Bearer authentication; without a key, generation and publishing calls will fail.
- Security verdicts are sampled on 3 of 3 listings; two carry a Snyk Warn, so re-check the security pages on skills.sh before production use.

## Related

- [Social Media Image Sizes - Check and Resize Setup](/hermes/skills/catalog/social-media-image-sizes-setup)
- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup)
- [Ecliptic AI Skills - Beat-Synced Video Editing Setup](/hermes/skills/catalog/ecliptic-ai-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set PIPPIT_ACCESS_KEY in your environment before the first run; every creation and publishing call authenticates through it.
- Use the nest/ helpers for creation and the publish/ helpers for scheduling; wiring both halves is optional.
- Prefer the repository install form (`npx skills add ... --skill pippit-skill -y -g`) to get only the documented skill.
- Treat xyq-nest-skill with caution: it tops the skills.sh index but has no source in the repository, so its behaviour is not documented here.
- Keep save_access_key.py output out of version control; it persists a credential locally.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
