---
title: "Scrollmark Social Skills - Social Media and Video Suite"
description: "scrollmark/social-skills: 2.8K combined installs across 27 listings; Claude Code skills for understanding social media and producing short-form video."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/scrollmark-social-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "short-form video", "content"]
---

# Scrollmark Social Skills - Setup Guide

**Source:** [scrollmark/social-skills](https://www.skills.sh/scrollmark/social-skills) via skills.sh - 2.8K combined installs across 27 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 21 stars, MIT license, `master` branch, last pushed 2026-12-15, one skill per top-level folder under `skills/` (`<skill>/SKILL.md` with references and scripts), 319 files.
**Category:** Social media analysis and short-form video production (hooks, trends, platform fluency, creator voice, editing)
**Quality Tier:** 🟡 Yellow. 20 of 27 sampled skills, 3 scanners each: 52 Pass, 8 Warn, 0 Fail.

scrollmark/social-skills is a collection of installable Claude Code skills for two related jobs: understanding social media (tone, hooks, trends, platform conventions, creator voice) and producing short-form video (scene grammars, brand consistency, and the interview protocol used to pin down a plan before anything is built). Most of the suite is prose that teaches the agent how to think about a problem; some skills also ship small programs, and a few drive a larger video-studio engine that lives in the same repository as an installable Python package.

skills.sh indexes 27 listings, which the README organizes into seven social-media skills, seven video-production skills, two working-method skills and eleven editor skills. Each skill is self-contained: every folder carries its own SKILL.md plus references and scripts, and the bundled programs need only ffmpeg and ffprobe on PATH.

## Installation

Install every skill, or a single skill by name, with the skills CLI:

```bash
npx skills add scrollmark/social-skills
npx skills add scrollmark/social-skills -s hook-anatomy
```

The two routes take a single skill differently: `npx skills add` wants the `-s` flag, while the repo's `install.sh` takes bare names and symlinks skills into your skills directory. A Node-free route extracts the master tarball with `--strip-components=1` into a permanent directory, then runs `install.sh`. The video skills also want the engine package:

```bash
uv tool install --python 3.12 --refresh \
  'video-studio-engine[standard] @ https://github.com/scrollmark/social-skills/archive/refs/heads/master.tar.gz'
```

The engine installs from the repository, not PyPI; the URL is the install. Each skill states its own dependency in a `## Requires` section.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hook-anatomy | 204 | Analyze, evaluate and generate hooks for short-form video or text posts. |
| content-autopsy | 175 | Post-mortem analysis of why content performed well or poorly, and compare performance. |
| platform-fluency | 171 | Platform conventions, algorithm behavior and audience expectations for Instagram, TikTok, YouTube, X and LinkedIn. |
| trend-radar | 169 | Judge whether a trend is relevant, spot emerging ones, and time participation. |
| voice-matching | 153 | Write in a creator's voice and keep it consistent across content. |
| repurpose-engine | 139 | Adapt content from one platform to another and advise on multi-platform strategy. |
| video-formats | 138 | Plan and structure short-form video across eleven scene grammars. |
| read-the-room | 135 | Read tone, subtext and cultural context in comments, captions, replies and DMs. |
| brand-kit | 116 | Record caption styling, colours, titles, fonts, voice and CTA once for visual consistency. |
| audio-acquisition | 109 | Choose narration, music and SFX, and fix a render that came out quiet. |
| video-production | 106 | Run short-form video end to end, or recover a stalled production run. |
| media-acquisition | 106 | Decide where a shot's footage comes from and check what came back is usable. |
| studio-setup | 100 | Check a machine can produce video and triage a broken pipeline. |
| agent-interview | 100 | Ask answerable questions for guided setup, intake or onboarding. |
| edit-handoff | 99 | Export a timeline to Premiere, Resolve, Final Cut or CapCut for a human editor. |
| subject-compositing | 97 | Composite a filmed subject over replacement footage with matched pointers. |

The remaining 11 indexed listings range from 43 to 70 installs.

## Why This Matters for Hermes Agents

Social content is easy to ask for and hard to do well, and the failure modes are specific: weak hooks, captions that fight the narration, trends joined too late, edits that ignore platform conventions. This suite packages that craft as small, task-scoped skills, so a Hermes agent gets named scene grammars and platform rules instead of inventing them per project.

The cheap-before-expensive rule matters for builders who pay per generation and render. Seven social-media skills need no keys or accounts at all, and the engine-backed video skills keep a storyboard-and-interview step before any rendering, so spend stays predictable. The editor skills, which drive a running Scrollmark editor, stay separate from the standalone prose skills, so an agent can pick only what a job actually needs.

## Usage

| You say | What happens |
|---|---|
| "Evaluate this hook" | Loads hook-anatomy and scores the hook against platform conventions. |
| "Why did my post flop?" | Loads content-autopsy and runs a post-mortem against performance signals. |
| "Repurpose my TikTok for LinkedIn" | Loads repurpose-engine and maps the content to the new platform. |
| "Cut this talking head for TikTok" | Loads video-production and walks the interview, storyboard and render steps. |
| "Export my timeline to Premiere" | Loads edit-handoff and writes the timeline with what survives the trip. |
| "What's trending this week?" | Loads trend-radar and judges relevance and timing. |
| "Keep my videos visually consistent" | Loads brand-kit and records the brand once instead of per video. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/scrollmark/social-skills/master/skills/hook-anatomy/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/scrollmark/social-skills/master/skills/video-production/SKILL.md | head -8
```

After installing, read each skill's `## Requires` section for its exact dependency before a run.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hook-anatomy | Pass | Pass | Pass |
| content-autopsy | Pass | Pass | Pass |
| platform-fluency | Pass | Pass | Pass |
| trend-radar | Pass | Pass | Pass |
| voice-matching | Pass | Pass | Pass |
| repurpose-engine | Pass | Pass | Pass |
| video-formats | Pass | Pass | Warn |
| read-the-room | Pass | Pass | Pass |
| brand-kit | Pass | Pass | Warn |
| audio-acquisition | Pass | Pass | Pass |
| video-production | Pass | Pass | Warn |
| media-acquisition | Pass | Pass | Warn |
| studio-setup | Warn | Pass | Warn |
| agent-interview | Pass | Pass | Pass |
| edit-handoff | Pass | Pass | Pass |
| subject-compositing | Pass | Pass | Warn |
| editor-camera-directing | Pass | Pass | Pass |
| editor-motion-graphics | Pass | Pass | Pass |
| editor-sfx-sparse | Pass | Pass | Warn |
| editor-captions | Pass | Pass | Pass |

The sample covers 20 of 27 indexed listings with 52 Pass, 8 Warn and 0 Fail across the three scanners. The 8 Warn cells sit in the Snyk column on seven listings plus one Gen Agent Trust Hub Warn on studio-setup; the other 7 listings were not sampled.

## Limitations

- Snapshot data, verified 2027-01-01: 2,776 combined installs across 27 indexed listings; 21 GitHub stars; MIT; last pushed 2026-12-15. Counts drift over time.
- Only 20 of the 27 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Several video skills are not self-contained without the pip `video-studio-engine` package: media-acquisition, audio-acquisition, subject-compositing, edit-handoff and video-production depend on it, and the Remotion renderer needs Node.
- The eleven editor skills drive a running Scrollmark editor (via `scrollmark mcp`), not a standalone workflow.
- The install index and the README both count 27 skills, but the editor skills are generated from a separate Scrollmark platform repository.

## Related

- [Charlie Hills Social Media Skills - 17-Skill Content System](/hermes/skills/catalog/charlie-hills-social-media-skills-setup)
- [Blacktwist Social Media Skills - 14-Skill Content Suite](/hermes/skills/catalog/blacktwist-social-media-skills-setup)
- [Playwright Social Media Automation - API-First, Browser](/hermes/skills/catalog/playwright-social-media-automation-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `-s`; the seven social-media skills need no keys or accounts.
- Run `./scripts/verify-skills.sh` to confirm the self-containment invariant before relying on a copied install.
- Use `brew install ffmpeg-full` on macOS, not `ffmpeg`, or caption burning fails.
- Keep the render backend as a choice: the default is the MIT Scrollmark editor via `npx @scrollmark/cli`, with Remotion as `--backend remotion`.
- Approve stills and storyboards before a batch or a long render.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
