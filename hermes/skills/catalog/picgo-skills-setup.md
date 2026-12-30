---
title: "PicGo Skills - Image and File Upload Setup"
description: "picgo/skills: 0.1K combined installs across 4 listings; image and file upload skills that give agents hosted, shareable links."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/picgo-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "image upload", "file hosting", "notion"]
---

# PicGo Skills - Setup Guide

**Source:** [picgo/skills](https://www.skills.sh/picgo/skills) via skills.sh - 0.1K combined installs across 4 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 31 stars, MIT license, `main` branch, last pushed 2026-12-13, each skill in its own top-level folder (`<skill>/SKILL.md`) with scripts, references and evals, 43 files.
**Category:** Image and file upload / hosting (hosted links, Notion migration, page publishing, media editing)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 8 Pass, 1 Warn, 3 Fail.

PicGo Skills is the official skills suite for PicGo, the image and file upload tool, giving agents the ability to turn a local file into a hosted link. The indexed listings cover uploading images and files for a shareable URL, migrating Notion images out to an image host to reclaim storage, publishing a Markdown or HTML page to PicGo Cloud, and an experimental media skill that edits videos and images with FFmpeg. Each skill installs separately.

PicGo Cloud is the recommended default host with a free tier for casual use, and PicGo also supports GitHub, S3, Tencent COS, Qiniu and other hosts through plugins. The skills are designed to be the first thing an agent reaches for when a local file needs to become a link.

## Installation

The GitHub README documents installation with the skills CLI. Install the suite, or one skill by name:

```bash
npx skills@latest add PicGo/skills
npx skills@latest add PicGo/skills --skill picgo-page
```

If the installer asks for Git, download the repository as a ZIP, extract it, and point the installer at the extracted folder. The install commands use the `PicGo` casing, while the skills.sh source and URL use lowercase `picgo`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| picgo-upload | 127 | Upload an image or file with PicGo and get back a hosted, shareable URL, for screenshots in docs, blog posts or notes. |
| picgo-notion-migrate | 6 | Free up Notion storage by moving images already uploaded to Notion out to an image host, keeping their position and captions. |
| picgo-page | 5 | Turn a Markdown file or self-contained HTML page, with its local media, into a previewable and publishable PicGo Cloud page. |
| picgo-media | 4 | Experimental skill to trim, join and compress videos, resize or crop images, and extract thumbnails or audio with FFmpeg. |

No indexed listings fall below the table cutoff; all 4 appear above.

## Why This Matters for Hermes Agents

Agents generate screenshots, reports and files, then need somewhere to put them, and a hosted link is almost always the right answer. This suite gives a Hermes agent a single, reliable path from local file to URL, whether the file is a screenshot going into a README, a PDF to share, or a whole Markdown page to publish. The Notion migration skill solves a specific pain point, reclaiming the Free plan's 512 MB limit by swapping in-place image blocks for external links. Because the skills are explicit about what they do not cover, an agent will not mistakenly try to host a file to a named cloud drive or decode base64 when PicGo is not the tool for the job.

## Usage

| You say | What happens |
|---|---|
| "Host this screenshot for my README" | Loads picgo-upload and returns a hosted image link ready to paste as markdown. |
| "My Notion workspace is out of storage" | Loads picgo-notion-migrate and migrates images to an external host in place. |
| "Publish this article as a web page" | Loads picgo-page and previews, then publishes the Markdown with its media to PicGo Cloud. |
| "Trim and compress this video" | Loads picgo-media and runs the local FFmpeg edits without an account. |
| "Get a download link for this zip" | Loads picgo-upload and shares the file as a public download link. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/picgo/skills/main/picgo-upload/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/picgo/skills/main/picgo-media/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| picgo-upload | Pass | Pass | Fail |
| picgo-notion-migrate | Pass | Pass | Fail |
| picgo-page | Pass | Pass | Fail |
| picgo-media | Pass | Pass | Warn |

The sample covers all 4 indexed listings, with 8 Pass, 1 Warn and 3 Fail across the three scanners. picgo-upload, picgo-notion-migrate and picgo-page fail Snyk, and picgo-media carries a Snyk warning. Re-check the skills.sh security pages before relying on any of these in production.

## Limitations

- Snapshot data, verified 2026-12-29: 142 combined installs across 4 indexed listings; 31 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- picgo-media is marked experimental, so its setup and behavior may change.
- picgo-upload needs a running PicGo desktop app, the picgo CLI, or PicGo Cloud to complete an upload.
- The Notion migration moves images but not PDFs, videos or other non-image attachments.
- Install commands use the `PicGo` casing, while the skills.sh source and URL use lowercase `picgo`.

## Related

- [ImageKit Developer Skills - MCP and Agent Skills Setup](/hermes/skills/catalog/imagekit-developer-skills-setup)
- [Cloudinary Skills - Media API for Agents](/hermes/skills/catalog/cloudinary-dev-skills-setup)
- [Baoyu Skills - Image, Slide and Infographic Suite Setup](/hermes/skills/catalog/xy121718-baoyu-skills-setup)
- [SeaArt Skills - Image and Video Prompt Planning Setup](/hermes/skills/catalog/seaartpublic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list routes more reliably.
- Prefer PicGo Cloud as the default host for casual use, then fall back to the desktop app or CLI.
- Ask for the result, not the skill name, and let the agent pick the upload versus publish skill.
- Treat picgo-media as experimental and pin your FFmpeg expectations before relying on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
