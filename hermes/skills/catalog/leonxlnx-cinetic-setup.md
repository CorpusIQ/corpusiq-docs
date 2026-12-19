---
title: "Cinetic Skills - Motion Design for Coding Agents Setup"
description: "leonxlnx/cinetic: 5.4K combined installs across 2 listings; launch films and motion design from code, directed by your coding agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/leonxlnx-cinetic-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "motion design", "video", "remotion", "animation"]
---

# Cinetic Skills - Setup Guide

**Source:** [leonxlnx/cinetic](https://www.skills.sh/leonxlnx/cinetic) via skills.sh - 5.4K combined installs across 2 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 4,235 stars, MIT license, `main` branch, last pushed 2026-12-16, two skills at `skills/cinetic/SKILL.md` and `skills/cinetic-studio/SKILL.md` with a Remotion kit under `skills/cinetic/kit/` (449 files).
**Category:** Motion design / video generation from code
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 3 Warn, 0 Fail.

Cinetic is a motion design skill suite for coding agents from Leonxlnx. Cinetic Studio writes the script, animates the artwork, cuts to music and checks the export; the cinetic skill directs, animates, scores and reviews films with the bundled Cinetic Remotion kit. Both listings turn a short brief into an editable film plus the code that generated it.

The kit is the heavy part: a Remotion project with camera moves, many compositing effects, kinetic type, UI and object animations, plus a sound and music catalog. The default output is 1920 by 1080 at 60 fps, and local rendering uses Python 3.10+ with FFmpeg.

## Installation

The standalone Studio skill installs with a target flag:

```bash
npx skills add Leonxlnx/cinetic --skill cinetic-studio
```

Both Codex and Claude Code plugin installs bundle Studio and the Remotion kit. For Codex CLI:

```bash
codex plugin marketplace add Leonxlnx/cinetic
codex plugin add cinetic@cinetic
```

For Claude Code, run these one at a time inside the agent:

```text
/plugin marketplace add Leonxlnx/cinetic
/plugin install cinetic@cinetic
```

For local rendering the bundled tools need Python 3.10+ and FFmpeg with libx264 and ffprobe; install the Python dependencies in the film project's environment:

```bash
python -m pip install numpy scipy skia-python uharfbuzz opencv-python-headless
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cinetic | 4,066 | Directing, animating, scoring and reviewing films with the Cinetic Remotion kit for React and Remotion video work. |
| cinetic-studio | 1,297 | Creating and delivering launch ads, feature films, motion graphics, animated UI and kinetic typography from a brief. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Video is usually a hand-built asset, but Cinetic makes it a code artifact your agent can regenerate. A launch film, an explainer or an animated product demo is a brief plus a render, not a manual timeline, so copy changes, palette swaps and new captions are one edit away instead of a re-cut.

The two listings split cleanly by intent. cinetic is the lower-level director for existing Remotion projects and the Cinetic 2 motion library; cinetic-studio is the producer that takes a brief end to end and checks the export. An agent that knows both can decide whether to build from the kit or run the full studio pipeline.

For a Hermes agent the interesting property is reversibility: the deliverable is the film and the code that changed it. Reviews, versions and re-renders then fit the same loop as any other code task, and a change is a commit rather than a fresh production job.

## Usage

| You say | What happens |
|---|---|
| "Make a 20-second launch film for our page editor" | cinetic-studio writes the script, animates artwork, cuts to music and delivers an export with editable source. |
| "Explain why we do not see an eclipse every month, without sound" | cinetic-studio builds a visual explainer that needs no audio to land. |
| "Change one word in this film and re-render" | The agent edits the film source and renders a frame or the full cut to check the change. |
| "Animate this React component into a product demo" | cinetic directs the Remotion kit to build the scene from the motion library. |
| "Add a music bed that matches this picture" | The agent uses the local listening room to match levels and switch tracks against the picture. |
| "Review this cut before we ship it" | cinetic-studio runs pace review, side-by-side playback and export checks, then reports weak seconds. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Leonxlnx/cinetic/main/skills/cinetic/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/Leonxlnx/cinetic/main/skills/cinetic-studio/SKILL.md | head -20
```

After install, render a silent test and a contact sheet to confirm the renderer works:

```bash
python skills/cinetic-studio/scripts/fx_preview.py --sheet out/FX.png --movie out/FX.mp4
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cinetic | Pass | Warn | Warn |
| cinetic-studio | Pass | Pass | Warn |

Both listings Pass the Gen Agent Trust Hub. cinetic carries Socket and Snyk Warn findings, and cinetic-studio carries a single Snyk Warn; there are no Fails in the sample. The bundled Python tools render locally, so review the scripts before running them against untrusted media.

## Limitations

- Snapshot data, verified 2026-12-18: 5,363 combined installs across 2 indexed listings; 4,235 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- Local rendering needs Python 3.10+ and FFmpeg with libx264 and ffprobe; without them the direction guides work with your own renderer but the bundled tools do not run.
- The Remotion kit is large (hundreds of motion, effect and type components); the first render pulls and installs dependencies before producing anything.
- The Studio sound catalog links to recordings under their own terms; check each recording's license and include required credits in the film.
- Both listings carry Warn findings on Socket or Snyk; the launch film and its third-party assets are separate from the skill package.

## Related

- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup)
- [Huashu Motion - Launch Film Production Setup](/hermes/skills/catalog/huashu-motion-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the README brief templates rather than a blank prompt; a short brief with an optional video reference is the intended entry point.
- Render a single frame to check palettes and word changes before committing to a full export.
- Use `fx_preview.py --sheet` to produce a contact sheet and `tempo.py` to read the pace of a rough cut.
- Ask for the default 1920 by 1080 at 60 fps unless the brief specifies another size or running time.
- Keep the film source next to the export so the next edit is a code change, not a re-cut.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
