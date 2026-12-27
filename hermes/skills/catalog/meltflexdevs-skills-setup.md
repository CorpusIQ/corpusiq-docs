---
title: "MeltFlex Skills - AI Interior Design Setup"
description: "meltflexdevs/skills: 0.5K combined installs across 4 listings; AI interior design skills for photorealistic room redesign and 3D from a photo."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/meltflexdevs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "interior design", "3d", "ai image generation"]
---

# MeltFlex Skills - Setup Guide

**Source:** [meltflexdevs/skills](https://www.skills.sh/meltflexdevs/skills) via skills.sh - 0.5K combined installs across 4 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 27 stars, MIT license, `main` branch, last pushed 2026-12-13, one skill per folder under `skills/` (SKILL.md), plus an MCP server under `mcpb/`, 38 files.
**Category:** AI interior and exterior design (photorealistic redesign, furniture placement, 3D models, website embed)
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

MeltFlex AI skills drive photorealistic interior and exterior design and 3D from a single photo: restyle rooms, place real furniture, swap floors, walls, stairs, doors and windows, redesign kitchens, bathrooms, facades and gardens, then go further to cinematic video walkthroughs, 2D floorplan to 3D model, furniture photo to GLB model, and photo to explorable 3D world.

The skills call the public MeltFlex API directly, so there is nothing extra to install. Each user authenticates with their own API key and every generation is billed to their account credits. The suite works with Claude Code, Hermes, Cursor, Codex, Cline and other agents that load Markdown skills or speak MCP.

## Installation

Pick one install method, then authenticate:

```bash
npx skills add MeltFlexDevs/skills
gh skill install MeltFlexDevs/skills
export MELTFLEX_API_KEY="mf_sk_xxxxxxxxxxxx"
```

Inside Claude Code, use `/plugin marketplace add MeltFlexDevs/skills` then `/plugin install meltflex@meltflex`. The universal fallback is a setup script: `git clone --depth 1 https://github.com/MeltFlexDevs/skills.git`, then `cd skills` and run `./setup`. Agents that prefer tool calls can run the meltflex-mcp server (npm, stdio) with command `npx` and args `-y meltflex-mcp`; for Claude Code, the README's mcp add command is `claude mcp add meltflex` pointing at `npx -y meltflex-mcp`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| meltflex-design | 148 | Photorealistic interior and exterior redesigns from a photo: 16 modes for restyle, staging, decluttering, floors, walls, kitchens and more. |
| meltflex-furniture | 143 | Place specific real furniture or decor products into a room photo, matching their real colors, materials and proportions. |
| meltflex-3d | 130 | 3D output: furniture photo to GLB model, 2D floorplan to 3D model or rendered picture, room photo to explorable 3D world. |
| meltflex-embed | 104 | Put the design tool on your own website as an iframe; no API key needed. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Interior redesign is a natural agent task, but the value is in the loop: a user hands over a single photo and expects a photorealistic result with real products, not a stylized mock. These skills carry that workflow, from the 16 prompt-driven modes of meltflex-design to the credit and polling mechanics of the 3D builds. A Hermes agent gets exact endpoints, mode names and cost per call instead of reverse-engineering the API.

The 3D and video outputs are where the skills earn their keep: long builds answer HTTP 202 plus a poll URL, and meltflex-3d shows how to poll. The embed skill extends the same capability to a merchant's own storefront, with no key on the visitor's side.

## Usage

| You say | What happens |
|---|---|
| "Restyle my living room from this photo" | Loads meltflex-design and applies the restyle mode for a photorealistic redesign. |
| "Stage my empty room with furniture" | Loads meltflex-design in virtual_staging mode. |
| "Place this exact sofa in my room" | Loads meltflex-furniture with the product photo as a reference. |
| "Turn this furniture photo into a 3D model" | Loads meltflex-3d and polls the furniture-3d build. |
| "Let visitors design a room on my shop" | Loads meltflex-embed and installs the iframe with the product feed. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/MeltFlexDevs/skills/main/skills/meltflex-3d/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/MeltFlexDevs/skills/main/skills/meltflex-furniture/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| meltflex-design | Pass | Pass | Pass |
| meltflex-furniture | Pass | Pass | Pass |
| meltflex-3d | Pass | Pass | Pass |
| meltflex-embed | Pass | Pass | Pass |

All 4 indexed listings are sampled, and every scanner cell reads Pass: 12 Pass, 0 Warn and 0 Fail. The skills ship no key; each user supplies their own MELTFLEX_API_KEY, and credits, auth and rate limits are enforced server-side.

## Limitations

- Snapshot data, verified 2026-12-26: 525 combined installs across 4 indexed listings; 27 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- Every generation needs an active paid subscription and spends the user's own credits (10 per image, more for 3D and video).
- The install command uses the MeltFlexDevs casing; the skills.sh source and URL use lowercase meltflexdevs.
- Two listings (meltflex-furniture, meltflex-3d) ship no frontmatter description; their Use For cells are drawn from the README skills table.

## Related

- [Text to CAD Skills - 3D Model and URDF Setup](/hermes/skills/catalog/text-to-cad-skills-setup)
- [Flowful CAD Skill - 3D-Printable Model Setup Guide](/hermes/skills/catalog/flowful-ai-cad-skill-setup)
- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [Reggie VP - Commercial Real Estate Lease Skills Setup](/hermes/skills/catalog/reggiechan74-vp-real-estate-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the key out of the repo; each user's own MELTFLEX_API_KEY spends their credits, so revoke it in settings if it leaks.
- Approve stills at the lite design level before paying for 2K or pro renders.
- For 3D and video, poll the returned URL; builds can take minutes.
- Use the embed skill for merchants so visitors design without an account.
- Check credit balance with the CLI (`meltflex credits`) or the MCP check_credits tool before a batch.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
