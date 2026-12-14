---
title: "Clueso Skills - Product Video Workflows Setup"
description: "Setup guide for clueso-ai/skills: 10.3K combined installs across 90 indexed listings; screen recordings turned into demos, training and help videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/clueso-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "product video", "screen recording", "video editing"]
---

# Clueso Skills - Product Video Workflows Setup

**Source:** [clueso-ai/skills](https://www.skills.sh/clueso-ai/skills) via skills.sh - 10.3K combined installs across 90 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 32 stars, Apache-2.0 license, `main` branch, last pushed 2026-10-07. Ninety skills live under `skills/<name>/SKILL.md`, grouped in the README by motion graphics, create, edit, quick edits and docs and articles.

**Category:** Product video (screen recordings to demos, training and help videos)

**Quality Tier:** 🟡 Yellow. 20 of 90 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

clueso-ai/skills is a large suite of video creation and editing agent skills that run on the Clueso MCP and nothing else. Install one skill, connect the Clueso MCP, and an agent can turn screen recordings, articles, lecture notes, release notes and short briefs into finished, exported videos.

The 90 listings span motion graphics, screen-demo polishing, quick edits, captions, voiceover, localization and help-doc workflows, so a single source covers most product-video jobs a team repeats. Every skill requires the Clueso MCP, with no other dependency.

## Installation

Any agent via the skills CLI:

```bash
npx skills add clueso-ai/skills
```

Or a single skill:

```bash
npx skills add clueso-ai/skills --skill brief-to-launch-video
```

Claude Code via the plugin marketplace:

```
/plugin marketplace add clueso-ai/skills
/plugin install clueso-video-skills@clueso-video-skills
```

Every skill drives the Clueso MCP, so connect it in your agent (for example via claude.ai connectors or your agent's MCP configuration) before running a skill. No other dependency is needed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| animated-explainer-video | 134 | Classic 60-90 second animated explainer: hook, problem, solution, how-it-works and CTA from generated animations and narration. |
| polish-screen-demo | 130 | Turning a raw screen recording into a polished, narrated product demo with trims, zooms, highlights, captions and voiceover. |
| brief-to-launch-video | 129 | Turning a short product brief into a 30-60 second launch-style motion-graphics video. |
| lecture-to-notes | 127 | Turning a long lecture or talk recording into structured, illustrated study notes as a live article. |
| precision-voiceover-sync | 125 | Aligning narration timing to on-screen actions so clicks, reveals and callouts land on the exact word. |
| kinetic-text-video | 125 | Turning a short message, stat or quote into a 20-40 second kinetic-typography video. |
| add-ai-captions | 125 | Auto-transcribing audio into a word-level transcript and building styled, on-brand animated captions. |
| add-animated-captions | 124 | Burning accurate, well-timed captions into a video so it works with the sound off. |
| blur-sensitive-info | 123 | Sweeping a video for emails, names, API keys and customer data and blurring each instance on screen. |
| explain-it-simply | 122 | Turning a complex topic into a short plain-language explainer carried by kinetic typography and shapes. |
| article-to-video | 122 | Converting a help article, blog post or changelog entry into a narrated explainer video. |
| script-to-voiceover | 121 | Turning a plain-text script into AI-narrated voiceover, standalone or attached to existing clips. |
| course-module-video | 121 | Turning a lesson outline or SME notes into an LMS-ready course module with objectives and recaps. |
| apply-brand-colors | 121 | Recoloring every overlay, text element and shape in a video to the brand palette in one pass. |
| highlight-cursor-actions | 120 | Adding brief visual emphasis at each click and selection so viewers never lose the pointer. |
| add-zoom-emphasis | 120 | Adding smooth zoom-ins at the moments that matter, then pulling back out. |

The remaining 74 indexed listings range from 105 to 119 installs.

## Why This Matters for Hermes Agents

Video production is usually a manual, multi-tool job that stalls the moment someone has to export, edit or caption a recording. These skills collapse that into a single MCP the agent can drive end to end, so a Hermes agent can deliver a finished video file rather than a script or a todo list.

The suite is organized by job, not by tool. An agent asked to "make a launch video" reaches for brief-to-launch-video; asked to "clean up my recording" it reaches for polish-screen-demo; asked to "redact the PII" it reaches for blur-sensitive-info. That name-level mapping means the agent picks the right skill without re-reading a manual.

For operators, the range matters too: the catalog covers recurring training, help-doc, localization and social-cutdown work, not just one-off marketing clips. A team that records product demos, support tickets or onboarding sessions can hand the same recordings to different skills and get demos, help articles and training modules back.

## Usage

| You say | What happens |
|---|---|
| "Make an explainer video for our product" | animated-explainer-video builds a 60-90 second hook-to-CTA explainer from generated animations and narration. |
| "Polish this screen recording into a demo" | polish-screen-demo trims dead time, splits steps, adds zooms, captions and a generated voiceover, then exports. |
| "Turn this article into a video" | article-to-video converts the doc into a narrated explainer using only the Clueso MCP. |
| "Blur the customer data in this recording" | blur-sensitive-info finds and blurs emails, names, keys and internal URLs for the full time each is on screen. |
| "Add captions that match our brand" | add-ai-captions transcribes and builds styled, on-brand animated captions synced to the audio. |
| "Turn these release notes into a video" | feature-release-video makes a tiered announcement cut with an animated hook, demo and CTA. |
| "Sync the voiceover to my clicks" | precision-voiceover-sync aligns narration to on-screen actions, hand-tuned moment by moment. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/clueso-ai/skills/main/skills/academy-course-trailer/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| animated-explainer-video | Pass | Pass | Pass |
| polish-screen-demo | Pass | Pass | Pass |
| brief-to-launch-video | Pass | Pass | Warn |
| lecture-to-notes | Pass | Pass | Pass |
| precision-voiceover-sync | Pass | Pass | Pass |
| kinetic-text-video | Pass | Pass | Pass |
| add-ai-captions | Pass | Pass | Pass |
| add-animated-captions | Pass | Pass | Pass |
| blur-sensitive-info | Pass | Pass | Pass |
| explain-it-simply | Pass | Pass | Pass |
| article-to-video | Pass | Pass | Pass |
| script-to-voiceover | Pass | Pass | Pass |
| course-module-video | Pass | Pass | Pass |
| apply-brand-colors | Pass | Pass | Pass |
| highlight-cursor-actions | Pass | Pass | Pass |
| add-zoom-emphasis | Pass | Pass | Pass |
| remove-filler-words | Pass | Pass | Pass |
| fix-pronunciations | Pass | Pass | Pass |
| raw-recording-to-branded-demo | Pass | Pass | Pass |
| feature-release-video | Pass | Pass | Pass |

The sample covers 20 of the 90 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 10,321 combined installs across 90 indexed listings; 32 GitHub stars; Apache-2.0; last pushed 2026-10-07. Counts drift over time.
- Security verdicts cover only 20 of 90 sampled listings; the other 70 are unverified by this snapshot, and brief-to-launch-video carries one Socket Warn.
- Every skill requires the Clueso MCP; there is no local or multi-tool fallback, so an agent without that connection cannot produce video.
- Install counts are spread thin across 90 skills, so individual skills carry little community signal on their own.
- The repo has been quiet since the October 2026 push, so newer Clueso MCP features may outpace the skill guidance.

## Related

- [ai-video-generation - AI Video Production (196K installs)](/hermes/skills/catalog/ai-video-generation-setup)
- [Brag - Launch Video Skill for Agents](/hermes/skills/catalog/brag-launch-video-setup)
- [Ecliptic AI Skills - Beat-Synced Video Editing Setup](/hermes/skills/catalog/ecliptic-ai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect the Clueso MCP before running any skill; the whole suite is Clueso-MCP-only and has no other dependency.
- Install a single skill (for example brief-to-launch-video) to start, then add more as repeat jobs surface rather than pulling all 90 at once.
- The Claude Code plugin marketplace path (`/plugin install clueso-video-skills@clueso-video-skills`) is the fastest route for Claude Code users.
- Pair skills by job: polish-screen-demo first, then blur-sensitive-info and add-ai-captions before you share a recording externally.
- Skills follow a declared frontmatter spec under `spec/SKILL_SPEC.md`, so new skills declare their dependencies in metadata before they ship.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
