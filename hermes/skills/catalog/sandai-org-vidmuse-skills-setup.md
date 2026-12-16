---
title: "VidMuse Skills - AI Video Project Workflow Setup"
description: "sandai-org/vidmuse-skills: 1.1K combined installs across 1 listing; VidMuse skill for AI agents to create and inspect video projects."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sandai-org-vidmuse-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "video", "vidmuse", "ai video"]
---

# VidMuse Skills - Setup Guide

**Source:** [sandai-org/vidmuse-skills](https://www.skills.sh/sandai-org/vidmuse-skills) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 15 stars, no LICENSE file, `main` branch, last pushed 2026-11-25, skill at `skills/vidmuse/` with a `references/command-map.md`, and mirrored installer scripts (`install.sh`, `install.ps1`) at the repo root.
**Category:** AI video generation / service-backed agent skill
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 0 Warn, 2 Fail.

`sandai-org/vidmuse-skills` ships a single service-backed skill that lets an AI agent drive VidMuse (vidmuse.ai). The skill covers the whole VidMuse object model: projects, threads, messages, generated and uploaded assets, style and voice library entries, models, generation parameters and long-term memory.

Unlike a self-contained guidance skill, this one installs and uses the `vidmuse` command runtime when needed, so it only functions with the VidMuse service available. The installer scripts are mirrored in the repository root for review and fallback use.

## Installation

The README documents installing the VidMuse command runtime. On macOS, Linux, WSL or Git Bash:

```bash
curl -fsSL https://vidmuse.sandcdn.com/cli/install.sh | bash
```

On Windows PowerShell:

```powershell
iwr https://vidmuse.sandcdn.com/cli/install.ps1 -UseBasicParsing | iex
```

The same installer scripts are mirrored in the repository root (`install.sh`, `install.ps1`) for review and fallback use. The main skill is published at `skills/vidmuse/SKILL.md`; add it to your agent's skills directory alongside its `references/command-map.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vidmuse | 1,084 | Drive VidMuse projects: create and inspect projects, threads, messages, generated or uploaded assets, style and voice library entries, models, generation parameters, account state and long-term memory, installing the vidmuse command runtime as needed. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The VidMuse skill is a clean example of a service-backed agent skill: it does not just provide guidance, it installs and drives a command runtime that talks to vidmuse.ai. That makes it a useful pattern for builders who want an agent to operate a product through its own CLI rather than through a web UI.

For video work specifically, the skill gives an agent a single surface over the whole VidMuse object model: projects, threads, messages, assets, styles, voices, models, generation parameters and long-term memory. That is an integration contract, not a prompt.

The tradeoff is dependency: the skill only works with the VidMuse command runtime installed and an account available. Builders wiring it into a Hermes agent should treat the runtime as a prerequisite, not an optional extra.

The security verdicts are worth heeding here: two of three scanners flag the skill, which is a signal to review the installer and the runtime before using it in production.

## Usage

| You say | What happens |
|---|---|
| "Create a VidMuse project" | The skill uses the vidmuse command runtime to create the project and return its state. |
| "Show my subscription credits" | The skill inspects account state and subscription credits. |
| "List the generated assets" | The skill lists generated and uploaded assets. |
| "What styles and voices do I have?" | The skill inspects the style and voice library entries. |
| "Which models are available?" | The skill discovers the video, audio, image, text and tool models. |
| "Continue the last thread" | The skill reads thread messages, with an optional context window of 0 to 50 messages per side. |

## Verification

Probe the skill before installing. The README, SKILL.md and installer all return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/sandai-org/vidmuse-skills/main/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/sandai-org/vidmuse-skills/main/skills/vidmuse/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/sandai-org/vidmuse-skills/main/install.sh | head -20
```

The skill lives at `skills/vidmuse/SKILL.md` with a `references/command-map.md`. Review `install.sh` before piping it into bash; the identical script is committed at the repo root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vidmuse | Fail | Pass | Fail |

The sample covers 1 of 1 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,084 combined installs across 1 indexed listing; 15 GitHub stars; no LICENSE file; last pushed 2026-11-25. Counts drift over time.
- The skill is service-backed: it requires the VidMuse command runtime and access to vidmuse.ai to do anything useful.
- The documented install pipes a remote script into the shell; review the mirrored `install.sh` before running it.
- Two of three scanners flag the skill (Gen Agent Trust Hub and Snyk both Fail), so review it before production use.
- No open source license is attached, so redistribution terms are unclear.

## Related

- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup)
- [Clueso Skills - Product Video Workflows Setup](/hermes/skills/catalog/clueso-ai-skills-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [ScreenCI - Tutorial Videos From One Prompt Setup](/hermes/skills/catalog/screenci-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review the mirrored `install.sh` at the repo root before piping the remote one into bash.
- Install the VidMuse command runtime first; the skill invokes it on demand and fails without it.
- The skill reads account state and long-term memory, so point it at the VidMuse account you intend.
- On Windows, use the PowerShell one-liner and check `install.ps1` first.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
