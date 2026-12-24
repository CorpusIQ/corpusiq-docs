---
title: "Nano Banana 2 Skill - Gemini Image CLI Setup"
description: "kingbootoshi/nano-banana-2-skill: 0.7K combined installs across 1 listing; an AI image generation CLI powered by Gemini 3 Pro with transparency."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kingbootoshi-nano-banana-2-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "gemini", "cli", "game assets"]
---

# Nano Banana 2 Skill - Setup Guide

**Source:** [kingbootoshi/nano-banana-2-skill](https://www.skills.sh/kingbootoshi/nano-banana-2-skill) via skills.sh - 0.7K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 429 stars, MIT license, `main` branch, last pushed 2026-10-31, a skill under `plugins/nano-banana/skills/nano-banana/SKILL.md` plus a CLI in `src/cli.ts`, 10 files.
**Category:** AI image generation (Gemini-powered CLI with transparency, reference images and style transfer)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

kingbootoshi/nano-banana-2-skill is an AI image generation CLI powered by Gemini 3.1 Flash Image Preview by default, with support for Gemini 3 Pro and any Gemini model. It covers multi-resolution output (512 through 4K), aspect ratios, cost tracking, broadcast-grade green screen transparency, reference images and style transfer, and it also ships as a Claude Code plugin.

The CLI generates images directly from a prompt, edits existing images through references, and produces transparent assets by generating on a green screen and keying out the background with ffmpeg and ImageMagick.

## Installation

The README carries no `npx skills add` line; it installs the CLI by hand. The skills.sh listing command is `npx skills add kingbootoshi/nano-banana-2-skill`.

Manual install per the README (requires Bun, and ffmpeg plus ImageMagick for transparent mode):

```bash
git clone https://github.com/kingbootoshi/nano-banana-2-skill.git ~/tools/nano-banana-2
cd ~/tools/nano-banana-2
bun install
bun link
mkdir -p ~/.nano-banana
echo "GEMINI_API_KEY=your_key_here" > ~/.nano-banana/.env
```

Get a Gemini API key from Google AI Studio. When installed as a Claude Code skill, say `/init` and Claude clones the repo, installs dependencies and links the command for you.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nano-banana | 697 | Generate AI images via the CLI: multi-resolution output, aspect ratios, reference images, green screen transparency and cost tracking. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Image generation for an agent usually means a single fixed model call; this CLI gives an agent precise control over resolution, aspect ratio, and model choice, and it logs every generation's cost to a local file so spending is visible rather than assumed. That cost visibility is the feature most agent pipelines skip.

The green screen transparency pipeline matters for asset work: the `-t` flag generates on a green screen, then uses ffmpeg colorkey plus despill to key out the background and ImageMagick to trim, so an agent can produce clean sprites, icons and logos instead of asking for "transparent background" and getting a checkerboard.

Because the default model is the fast and cheap Flash preview with Pro as an opt-in upgrade, a Hermes agent can default to cheap drafts and escalate to Pro only for the compositions that need it, which is exactly how a cost-aware agent should route image tasks.

## Usage

| You say | What happens |
|---|---|
| "Generate a minimal dashboard UI with a dark theme" | Runs the CLI to produce a 1K image in the current directory. |
| "Make a transparent robot mascot logo" | Generates on a green screen with `-t` and keys out the background for a clean asset. |
| "Change this image's background to pure white" | Edits the reference image with a text prompt and writes a new output. |
| "Combine these two UI styles into one" | Passes both references for a style transfer and writes the combined result. |
| "What have I spent on image generation?" | Runs `--costs` to show total generations, total spend and per-model breakdown. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kingbootoshi/nano-banana-2-skill/main/plugins/nano-banana/skills/nano-banana/SKILL.md | head -20
```

After installing, run `nano-banana --costs` to confirm the CLI is linked and reading its cost history, and run a 512-size draft to verify the API key resolves.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nano-banana | Pass | Warn | Warn |

The single sampled skill passes Gen Agent Trust Hub; the flags are Socket and Snyk, with 2 Warn and 0 Fail. The skill wraps a local CLI and calls the Gemini API with your key, which resolves from a flag, environment variable or .env file; keep the key out of committed files.

## Limitations

- Snapshot data, verified 2026-12-23: 697 combined installs across 1 indexed listing; 429 GitHub stars; MIT; last pushed 2026-10-31. Counts drift over time.
- Transparent mode requires ffmpeg and ImageMagick, which are not bundled and must be installed separately.
- The CLI requires Bun; a fallback symlink into `~/.local/bin` is documented if `bun link` does not work.
- Image quality and cost depend on the model chosen: Pro is the highest quality but twice the Flash cost.
- It is a single-API tool (Gemini), so it cannot switch providers without an API key from Google AI Studio.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)
- [Claude Image Generation Skills Setup](/hermes/skills/catalog/hassancs91-claude-image-generation-setup)
- [Codex Plugin for Claude Code - Setup Guide](/hermes/skills/catalog/openai-codex-plugin-cc-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Default to the Flash model for drafts and escalate to Pro only for final, high-complexity compositions.
- Use the last `-r` reference as a blank image in the target dimensions to control exact output size.
- Prefer the global `~/.nano-banana/.env` config so the key is not scattered across per-project .env files.
- Run `nano-banana --costs` periodically; every generation logs to a local cost file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
