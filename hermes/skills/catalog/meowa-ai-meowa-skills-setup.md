---
title: "Meowa Game Assets Skill - Setup Guide"
description: "meowa-ai/meowa-skills: 1.5K combined installs across 1 listing; full-stack game asset toolkit with Godot support."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/meowa-ai-meowa-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "game assets", "godot", "pixel art"]
---

# Meowa Game Assets Skill - Setup Guide

**Source:** [meowa-ai/meowa-skills](https://www.skills.sh/meowa-ai/meowa-skills) via skills.sh - 1.5K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 58 stars, MIT license, `main` branch, last pushed 2026-12-18, one skill at `skills/game-assets/SKILL.md` with a Python API client, offline tools and tutorials (116 files).
**Category:** Game development / asset generation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

The Meowa Game Assets skill is a full-stack game development asset toolkit producing engine-ready assets, with dedicated Godot support. It combines Meowa's cloud AIGC CLI (meowa.py over the /api/v2 API) with bundled free offline workshops, local scripts and production workflow guides. Pixel art, character design and character frame animation are its flagship strengths.

No account is required for the free local tools; cloud AIGC uses a MEOWA_API_KEY from meowa.ai, and new accounts include free trial credits.

## Installation

The README carries no `npx skills` line; it installs via git clone and copy. The skills.sh listing command is:

```bash
npx skills add meowa-ai/meowa-skills
```

The README's clone-and-copy path targets the Codex skills directory:

```bash
git clone https://github.com/Meowa-AI/meowa-skills.git
cd meowa-skills
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills/game-assets"
cp -R skills/game-assets/. "${CODEX_HOME:-$HOME/.codex}/skills/game-assets/"
```

Dependencies are optional and per-tool: Python 3 plus requests and Pillow for the cloud CLI, numpy/scipy/Pillow for normal-map.py, and Node.js 18+ for the offline VFX and SFX workshops. Verify the install with the zero-credit preflight check:

```bash
python3 skills/game-assets/meowa.py check --offline
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| game-assets | 1,518 | Full-stack game asset toolkit: pixel and HD art, character frame animation, Spine 2D, Live2D, UI, maps/tilesets, VFX, SFX and cloud AIGC, with Godot support. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Game asset generation is normally a scattered workflow: one tool for pixel art, another for tilemaps, another for sound effects, another for animation, each with its own CLI and quirks. This skill consolidates them behind one entrypoint with a preflight check, a capability router and per-domain references the agent loads on demand.

The free-offline split matters for cost and reliability. Agents can produce VFX, 405 synthesized sound effects, recolored sprites, normal maps and map previews with no account and no network, then reach for cloud AIGC only when the task needs generated art. The bundled tools are zero-install for the Python utilities and pre-bundled JS engines for VFX and SFX.

The operating rules are also worth copying: a context-budget rule tells the agent to run bundled scripts via CLI rather than reading large non-Markdown files, and the download layer rejects non-HTTPS sources and strips credentials on redirects.

## Usage

| You say | What happens |
|---|---|
| "Generate a pixel-art potion icon" | Runs meowa.py pixel template-generate with a prompt and aspect ratio. |
| "Make a 16-bit coin sound effect" | Runs the sfx CLI to render a synthesized coin effect to a WAV. |
| "Export a frost-nova VFX for Godot" | Runs the vfx CLI with a Godot export flag. |
| "Split this character sprite into layers" | Runs scripts/split-components.py for irregular component splitting. |
| "Recolor this sprite with a game palette" | Runs scripts/palette-remap.py with a 90-palette set. |
| "Check my setup before generating" | Runs meowa.py check --offline to verify dependencies and integrity. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Meowa-AI/meowa-skills/main/skills/game-assets/SKILL.md | head -12
```

After installing, run the free local preflight check to confirm dependencies and package integrity:

```bash
python3 skills/game-assets/meowa.py check --offline
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| game-assets | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. game-assets carries a Pass on the Gen Agent Trust Hub and Socket and a Warn on Snyk; no Fail. The cloud CLI sends requests to Meowa's /api/v2 API using your key, and the skill ships a hardened download layer that rejects non-HTTPS downloads and strips credentials on cross-origin redirects.

## Limitations

- Snapshot data, verified 2026-12-18: 1,518 combined installs across 1 indexed listing; 58 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- Cloud AIGC requires a MEOWA_API_KEY and spends credits; the free local tools need no account and no network.
- normal-map.py needs numpy, scipy and Pillow; the other bundled Python utilities use the standard library only.
- The context-budget rule instructs agents to run bundled scripts via CLI rather than reading large non-Markdown files, which shapes how the skill behaves in a session.
- game-assets carries a Snyk Warn; review the bundled scripts before production use.

## Related

- [SpriteCook Skills - Pixel Art and Game Assets](/hermes/skills/catalog/spritecook-skills-setup)
- [Unity Skills - Game Development Automation Setup](/hermes/skills/catalog/unity-skills-setup)
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run meowa.py check --offline first to verify dependencies and integrity without an account or network.
- Use the free local tools (scripts/, vfx/, sfx/) before spending cloud credits.
- Keep any .env outside the skill folder; on update, replace the whole directory cleanly, never overlay onto an older folder.
- Start capability exploration at references/capability-routing.md and references/model-guide.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
