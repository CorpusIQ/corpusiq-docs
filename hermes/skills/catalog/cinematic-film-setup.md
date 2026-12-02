---
title: "Cinematic Skill - Code-Built Film Production Setup"
description: "moh4696/cinematic-skill: 2.7K combined installs across 1 indexed listing, agent skill for narrated cinematic films built entirely from code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cinematic-film-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "cinematic", "video", "film"]
---

# Cinematic Skill - Setup Guide

**Source:** [moh4696/cinematic-skill](https://skills.sh/moh4696/cinematic-skill) via skills.sh - 2.7K combined installs across 1 indexed listing

**GitHub:** [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill), 1,253 stars, MIT license, branch main, last pushed 2026-11-09, not archived.

**Category:** Code-built cinematic film production for agents

**Quality Tier:** 🟡 Yellow - the single sampled skill carries Warn verdicts from all three scanners, with no Fail.

moh4696/cinematic-skill makes narrated cinematic films entirely from code, on any subject. One continuous camera glides over a designed world of photos, documents, cards and maps with routes and big numbers, with every stamp, highlight and number landing on the narrator's word, then sound effects, an optional score and burned-in captions. It suits documentaries and history, product launches, brand and founder stories, science and tech explainers, biographies and true crime.

The skill is harness-agnostic: it installs for Claude Code, Codex, Cursor, Gemini CLI and OpenCode through npx skills. Every frame is drawn by code (Skia in Python), not generated video, so a film renders the same each time, changes are cheap, and a new voice re-times the whole film by itself.

## Installation

```bash
npx skills add Moh4696/cinematic-skill
```

That uses the `npx skills` CLI (Node 22.20+), which installs the skill for Claude Code, Codex, Cursor, Gemini CLI, OpenCode and more. Start a new agent session afterwards. A shell installer is also documented for skipping Node: `curl -fsSL https://raw.githubusercontent.com/Moh4696/cinematic-skill/main/install.sh | bash`, which clones to `~/.cinematic-skill` and links the skill into every coding agent it finds.

Then install what the scripts use:

```bash
pip install -r requirements.txt
```

This pulls skia-python, numpy and pillow (scipy optional). ffmpeg must be on your PATH, and the skill's `check_setup.py` confirms everything and reports what is missing.

## What It Provides

| Skill | Installs |
|---|---|
| cinematic-film | 2,662 |

All 1 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This is a full media production pipeline compressed into a single agent skill: script, voiceover, image sourcing with licence tracking, scene layout, sound mix and a memory-aware parallel render are all driven by the agent rather than by a template tool. Because every frame is drawn in code, output is deterministic and revisions are cheap, and a re-recorded voice re-times the whole film automatically. The pipeline refuses non-free images, records each image's licence and writes credits.md for every project, a useful guard for any agent that publishes video. For Hermes agents the skill is a drop-in for "make a cinematic video about", "documentary about" and "turn a story into a video" requests, and its scripts are plain Python that can be read before running.

## Usage

| You say | What happens |
|---|---|
| "Make a 90 second documentary about the Wright brothers" | the agent writes the script, records a voice, finds public-domain photos with their licences and builds one continuous camera move over a single designed world |
| "Turn this story into a video for YouTube" | the agent researches and fact-checks the script, then stops for your approval on the beat table before building the scene |
| "Explainer video for how coffee is made" | the starter explainer look places four cards (Grow, Pick, Roast, Brew) joined by arrows with rolling counters |
| "Launch film for our new product" | your own product shots and photos are placed on a studio look with big type and highlights |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/Moh4696/cinematic-skill/main/skills/cinematic-film/SKILL.md
```

## Security

skills.sh verdicts for the sampled skill (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cinematic-film | Warn | Warn | Warn |

The single sampled skill carries a Warn from all three scanners and no Fail.

## Limitations

- Snapshot data, verified 2026-12-02: 2,662 combined installs across 1 indexed listings; 1,253 GitHub stars; MIT license; last pushed 2026-11-09. Counts drift over time.
- It is a single-skill suite with no sibling skills to hand off to, so the pipeline is all or nothing rather than composable.
- The README is in English and the install spans a Node CLI (npx skills, Node 22.20+) plus a Python requirements file (skia-python, numpy, pillow) and a system ffmpeg, so a partial install can fail at render time.
- Image licences are recorded per file and non-free files are refused, but the final voice can be any TTS or a person, so voice licence terms remain the user's to check.

## Related

- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Every frame is drawn by code, so a re-recorded voice re-times the whole film by itself; revise cheaply instead of re-rendering.
- Run check_setup.py before the first render to confirm skia-python, numpy, pillow and ffmpeg are present.
- Start from the worked example: `python3 new_project.py ~/wright --example` builds the Twelve Seconds documentary.
- The agent stops for approval after the beat table, the look and a 30 second draft; review each before it proceeds.
- Confirm credits.md before publishing; it records the licence of every image the film uses.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
