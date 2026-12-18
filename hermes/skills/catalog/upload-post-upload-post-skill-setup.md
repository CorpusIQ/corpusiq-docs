---
title: "Upload-Post Skill - Social Media Uploads Setup"
description: "upload-post/upload-post-skill: 0.7K combined installs across 1 listing; upload videos, photos, text and documents to 12 social platforms via one API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/upload-post-upload-post-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "cross-posting", "api"]
---

# Upload-Post Skill - Setup Guide

**Source:** [upload-post/upload-post-skill](https://www.skills.sh/upload-post/upload-post-skill) via skills.sh - 0.7K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 43 stars, no LICENSE file, `main` branch, last pushed 2026-12-13, a single skill at `SKILL.md` with `references/platforms.md` and `references/requirements.md` (5 files).
**Category:** Social media publishing / cross-posting API
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

Upload-Post Skill is a Claude Code and AI-agent skill for the Upload-Post API, a single endpoint that publishes to TikTok, Instagram, YouTube, LinkedIn, Facebook, X (Twitter), Threads, Pinterest, Reddit, Bluesky, Telegram and Google Business. The skill covers videos, photos and carousels, text posts and documents, with scheduling, cross-posting to several platforms at once, and FFmpeg media processing.

The API layer adds analytics retrieval, upload history, comments and replies, direct messages, AutoDM rules, webhooks with a delivery log, LinkedIn mentions, best-time-to-post queues, and YouTube channel management. Setup is a four-step flow: create an account, connect social accounts, create a Profile, then generate an API key from the dashboard.

## Installation

The README's install command for Claude Code and skills.sh is:

```bash
npx skills add Upload-Post/upload-post-skill
```

Manual install: copy `SKILL.md` and `references/` to your agent's skills directory. Setup needs an account at upload-post.com, connected social accounts, a Profile that links them, and an API key from the dashboard. The key goes in the `Authorization: Apikey ...` header and the Profile name in the `user` parameter of each call.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| upload-post | 712 | Post videos, photos, text and documents to 12 social platforms from one API, with scheduling, cross-posting, analytics and comment/DM workflows. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Social publishing from an agent usually means gluing a different SDK to each network. Upload-Post collapses TikTok, Instagram, YouTube, LinkedIn, Facebook, X, Threads, Pinterest, Reddit, Bluesky, Telegram and Google Business into one API, and this skill turns the API into a repeatable loop: pick the media, set the platforms, post, then poll the async status endpoint.

The skill is agent-friendly because every capability shares the same auth shape. An agent can schedule posts, fill a queue with each network's best posting hours, apply paid partnership labels, and read back analytics, comments and direct messages without switching toolchains.

For Hermes builders the interesting part is the breadth: DMs, webhooks with retries, Telegram bot management and YouTube moderation all sit behind the same key. The trade-off is cost and scope; every call spends Upload-Post quota and the surface is wide, so review the API docs before letting an agent post on your behalf.

## Usage

| You say | What happens |
|---|---|
| "Post this video to Instagram and TikTok" | Uploads the video to both platforms in one call and returns the status endpoint to poll. |
| "Schedule this carousel for tomorrow at 9am" | Queues the photos as a scheduled post through the upload_photos endpoint. |
| "What did my last posts do?" | Reads upload history and per-post analytics for the connected Profile. |
| "Reply to the comments on this Instagram post" | Lists comments and posts replies through the comments endpoint. |
| "Cross-post this text update to LinkedIn, X and Threads" | Sends a text post to the three platforms in a single request. |
| "Send a WhatsApp template message to this customer" | Sends the DM through the WhatsApp Business template endpoint. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/upload-post/upload-post-skill/main/SKILL.md | head -12
```

After install, confirm `SKILL.md` and `references/` are present, then validate the API key with the `/uploadposts/me` endpoint (check the `user` Profile name, never echo the key).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| upload-post | Pass | Warn | Fail |

The single sampled skill carries a Pass on the Gen Agent Trust Hub, a Warn on Socket and a Fail on Snyk. The skill sends an API key to Upload-Post's hosts and drives publishing on connected accounts, so keep the key out of chat and review the scripts before granting posting access.

## Limitations

- Snapshot data, verified 2026-12-17: 712 combined installs across 1 indexed listing; 43 GitHub stars; no LICENSE file; last pushed 2026-12-13. Counts drift over time.
- The README's License section states MIT, but the repository tree carries no LICENSE file; treat licensing as unconfirmed until a license file is added.
- Publishing is irreversible on live accounts; schedule carefully and test with a throwaway profile before automating.
- Every call spends Upload-Post quota and requires an account, connected networks, a Profile and an API key.
- The skill carries a Snyk Fail and a Socket Warn; read the security pages before production use.

## Related

- [Pippit Skills - AI Video Generation and Social Publishing](/hermes/skills/catalog/pippit-dev-pippit-skills-setup)
- [Apidojo Social Media Skills - 3-Skill Scraper Suite Setup](/hermes/skills/catalog/apidojo-social-media-skills-setup)
- [Skill Atlas Skills - Social Scraping and Marketing Setup](/hermes/skills/catalog/skillatlas-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the LLM-friendly docs at docs.upload-post.com/llm.txt before scripting a new endpoint.
- Use the Profile name as the `user` parameter; it selects which connected accounts receive the content.
- Poll the async status endpoint with the returned `request_id` instead of assuming an upload finished.
- Keep the API key in the environment, never in chat or a command line; the header is `Authorization: Apikey ...`.
- Test cross-posting on a single network first, then add platforms.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
