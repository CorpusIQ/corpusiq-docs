---
title: "Claude Video Skills - Motion Graphics Film Setup"
description: "neelshah1810/claude-video-skills: 0.7K combined installs across 11 listings; prompt-to-film motion-graphics videos as HTML plus MP4."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/neelshah1810-claude-video-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "video", "motion graphics", "mp4"]
---

# Claude Video Skills - Setup Guide

**Source:** [neelshah1810/claude-video-skills](https://www.skills.sh/neelshah1810/claude-video-skills) via skills.sh - 0.7K combined installs across 11 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 44 stars, MIT license, `main` branch, last pushed 2026-10-03, 11 self-contained skills at the repo root, each with scripts, templates and examples (148 files).
**Category:** Motion-graphics video generation (HTML plus MP4) from prompts
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 28 Pass, 5 Warn, 0 Fail.

Claude Video Skills turns Claude into a video studio: ask in plain words and it produces a finished motion-graphics film as a self-contained HTML file plus a ready-to-share MP4, with kinetic typography, animated product UI, charts and a synthesized score cut on the beat. There is no video editor or timeline to learn; each skill is a single SKILL.md that holds its playbook, a complete starter film and the whole toolkit embedded in its appendix.

Before it builds, the agent writes a brief, concept, storyboards and a beat sheet; after it builds, it verifies every frame and the audio in a scored director's review. Eleven skills cover launch films, explainers, product walkthroughs, tutorials, social ads, feature updates, data stories, brand films, event promos, testimonials and a general motion-film skill. Every skill takes four creative dials (creativity, typography, animation, motion) that change how much craft is applied, never the facts.

## Installation

The repo's README carries no `npx skills` line; it installs by cloning and copying a skill folder. The skills.sh listing command is:

```bash
npx skills add neelshah1810/claude-video-skills
```

For Claude Code, copy a skill into the skills folder (one file is enough; a whole folder works too):

```bash
git clone https://github.com/Neelshah1810/Claude-Video-Skills
mkdir -p ~/.claude/skills
cp -R Claude-Video-Skills/event-promo ~/.claude/skills/
```

To install all 11 at once, loop over every folder that contains a SKILL.md. In the Claude app, download a SKILL.md and upload it under Skills, or drop a .zip of the whole folder. Skills need code execution enabled.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| social-ad | 68 | Vertical Reels, TikTok and Shorts ads and posts (1080x1920) with a hook in the first second. |
| motion-film | 68 | General-purpose motion-graphics video: title sequences, promos, kinetic typography. |
| explainer-video | 66 | How-it-works and what-is-X explainers, process and concept videos. |
| brand-film | 65 | Manifestos, mission and values films, rebrands and logo stings. |
| tutorial-video | 64 | Step-by-step how-tos, help-centre videos and training. |
| product-walkthrough | 64 | Product tours, demos, onboarding and screen tours. |
| testimonial-video | 64 | Customer quotes, case studies, social proof and logo walls. |
| launch-film | 63 | Product, feature and company launches, announcements and teasers. |
| feature-update | 63 | What's-new, release notes and changelog videos. |
| event-promo | 63 | Conferences, webinars, meetups, launches and countdowns. |
| data-story | 63 | Year-in-review, wrapped, KPI and impact reports, investor updates. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Video requests are where agents usually hand back a script or a storyboard and stop. These skills carry the work all the way to a rendered MP4: every frame a pure function of time, fonts and images inlined, the music synthesized in the page, and a verification pass that sweeps the timeline for errors, blank frames and dead holds before hand-off.

The craft is in the dials, not the model. Each skill exposes four knobs (creativity, typography, animation, motion) that map to specific, documentable changes, and the director's review scores the finished film so it does not look AI-generated. That is a rare, explicit anti-slop loop in a generation pipeline.

For a Hermes builder the single-file design is the lesson worth copying: one SKILL.md is fully self-contained, with the starter film and toolkit embedded, so an install is one file and never drifts from the repo's templates.

## Usage

| You say | What happens |
|---|---|
| "Make a 30-second launch video for our invoicing app" | launch-film writes a brief and beat sheet, builds the film and verifies it frame by frame. |
| "Turn this year's numbers into a data story" | data-story builds counters, growing bars and drawing lines from real data with a synthesized score. |
| "Make a vertical Reel for our new drop" | social-ad produces a 1080x1920 film with a first-second hook and burned-in captions. |
| "How-to video: turn on two-step sign-in" | tutorial-video rebuilds the UI in HTML/CSS with a cursor, spotlights and keycap overlays. |
| "Add a voiceover" | The agent writes a caption-by-caption script, then syncs your MP3 with vo_timing.py and ducks the score. |
| "At 0:12, make the headline bigger" | The film is edited surgically and re-verified, since each frame is a function of time. |

## Verification

Confirm a skill file exists on the `main` branch before installing (note the repo uses capital letters in the path):

```bash
curl -fsSL https://raw.githubusercontent.com/Neelshah1810/Claude-Video-Skills/main/motion-film/SKILL.md | head -12
```

To export an MP4, the agent runs `python verify.py film.html mp4`, which needs Python 3 (websocket-client, pillow, numpy), Chrome or Edge, and FFmpeg. Add --scale 2 for 4K or 60 for 60 fps.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| social-ad | Pass | Pass | Warn |
| motion-film | Pass | Pass | Pass |
| explainer-video | Pass | Pass | Warn |
| brand-film | Pass | Pass | Pass |
| tutorial-video | Pass | Pass | Warn |
| product-walkthrough | Pass | Pass | Warn |
| testimonial-video | Pass | Pass | Pass |
| launch-film | Pass | Pass | Warn |
| feature-update | Pass | Pass | Pass |
| event-promo | Pass | Pass | Pass |
| data-story | Pass | Pass | Pass |

The sample covers all 11 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; five carry a Snyk Warn and none fail. The skills run Python verification and export scripts and call headless Chrome, so review the scripts folder before trusting a film with external content.

## Limitations

- Snapshot data, verified 2026-12-22: 711 combined installs across 11 indexed listings; 44 GitHub stars; MIT license; last pushed 2026-10-03. Counts drift over time.
- Films work best with Claude Opus 5.5; weaker models still build films but with less craft.
- Export needs Python 3, Chrome or Edge, and FFmpeg; watching only needs a browser.
- Voiceover is optional and needs no API key, but the MP3 is made externally (ElevenLabs or another tool) and pasted back.
- The repo is an independent community project, not affiliated with or endorsed by Anthropic.

## Related

- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [iArt Ad Video Skills - Ad Creative and Launch Films Setup](/hermes/skills/catalog/iart-ad-video-skills-setup)
- [Explainer Video Skills - Script to Render Setup](/hermes/skills/catalog/explainer-video-skills-setup)
- [Vibe Building Skills - Design and Marketing Setup Guide](/hermes/skills/catalog/sanky369-vibe-building-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set the four dials explicitly (--creativity, --typography, --animation, --motion); any dial you leave unset defaults to medium.
- Ask for the HTML and the MP4 both when you are unsure; the HTML stays editable and the MP4 is for sharing.
- Keep one SKILL.md install identical to the repo by copying from templates/ or scripts/ rather than hand-editing the appendix.
- Use --motion:high for a full motion system (morphs, parallax, particles); a specific dial overrides --all.
- Share a brand guide, logo and site, and the agent designs to them; brand always overrides the style presets.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
