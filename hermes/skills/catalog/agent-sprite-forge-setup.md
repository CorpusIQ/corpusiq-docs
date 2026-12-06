---
title: "Agent Sprite Forge - 2D Game Art Generation Setup"
description: "0x0funky/agent-sprite-forge: 1,688 installs across 5 listings; skills that generate 2D sprites, maps and animated frames from prompts, game-ready."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agent-sprite-forge-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "game art", "sprites", "generative media"]
---

# Agent Sprite Forge - Setup Guide

**Source:** [0x0funky/agent-sprite-forge](https://www.skills.sh/0x0funky/agent-sprite-forge) via skills.sh - 1.7K combined installs across 5 indexed listings; first seen 2026-12-06 (morning sweep).

**GitHub:** [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge), 6,542 stars, MIT license, branch main, last pushed 2026-12-05, not archived. Five SKILL.md files under skills/, backed by Python tooling (route_media.py, forge_doctor.py, fx scripts) for image and video generation.

**Category:** Generative Game Art Skills - 2D sprites, maps, character animation and code-drawn art from prompts.

**Quality Tier:** 🟠 Orange - the trust scanner flags one Fail cell (generate2dmedia) while Socket and Snyk stay clean, so treat the art-route layer with review.

This is one of the most-starred publishers in the batch, and it is a focused toolchain rather than a prompt dump: five skills that split the work of producing game art an engine can actually consume. `generate2dsprite` makes game-ready characters, creatures, props, icons and FX as master stills, sprite sheets or animation clips, then keys, slices, registers, scales and exports them for Aseprite, Godot or an engine. `generate2dmap` plans and builds maps and scenes with collision, navigation and reachability checks, a playable HTML preview and export to Tiled, Godot 4 or LDtk. `video2dsprite` turns one approved master still into a whole animated sprite set, one image-to-video clip per action.

The clever part is the route layer. `generate2dmedia` owns `route_media.py`, the single command that generates an image or clip either through a paid provider API (OpenAI, Gemini, xAI, BytePlus, fal.ai) when a key is configured, or through your own signed-in Codex, Antigravity or Grok CLI, and prints one JSON line with the route, artifact, sha256 and cost estimate. `codeart2d` is the explicit-only last resort that draws art from code with no image model. The design is deliberate: image generation is the default, code-drawn art is never the default, and every result is disclosed as code-drawn when it is. The 6,542 stars suggest this is a well-known project in the agent game-dev space.

## Installation

```bash
# As a Claude Code plugin
claude plugin install agent-sprite-forge@agent-sprite-forge

# Python dependencies and the skills installer from a clone
python -m pip install "numpy>=1.26" "Pillow>=10.1" "scipy>=1.11"
python tools/install_skills.py --apply --host codex

# Or add the skills through skills.sh
npx skills add 0x0funky/agent-sprite-forge
```

`--host codex` writes to ~/.codex/skills; `--host grok` to ~/.grok/skills, `--host agents` to ~/.agents/skills, and `--dest` to any folder. Video needs ffmpeg 5.1+ on PATH. Start a new agent session so the skills load.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| generate2dsprite | 544 | Make game-ready characters, creatures, props, icons and FX as stills, sheets or animation clips. |
| generate2dmap | 433 | Build maps and scenes with collision, navigation checks, a preview and Tiled, Godot or LDtk export. |
| video2dsprite | 284 | Turn one approved master still into a full animated sprite set, one clip per action. |
| generate2dmedia | 217 | The art-route layer: generate an image or clip through a provider API or a signed-in CLI. |
| codeart2d | 210 | Draw pixel or vector game art from code with no image model, as an explicit last resort. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Most "make me a sprite" agent flows produce a pretty PNG that no engine can use. This suite is built around the packaging step: frames keyed, registered to a master, palette-exact, exported with engine metadata and a JS runtime. That is the difference between a concept and an asset. The route layer is the other useful idea, because it degrades gracefully: with no API key it falls back to a signed-in local CLI, and only when nothing is available does it resort to code-drawn art, which it refuses to call by default. For a team building game or interactive work with an agent, this is a grounded production path rather than a one-shot prompt. The caveat is setup weight: Python dependencies, optional ffmpeg, and a route decision. The single Trust Hub Fail on the route layer is worth a look before wiring paid keys.

## Usage

| You say | What happens |
|---|---|
| "Generate a sprite sheet for this character" | generate2dsprite plans, generates, keys, slices and exports frames for an engine. |
| "Make a top-down map with collision" | generate2dmap builds the map data and art, with a playable preview and engine export. |
| "Animate this master still into a full set" | video2dsprite generates one clip per action and packages fixed-canvas frames. |
| "Which image route will run?" | generate2dmedia route_media.py resolve reports the route and cost estimate. |
| "Draw this prop from code, no image model" | codeart2d draws it and discloses the result as code-drawn. |
| "Check my keys and routes" | forge_doctor.py lists configured providers and the resolved order. |

## Verification

```bash
# Confirm the skills landed
ls ~/.codex/skills/ | grep -E 'generate2d|codeart'
# Read the route-layer contract before wiring keys
curl -s https://raw.githubusercontent.com/0x0funky/agent-sprite-forge/main/skills/generate2dmedia/SKILL.md | head -n 12
# Show which routes are available
python "skills/generate2dmedia/scripts/route_media.py" resolve --kind image
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| generate2dsprite | Pass | Pass | Warn |
| generate2dmap | Pass | Warn | Pass |
| video2dsprite | Pass | Pass | Pass |
| generate2dmedia | Fail | Pass | Pass |
| codeart2d | Pass | Warn | Pass |

Of the 15 sampled cells, 11 are Pass, 3 are Warn, and 1 is Fail (generate2dmedia, Trust Hub).

## Limitations

- Snapshot data, verified 2026-12-06: 1,688 combined installs across 5 indexed listings; 6,542 GitHub stars; MIT; last pushed 2026-12-05. Counts drift over time.
- Paid API routes spend real money; the route_media.py JSON line reports a cost estimate, and a moderation refusal or a possibly-charged outcome is never retried on another route.
- Video work needs ffmpeg 5.1+ on PATH and a signed-in CLI route if no API key is configured.
- The art-route layer carries one Trust Hub Fail cell; review it before wiring provider keys.
- Code-drawn art (codeart2d) is a last resort and the skill always discloses the result as code-drawn.

## Related

- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run forge_doctor.py first; knowing which routes exist saves a wasted generation.
- Approve one master still per character before generating actions; video2dsprite works from that still.
- Treat the route JSON line as the source of truth for cost before a batch; do not assume a free route.
- Export straight to your engine (Aseprite, Godot, LDtk) instead of hand-repacking frames.
- Keep codeart2d for the cases where no image route exists; it is honest about being code-drawn.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
