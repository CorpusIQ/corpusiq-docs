---
title: "Music Skill - Composed Instrumental Music Setup"
description: "owoevan-dev/music-skill: 0.2K combined installs across 1 listing; compose original instrumental music as editable notes on free sampled instruments."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/owoevan-dev-music-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "music production", "audio", "midi"]
---

# Music Skill - Setup Guide

**Source:** [owoevan-dev/music-skill](https://www.skills.sh/owoevan-dev/music-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 476 stars, MIT license, `main` branch, last pushed 2026-12-18, one skill at `skills/music-production/SKILL.md` with a large `references/` set and a `scripts/musiclib/` Python library (352 files).
**Category:** Music production and audio composition
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

music-skill is a complete music production system that an agent runs. It writes original instrumental music as editable notes, checks the score, performs it on free sampled instruments and synthesizers, renders it, mixes it and masters it to MIDI, stems, an MP3 and seamless game loops. No audio-generation model is involved, so every note can be changed and re-rendered.

The system spans composition (piano, orchestral, rock, jazz, electronic, lo-fi, game and anime music), 31 sampled sound banks plus Surge XT with 3,008 patches, performance modeling with player-like timing and dynamics, and mixing with buses, reverbs, sidechain and delays. From version 0.14 it is extensible with plugins, your own VST3 instruments and SFZ libraries.

## Installation

In Claude Code, install as a plugin (`/plugin marketplace add owoevan-dev/music-skill` then `/plugin install music-skill@music-skill`); in the Codex CLI use `codex plugin marketplace add owoevan-dev/music-skill` then `codex plugin add music-skill@music-skill`. For other agents:

```bash
npx skills add owoevan-dev/music-skill
```

Then set up the renderer and sound banks once per machine (about 4 GB of downloads, about five minutes on the test machine). The setup needs Python 3.10+ with NumPy; on Linux and macOS a virtual environment keeps NumPy apart from the system Python:

```bash
python3 -m venv .venv && . .venv/bin/activate
python -m pip install -r skills/music-production/requirements.txt
python skills/music-production/scripts/bootstrap.py --system --runtime <folder>/.runtime --config <folder>/local-config.json
python skills/music-production/scripts/fetch_soundbanks.py --config <folder>/local-config.json --runtime <folder>/.runtime --output <folder>/local-config.studio.json
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| music-production | 237 | Write, check, perform, render, mix and master original instrumental music as editable notes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Text-to-music models hand back an audio file you cannot edit. This skill hands back a project: the score with every note, the MIDI, a stem per part and the rendered audio, so a single note can be changed and re-rendered with the rest coming from the cache. For an agent scoring a game, video or ad, that editability is the difference between a one-shot and an iteration loop.

The pipeline is honest about what the agent can and cannot judge. It writes a plan first, then runs `review` to read the score against the plan and turn each deviation into a written decision, and `analyze` to measure loudness and spectrum. The agent never claims it listened; the numbers point at problems and a person judges the result.

For builders, the extensibility matters: plugins, VST3 instruments and SFZ libraries can be added, and every downloaded sound bank is pinned and hash-checked. The skill runs entirely on your machine and sends nothing back, which is a strong privacy posture for a creative tool.

## Usage

| You say | What happens |
|---|---|
| "Write a one-minute looping town theme for my RPG" | Composes for recorder, harp and light strings and renders a looping file with loop points. |
| "Make an anime-opening-style track in TV size" | Writes a guitar band with a piano melody at TV-size length. |
| "The chorus melody in bar 33 is too busy" | Changes the note and re-renders, reusing cached parts that did not change. |
| "Send me the MIDI and the stems too" | Exports MIDI plus a stem per part alongside the MP3. |
| "What changed from the last version?" | Runs `compare` to report which parts, stems and reverbs changed. |
| "Make a piano-roll video of the piece" | Runs `studio.py video` to render a scrolling piano roll under the master. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/owoevan-dev/music-skill/main/skills/music-production/SKILL.md | head -5
```

After installing, confirm the Python environment resolves by running the skill's self-check, then run `python skills/music-production/scripts/selfcheck.py` to verify the renderer and banks are in place.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| music-production | Fail | Pass | Pass |

The single sampled skill carries a Fail on the Gen Agent Trust Hub and a Pass on Socket and Snyk. The skill runs its own Python scripts, FluidSynth, FFmpeg and, if installed, Surge XT on your machine, and a plugin enabled to run code (`plugin enable --code`) runs with your rights, so install plugins only from authors you trust.

## Limitations

- Snapshot data, verified 2026-12-18: 237 combined installs across 1 indexed listing; 476 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The skill carries a Gen Agent Trust Hub Fail; treat it as community code pending your own review before production use.
- It does not sing or write lyrics, and it is instrumental music only for now.
- The setup is heavy: about 4 GB of downloads and a few minutes, with Surge XT and 3,008 patches adding more.
- The agent cannot hear; `review` and `analyze` find problems, but whether the music sounds good is for a person to judge.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Prismic Skills - Headless CMS Agent Skill Setup](/hermes/skills/catalog/prismicio-skills-setup)
- [Scenario Labs Skills - Custom Model Training Setup](/hermes/skills/catalog/scenario-labs-skills-setup)
- [UX Pilot Frontend Design Skill - Design UI Before Code](/hermes/skills/catalog/uxpilot-frontend-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the self-check (`python skills/music-production/scripts/selfcheck.py`) after setup to confirm the renderer and sound banks are in place before composing.
- Give the agent constraints in plain words (style, instruments, length, loop points) and let the skill's plan fill in what you leave open.
- Use `compare` after every revision so you can see exactly what changed instead of re-listening to the whole piece.
- Start with `--tier lite` sound banks if disk space is tight; the lite editions are lossy copies offered to save space.
- Install plugins only from authors you trust, since a plugin enabled to run code executes with your own rights and no sandbox.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
