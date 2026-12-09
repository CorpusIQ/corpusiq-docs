---
title: "Motionmaxxing - Motion Graphics Polish for AI Video"
description: "tejashmakwana/motionmaxxing: 1.2K combined installs across 1 indexed listing; turns AI slop videos into films that look made by a motion designer."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tejashmakwana-motionmaxxing-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "video", "animation"]
---

# Motionmaxxing - Setup Guide

**Source:** [tejashmakwana/motionmaxxing](https://www.skills.sh/tejashmakwana/motionmaxxing) via skills.sh - 1.2K combined installs across 1 indexed listing; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [tejashmakwana/motionmaxxing](https://github.com/tejashmakwana/motionmaxxing), 2,044 stars, Apache-2.0 license, branch main, last pushed 2026-10-06, not archived. The SKILL.md sits at the repo root, with references/ (one craft topic per file), runtime/ (motion.js, hero3d, native-ui, vendored GSAP and Three.js), scripts/ (the toolbox), templates/film.html, examples/, library/moments.jsonl and an install.sh.

**Category:** Motion-graphics direction and polish for AI-generated video.

**Quality Tier:** 🟢 Green. 3 Pass, 0 Warn, 0 Fail across 1 sampled skill; the single listing passes all three auditors.

motionmaxxing is an agent skill that turns AI slop videos into films that look made by a motion designer. Its own framing is looksmaxxing for motion graphics: give it a website and it captures the brand, finds an idea only that brand could own, builds a world for it, and animates with timing measured frame by frame from 53 professional motion moments, then renders the film and reviews it with scripts instead of self-certifying. It makes launch films, product promos, brand stings and kinetic-type pieces, and runs in Claude Code and any agent that reads a SKILL.md folder; everything renders locally from plain HTML.

The measured foundation: about 4,300 distinct moves and 12 measured eases decoded from 53 frame-accurate professional moments, distilled into about 150 designer rules; a slop autopsy that ranked 25 default AI-video patterns; and six gates (G0-G5) that must pass before a film is done. It is a single listing with 1,184 installs.

## Installation

Requirements: Node 22+, Python 3, ffmpeg and Google Chrome. Optional: an ElevenLabs key for voice, sound effects and music, and the Codex CLI with image generation for surface plates.

```bash
git clone https://github.com/Tejashmakwana/motionmaxxing ~/.claude/skills/motionmaxxing
bash ~/.claude/skills/motionmaxxing/install.sh        # checks requirements; installs nothing system-wide
```

Or, from a checkout elsewhere, ./install.sh links it into ~/.claude/skills/motionmaxxing. Flags: --dir PATH for another skills folder, --copy to copy instead of symlink, --force to replace an existing install. For other agents, point any agent that reads a SKILL.md folder at it and give it shell access; the scripts need node, python3 and ffmpeg on the path. Check the machine first:

```bash
bash scripts/providers.sh        # JSON: chrome, ffmpeg, key, codex, disk. Never installs anything.
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| motionmaxxing | 1,184 | Direct and build professional motion-graphics films (launch videos, promos, stings, kinetic type) that read as made by a senior motion designer. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

motionmaxxing is notable for replacing opinion with measurement: it decodes about 4,300 moves and 12 eases from 53 frame-accurate professional moments, then encodes the findings as gates an agent must pass rather than vibes it is told to trust. The gates are scripted where possible: look.py computes G0, G2 and G3, lint.mjs computes G5 (page chrome), and G1 and G4 are explicitly by eye, which the skill requires the agent to admit rather than estimate. The page-chrome lint is a directly reusable slop detector: corner labels, counters, timecodes, progress bars and vibe-coded UI cards are the strongest signal that no one decided anything. The seek-safe runtime, where every frame is a pure function of time, is a pattern worth copying for deterministic rendering and regression testing. And the honest NOTE.md requirement, quoting gate numbers instead of self-certifying, is the same verification discipline the Hermes catalog itself asks for.

## Usage

| You say | What happens |
|---|---|
| Make a 20s launch film for example.com | The skill captures the brand, finds an idea, storyboards, builds and renders the film. |
| Make a 6-second kinetic-type sting for our brand | It builds a short kinetic-type piece with real 3D on the mark. |
| Rate this draft.mp4 and fix it | It runs the G0-G5 gates, reports slop, mid or maxxed, and fixes the failures. |
| Run the page-chrome lint | lint.mjs fails gate G5 on corner labels, counters, timecodes and vibe-coded UI cards. |
| What does this machine have? | providers.sh reports Chrome, ffmpeg, keys and disk without installing anything. |
| Add a voice-over | voice.py writes and voices the script (needs an ElevenLabs key), then sync.mjs aligns it to frames. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/tejashmakwana/motionmaxxing/main/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/tejashmakwana/motionmaxxing
```

The SKILL.md and the skills.sh source page both resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| motionmaxxing | Pass | Pass | Pass |

The single sampled listing passes all three auditors. 1 of 1 listings sampled. Note that the bundled third-party components keep their own licenses: GSAP is under the GreenSock Standard License, which is not open source; Three.js, opentype.js and Inter ship under their own terms (see NOTICE).

## Limitations

- Snapshot data, verified December 8, 2026: 1,184 combined installs across 1 indexed listing; 2,044 GitHub stars; Apache-2.0 license; last pushed 2026-10-06. Counts drift over time.
- Early release: the author states it has been tested on their machine and a handful of briefs, not widely.
- The page-chrome lint cannot see text inside a canvas or an image, and gates G1 and G4 are judged by eye, not scripted.
- Voice and music need an ElevenLabs key; some films are better silent.
- Bundled GSAP is under the GreenSock Standard License (not open source); Three.js, opentype.js and Inter keep their own licenses. See NOTICE.
- WebGL renders run at about 7-11 fps, and the sound-effect normalizer can corrupt very short clips.

## Related

- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Huashu Motion - Launch Film Production Setup](/hermes/skills/catalog/huashu-motion-setup)
- [OpenFilm - AI Video Agent for Coding Agents Setup](/hermes/skills/catalog/openfilm-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run bash scripts/providers.sh first; it reports what the machine has and never installs anything.
- Build the hero moment first and render stills before building the rest; fix the idea or staging if it does not read at speed.
- Quote the G0-G5 numbers from look.py and lint.mjs in NOTE.md; the skill never self-certifies.
- Use --copy instead of the default symlink if your skills directory is versioned or synced.
- Treat the page-chrome lint as a lead, not a verdict: it cannot see text inside an image or canvas.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
