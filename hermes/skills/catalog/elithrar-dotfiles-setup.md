---
title: "Elithrar Dotfiles - Dev Environment and Agent Skills Setup"
description: "elithrar/dotfiles: 0.7K combined installs across 23 listings; dev-environment dotfiles plus agent skills for coding review and fabrication."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/elithrar-dotfiles-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "dotfiles", "developer workflow"]
---

# Elithrar Dotfiles - Setup Guide

**Source:** [elithrar/dotfiles](https://www.skills.sh/elithrar/dotfiles) via skills.sh - 0.7K combined installs across 23 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 228 stars, MIT license, `main` branch, last pushed 2026-12-27, skills under `.agents/skills/<name>/SKILL.md` (8 in-tree skills), 122 files.
**Category:** Personal dev-environment dotfiles plus agent skills (coding review, fabrication, web performance, WoW add-on development)
**Quality Tier:** 🟠 Orange. 20 of 23 sampled skills, 3 scanners each: 51 Pass, 7 Warn, 2 Fail.

elithrar/dotfiles is a personal dotfiles and installation repository for macOS and Linux, built around an install.sh script and GNU Stow. Alongside the dotfiles it carries an .agents/skills/ directory with agent skills for sprite animation, web performance, structured logging, CAD fabrication and World of Warcraft add-on development.

skills.sh indexes 23 listings under this repo, but only eight skill folders exist in the current tree. The other 15 listings, including the most-installed anti-slop, carry install counts but no matching folder in the repo.

## Installation

The skills.sh listing command is:

```bash
npx skills add elithrar/dotfiles
```

The README carries no skill installer; it is a dotfiles repo. The dotfiles themselves install via `bash install.sh` and link with GNU Stow. The agent skills live under `.agents/skills/<name>/` and are copied into the agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| anti-slop | 286 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |
| animated-sprites | 98 | Generate, repair or review 2D character animations, sprite sheets and pixel-art loops, including custom Codex pets. |
| web-perf | 90 | Diagnose page-load and interaction performance with browser traces, network evidence and source code. |
| neo-industrial-design | 38 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |
| add-skill | 20 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |
| prompt-engineer | 19 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |
| wow-addon-development | 18 | Build, debug or port World of Warcraft Retail and Forever add-ons: Lua/XML, packaging, settings and in-game UI. |
| logging-sucks | 18 | Design or review structured application logging, correlation, redaction and sampling. |
| gitlab | 18 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |
| code-reviewer | 18 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |
| summarize-work | 16 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |
| cut-ready | 15 | Create, revise or preflight fabrication files for 2D cutting, CNC machining, formed parts and 3D printing. |
| create-readme | 14 | Write or review an open-source README in the author's house style, from install to a working example. |
| wrangler | 13 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |
| motronic | 13 | Diagnose Porsche Carrera 3.2 Bosch Motronic faults and interpret DME ROMs or calibration changes. |
| durable-objects | 13 | No counterpart in the current .agents/skills/ tree; skills.sh listing only. |

The remaining 7 indexed listings range from 1 to 12 installs.

## Why This Matters for Hermes Agents

Developer dotfiles are where a lot of agent skill work actually starts: a person's environment, conventions and helper skills shipped as versioned files. This repo shows that pattern, pairing an idempotent install script and Stow-linked dotfiles with a small set of agent skills for sprites, web performance, logging, CAD and WoW add-ons.

The drift is the more interesting lesson: skills.sh indexes 23 listings, but only eight skill folders exist in the current tree. The other 15, including the most-installed anti-slop, carry install counts with no reviewable source, which is a concrete reminder to verify a listing against the repo before trusting an install count.

For builders, the in-tree skills are genuinely useful and reviewable: cut-ready and engineering-drawings cover fabrication, web-perf covers Core Web Vitals, and logging-sucks covers structured logging. They are portable SKILL.md folders that copy into any agent's skills directory.

## Usage

| You say | What happens |
|---|---|
| "Generate a pixel-art sprite sheet" | Loads animated-sprites and handles sprite identity, jitter and loop seams. |
| "Why is my page slow to load" | Loads web-perf and diagnoses with browser traces, network evidence and Core Web Vitals. |
| "Review my application logging" | Loads logging-sucks and checks event design, correlation, redaction and sampling. |
| "Build a WoW add-on" | Loads wow-addon-development and scaffolds Lua/XML with packaging and settings. |
| "Write a README for this repo" | Loads create-readme and writes it in the author's house style. |
| "Preflight this part for CNC" | Loads cut-ready and checks the file for 2D cutting, CNC or 3D printing. |
| "Diagnose this 911 Motronic" | Loads motronic and interprets DME ROMs for the 1984-1989 Carrera 3.2. |

## Verification

Confirm two in-tree skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/elithrar/dotfiles/main/.agents/skills/web-perf/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/elithrar/dotfiles/main/.agents/skills/animated-sprites/SKILL.md | head -8
```

After installing, confirm the skill folder is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| anti-slop | Pass | Pass | Pass |
| animated-sprites | Pass | Pass | Warn |
| web-perf | Pass | Pass | Warn |
| neo-industrial-design | Pass | Pass | Pass |
| add-skill | Pass | Pass | Pass |
| prompt-engineer | Pass | Pass | Pass |
| wow-addon-development | Pass | Pass | Warn |
| logging-sucks | Pass | Pass | Pass |
| gitlab | Pass | Pass | Warn |
| code-reviewer | Pass | Pass | Pass |
| summarize-work | Pass | Pass | Pass |
| cut-ready | Pass | Pass | Warn |
| create-readme | Pass | Pass | Pass |
| wrangler | Pass | Pass | Pass |
| motronic | Pass | Pass | Warn |
| durable-objects | Pass | Pass | Pass |
| agents-sdk | Fail | Pass | Pass |
| simplify | Pass | Pass | Pass |
| goal | Pass | Pass | Warn |
| differential-review | Pass | Fail | Pass |

The sample covers 20 of 23 indexed listings, with 51 Pass, 7 Warn and 2 Fail across the three scanners. The two Fail cells land in agents-sdk (Gen Agent Trust Hub) and differential-review (Socket). The remaining 3 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 745 combined installs across 23 indexed listings; 228 GitHub stars; MIT; last pushed 2026-12-27. Counts drift over time.
- Only 20 of the 23 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The install index outruns the tree: 15 indexed listings, including the top anti-slop at 286 installs, have no matching folder in the current .agents/skills/ directory.
- This is a personal dotfiles repo first; the agent skills are an incidental part of it, not a maintained product catalog.
- Only 8 of the 23 listings have a SKILL.md file you can review before installing.

## Related

- [CityPaul Dotfiles Skills - AI Coding Guidelines Setup](/hermes/skills/catalog/citypaul-dotfiles-setup)
- [Juparave Dotfiles - Flutter Riverpod Expert Setup](/hermes/skills/catalog/juparave-dotfiles-setup)
- [WebPerf Snippets - Web Performance Skills Setup Guide](/hermes/skills/catalog/nucliweb-webperf-snippets-setup)
- [Evlog Skills - Structured Logging Review for Agents](/hermes/skills/catalog/evloghq-evlog-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat the eight in-tree skills as the reviewable core; verify any listing without a tree counterpart before relying on it.
- Clone the repo and read .agents/skills/<name>/SKILL.md before copying a skill into your agent.
- The dotfile installer is safe to re-run and is separate from the skills.
- anti-slop is the most-installed listing but has no tree counterpart, so its behavior is unverified from source here.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
