---
title: "Seedance 2.0 API - AI Video Generation Skill Setup"
description: "hexiaochun/seedance2-api: 12.0K combined installs. Third-party skill wrapping the xskill.ai API for end-to-end Seedance 2.0 AI video generation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/seedance2-api-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "seedance", "ai media"]
---

# Seedance 2.0 API - Setup Guide

**Source:** [hexiaochun/seedance2-api](https://www.skills.sh/hexiaochun/seedance2-api) via skills.sh - 12.0K combined installs across 3 indexed listings; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [hexiaochun/seedance2-api](https://github.com/hexiaochun/seedance2-api) - 3 stars, no LICENSE file in the repository (the README and the skill frontmatter state MIT, but GitHub reports no license), last pushed 2026-06-03, branch main; the one in-tree skill lives at `.cursor/skills/seedance2-api/SKILL.md`.

**Category:** Marketing

**Quality Tier:** 🟡 Yellow - two of three listings carry a Warn cell on Snyk (publish-to-marketplaces, seedance-storyboard); the core seedance2-api listing passes all three auditors; no LICENSE file in the repository.

hexiaochun publishes a single-skill repository that wraps the xskill.ai API platform to generate Seedance 2.0 videos. The one in-tree skill walks an end-to-end pipeline from storyboard concept through Seedream 4.5 reference images to a submitted Seedance 2.0 video task, then polls for the result. It runs through the xskill-ai MCP server when available and falls back to a standalone Python script otherwise. Two further skills (seedance-storyboard and publish-to-marketplaces) appear in the README and the skills.sh index but have no SKILL.md in the current tree.

This is a third-party wrapper, not a release from the Seedance model vendor. The skill submits tasks to the xskill.ai platform (API keys come from xskill.ai), using model ids such as st-ai/super-seed2 for Seedance 2.0 and fal-ai/bytedance/seedream/v4.5 for Seedream 4.5 reference images.

## Installation

Add the skill with one command:

```bash
npx skills add https://github.com/hexiaochun/seedance2-api --skill seedance2-api
```

The README lists Claude Code, Cursor, Codex, Gemini CLI and other compatible agents as supported. Then set the API key:

```bash
export SEEDANCE_API_KEY="your-api-key-here"
```

The README names the variable SEEDANCE_API_KEY, but the skill's own SKILL.md checks XSKILL_API_KEY and points to xskill.ai for keys; confirm which variable your install expects before first use.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| seedance2-api | 11,970 | End-to-end Seedance 2.0 video generation from storyboard concept to final output, with MCP and script modes plus Seedream 4.5 reference-image generation. |
| publish-to-marketplaces | 21 | No SKILL.md in the current tree; the README describes publishing generated videos to external marketplaces. |
| seedance-storyboard | 1 | No SKILL.md in the current tree; the README describes storyboard generation from natural-language prompts. |

All 3 indexed listings clear the 1-install threshold and appear in the table above.

## Why This Matters for Hermes Agents

The repository is a compact worked example of a multi-step generative pipeline packaged as one skill: gather the brief, generate reference images, compose a storyboard prompt, submit the video task, then poll for the roughly 10-minute generation to complete. The MCP-or-script fallback is the transferable pattern here: the skill checks for the xskill-ai MCP server first and switches to a Python client automatically, so a Hermes builder can ship one skill that works with or without a companion MCP server. The polling discipline (first query at 60 seconds, then every 90, with an auto-poll subcommand) is a clean template for any long-running remote generation task. The parameter tables double as a reference layer a skill can load instead of re-encoding. The caveats are equally instructive: two README-listed skills have no files in the tree, the referenced script and reference.md are absent, and the publisher is a thin third-party wrapper with no LICENSE file, a reminder to verify provenance and completeness before adopting an indexed listing.

## Usage

| You say | What happens |
|---|---|
| "Generate a 5-second video of a cat walking through a city at sunset." | Uses seedance2-api to submit a Seedance 2.0 task and poll until the video URL is ready. |
| "Make a video of an astronaut walking on Mars." | Walks the full workflow: generate Seedream 4.5 reference images, compose the prompt, submit and poll the video task. |
| "Change the background of this image to a forest." | Uses the Seedream 4.5 edit model to modify an existing image before video generation. |
| "Generate a storyboard from this idea." | Uses seedance-storyboard (README-listed, no SKILL.md in the current tree) for natural-language storyboard generation. |
| "Publish the finished video to marketplaces." | Uses publish-to-marketplaces (README-listed, no SKILL.md in the current tree) to publish generated videos. |

## Verification

The one skill lives at `.cursor/skills/seedance2-api/SKILL.md` on branch main. Fetch it directly to review the full instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/hexiaochun/seedance2-api/main/.cursor/skills/seedance2-api/SKILL.md
```

The repository tree contains only that SKILL.md plus README.md and CHANGELOG.md; the two README-listed skills (seedance-storyboard, publish-to-marketplaces) have no matching SKILL.md in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| seedance2-api | Pass | Pass | Pass |
| publish-to-marketplaces | Pass | Pass | Warn |
| seedance-storyboard | Pass | Pass | Warn |

Two listings carry a Warn on Snyk (publish-to-marketplaces and seedance-storyboard); the core seedance2-api listing passes all three auditors. The repository also carries no LICENSE file (the README and the skill frontmatter state MIT, but GitHub reports no license), so verify licensing independently. This guide is Yellow because of those Warns.

## Limitations

- Snapshot data, verified 2026-11-29: 11,992 combined installs across 3 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-06-03. Counts drift over time.
- The README and the skill's own frontmatter state MIT, but the repository carries no LICENSE file and GitHub reports no license, so treat licensing as unresolved before production use.
- hexiaochun is a third-party publisher wrapping the xskill.ai API platform, not the Seedance 2.0 model vendor or the platform operator.
- Two of the three indexed listings (publish-to-marketplaces, seedance-storyboard) have no SKILL.md in the current repository tree; their descriptions come from the README only.
- The skill's script mode references scripts/seedance_api.py and reference.md, but the repository tree contains only SKILL.md, README.md and CHANGELOG.md.
- The README configures SEEDANCE_API_KEY while the SKILL.md checks XSKILL_API_KEY and points to xskill.ai for keys; the two environment-variable names disagree.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Video Use - Edit Videos With Coding Agents](/hermes/skills/catalog/video-use-setup)
- [Runway Dev Skills - AI Media Generation Setup](/hermes/skills/catalog/runway-agent-skills-setup)
- [HeyGen Skills - Avatar Video Production Setup](/hermes/skills/catalog/heygen-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the full SKILL.md before installing; the curl path above returns the entire skill.
- Create an xskill.ai account and set the API key first; the skill needs a key before it can submit tasks (https://www.xskill.ai/#/v2/api-keys).
- Prefer the MCP path when the xskill-ai MCP server is connected; the skill falls back to the Python script automatically when MCP is unavailable.
- Treat seedance-storyboard and publish-to-marketplaces as unverified: they carry install counts and security verdicts but no SKILL.md in the current tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
