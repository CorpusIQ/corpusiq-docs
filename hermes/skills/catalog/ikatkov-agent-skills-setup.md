---
title: "Agent Skills - Browser and Media Automation Setup"
description: "ikatkov/agent-skills: 0.5K combined installs across 20 listings; browser, video, media and PR workflow skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ikatkov-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "browser", "media", "pr review"]
---

# Agent Skills - Setup Guide

**Source:** [ikatkov/agent-skills](https://www.skills.sh/ikatkov/agent-skills) via skills.sh - 0.5K combined installs across 20 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `master` branch, last pushed 2026-12-08, `skills/<skill-name>/SKILL.md` layout with 93 files.
**Category:** Personal AI agent skills for browser, media and PR workflows
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 42 Pass, 8 Warn, 7 Fail.

ikatkov's Agent Skills is a personal collection packaged for the open SKILL.md format and installable with the skills CLI. The 20 skills cluster around browser automation (agent-browser, record-web-journey), media handling (yt-dlp, media-archiver, video-feed-ocr, gemini-tts, gemini-unwatermark), Obsidian note workflows, and PR and ticket writing (review-pr, ticket-and-pr-prose, conventional-commits).

The top listings are long-term-campaigns (186 installs), record-web-journey (170) and ticket-and-pr-prose (41). The README documents the standard `skills/<name>/SKILL.md` structure and validation via `npx skills add . --list`.

## Installation

Install all skills:

```bash
npx skills add ikatkov/agent-skills
```

List, install a single skill, or target an agent:

```bash
npx skills add ikatkov/agent-skills --list
npx skills add ikatkov/agent-skills --skill yt-dlp
npx skills add ikatkov/agent-skills -g -a codex
```

Install everything to all detected agents without prompts:

```bash
npx skills add ikatkov/agent-skills --all
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| long-term-campaigns | 186 | Persist, schedule, resume and hand off monitoring or ownership campaigns that outlive one agent session. |
| record-web-journey | 170 | Record a web journey as a WebM video, per-click screenshots and a steps log, driven over CDP or by a human. |
| ticket-and-pr-prose | 41 | Write a Linear ticket or PR description in progressive-disclosure prose, plain-language at the top, engineering-deep below. |
| review-pr | 31 | Run an exact-HEAD GitHub PR review loop, triggering CodeRabbit and returning a machine-readable verdict. |
| llm-council | 5 | Run a decision through a council of five AI advisors that analyze, peer-review and synthesize a verdict. |
| conventional-commits | 5 | Write conventional commit messages and changelog-friendly commit history. |
| grill-me | 4 | Interview the user relentlessly about a plan or design until reaching shared understanding. |
| customize-devbox | 4 | Customize an Ubuntu host through SSH or a Docker Sandbox through sbx. |
| yt-dlp | 3 | Download videos or extract audio and subtitles from YouTube, Instagram Reels, TikTok and thousands of sites. |
| media-archiver | 3 | Convert a web page into an offline-ready video gallery, downloading assets and linking local media. |
| instagram-gallery-download | 3 | Download Instagram post and carousel media from /p/ URLs using gallery-dl. |
| agent-browser | 2 | Browser automation CLI for agents: navigate pages, fill forms, click, screenshot, extract data and test web apps. |
| video-feed-ocr | 2 | Extract visible text from local video files by sampling frames and running OCR via a local multimodal LLM. |
| obsidian-markdown | 2 | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts and properties. |
| obsidian-inbox | 2 | Process an unsorted raw markdown note in the Obsidian inbox, classify, reformat and file it. |
| generate-map | 2 | Turn place-heavy text into a GeoJSON FeatureCollection and a clickable geojson.io map link. |
| gemini-unwatermark | 2 | Remove visible Gemini image watermarks from local image files. |

The remaining 3 indexed listings each carry 1 install (wispr-live, ian-xiaohei-illustrations, gemini-tts).

## Why This Matters for Hermes Agents

The skills are small, single-purpose and well-triggered, which is the right shape for an agent that wants to pick a capability without loading a whole framework. Each SKILL.md carries explicit trigger phrases, so the agent knows exactly when to activate a skill instead of guessing.

The browser and recording pair is the standout. agent-browser drives a real browser over CDP, and record-web-journey captures that journey as video, per-click screenshots and a steps log, which turns an agent's web work into evidence a human can review. The PR tier (review-pr, ticket-and-pr-prose, conventional-commits) covers the hand-back side of a change, and llm-council gives a structured multi-perspective decision loop for high-stakes calls.

## Usage

| You say | What happens |
|---|---|
| "Record this flow and show me what you clicked" | record-web-journey captures a WebM video, screenshots after each click and a steps log. |
| "Download this YouTube video" | yt-dlp downloads the video or extracts audio and subtitles. |
| "Write the PR description for this change" | ticket-and-pr-prose produces progressive-disclosure prose with before and after mermaid flows. |
| "Review this PR" | review-pr runs the CodeRabbit loop to a machine-readable verdict, fixing only in-scope findings. |
| "Run the council on this decision" | llm-council gathers five independent advisor perspectives and synthesizes a verdict. |
| "See these places on a map" | generate-map emits a GeoJSON FeatureCollection and a geojson.io link. |
| "Start a campaign that outlives this session" | long-term-campaigns persists, schedules and hands off the monitoring work. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ikatkov/agent-skills/master/skills/long-term-campaigns/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ikatkov/agent-skills/master/skills/record-web-journey/SKILL.md | head -12
```

After installing, confirm the chosen skill directory exists under `skills/` and read its `SKILL.md` frontmatter to check the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| long-term-campaigns | Pass | Pass | Pass |
| record-web-journey | Pass | Pass | Warn |
| ticket-and-pr-prose | Pass | Pass | Pass |
| review-pr | Pass | Pass | Warn |
| llm-council | Pass | Pass | Fail |
| conventional-commits | Pass | Pass | Pass |
| grill-me | Pass | Pass | Pass |
| customize-devbox | not parsed | not parsed | not parsed |
| yt-dlp | Fail | Pass | Warn |
| media-archiver | Pass | Pass | Fail |
| instagram-gallery-download | Fail | Pass | Warn |
| agent-browser | Pass | Pass | Fail |
| video-feed-ocr | Fail | Pass | Fail |
| obsidian-markdown | Pass | Pass | Pass |
| obsidian-inbox | Pass | Pass | Pass |
| generate-map | Pass | Pass | Pass |
| gemini-unwatermark | Warn | Warn | Warn |
| wispr-live | Pass | Pass | Warn |
| ian-xiaohei-illustrations | Pass | Pass | Pass |
| gemini-tts | Pass | Pass | Pass |

The sample covers all 20 indexed listings. Seven Fail verdicts sit across six listings (yt-dlp, instagram-gallery-download and video-feed-ocr on Gen Agent Trust Hub; llm-council, media-archiver, agent-browser and video-feed-ocr on Snyk), and eight Warn verdicts sit across six listings; customize-devbox returns not parsed on all three scanners. Several skills download media or drive a browser, so review them before granting network and filesystem access.

## Limitations

- Snapshot data, verified 2026-12-22: 470 combined installs across 20 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-08. Counts drift over time.
- The repository carries no LICENSE file and GitHub reports no license, so the terms are unclear.
- The skills live on the `master` branch, so raw URLs and install paths must keep that branch rather than assuming `main`.
- Several skills are macOS-centric (wispr-live, parakeet-mlx-transcribe) or personal-hardcoded (obsidian-inbox points at a specific vault path), so treat those as single-user.
- Seven Fail and eight Warn verdicts make this the highest-warning source in this sweep; review the security pages before production use.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Agent Skills Workflow - Scoped Change Delivery Setup](/hermes/skills/catalog/b-mendoza-agent-skills-setup)
- [Fandhe Agent CLI Skills - Commit and PR Workflows](/hermes/skills/catalog/fandhe-agent-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install single skills by name (`--skill yt-dlp`) rather than `--all`, since several skills are macOS-only or single-user.
- Route Instagram post and carousel URLs to instagram-gallery-download and Reels to yt-dlp; the skills themselves enforce that split.
- Treat customize-devbox with caution, since its verdicts are not parsed and it shells out to SSH and sbx.
- Use `npx skills add ikatkov/agent-skills --list` to confirm discovery before a full install.
- For PR work, let review-pr own the loop so CodeRabbit findings are collected and fixed only inside the PR's stated scope.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
