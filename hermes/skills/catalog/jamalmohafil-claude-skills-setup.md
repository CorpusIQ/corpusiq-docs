---
title: "Jamal Mohafil Claude Skills - Agent Toolkit Setup"
description: "jamalmohafil/claude-skills: 0.7K combined installs across 8 listings; security review, ship-complete and Arabic design skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jamalmohafil-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "security", "arabic", "video editing"]
---

# Jamal Mohafil Claude Skills - Setup Guide

**Source:** [jamalmohafil/claude-skills](https://www.skills.sh/jamalmohafil/claude-skills) via skills.sh - 0.7K combined installs across 8 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 29 stars, MIT license, `main` branch, last pushed 2026-11-23, 8 skills at the repo root with per-skill references, scripts and assets (97 files).
**Category:** Security review, shipping discipline and Arabic UI skills
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 16 Pass, 4 Warn, 4 Fail.

Jamal Mohafil's claude-skills are built from real problems the author hit while building, and every rule in them is a bug that actually happened and got fixed. The eight skills span three distinct needs: making agents ship correctly (ship-complete, agent-starter-kit), security review in any agent (security-review), and correct Arabic rendering in both design and terminal (arabic-design, claude-arabic), plus video and content tooling (video-cut, youtube-chapters, content-os-builder).

The flagship, ship-complete, installs enforcement into a project: a stop-gate hook that rejects "done" without proof, a skeptical verifier subagent, proof packs and a bug ledger. security-review recreates Claude Code's /security-review command in any coding agent with a strict two-pass false-positive filter. The Arabic skills fix the letter-spacing trap that breaks connected script and get Claude Code rendering Arabic, Persian, Hebrew and Urdu correctly in VS Code.

## Installation

The README installs one skill globally with curl, or via the skills CLI:

```bash
mkdir -p ~/.claude/skills/arabic-design
curl -o ~/.claude/skills/arabic-design/SKILL.md \
  https://raw.githubusercontent.com/JamalMohafil/claude-skills/main/arabic-design/SKILL.md
```

Or with the skills CLI (works on Claude Code, Codex, Cursor and 70+ agents):

```bash
npx -y skills add JamalMohafil/claude-skills --skill arabic-design --agent claude-code
```

The skill then activates automatically when relevant. video-cut needs ffmpeg plus an ElevenLabs API key; see its install.md for setup.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| arabic-design | 497 | Making AI-generated designs render Arabic correctly; fixing letter-spacing, font fallbacks and RTL bugs. |
| agent-starter-kit | 115 | One-command setup of essential starter skills plus core Claude Code plugins and MCPs. |
| security-review | 20 | Running a security review of code changes like Claude Code's /security-review in any agent. |
| claude-arabic | 14 | One-command setup of Claude Arabic Terminal so Claude Code renders Arabic and RTL correctly in VS Code. |
| youtube-chapters | 5 | Turning a YouTube link or a video/audio file into chapter timestamps, Arabic/RTL included. |
| video-cut | 5 | Editing video by conversation: transcribe, cut, color grade, subtitle and add overlay animations. |
| content-os-builder | 3 | Building a local AI content operating system for one business or many isolated ones. |
| ship-complete | 2 | Building and finishing a product or feature completely, with enforcement, a verifier and proof packs. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

ship-complete is the collection's strongest idea and the one most worth copying: it does not trust the agent's word. A stop-gate hook runs the touched packages' checks and rejects "done" without proof, a fresh verifier subagent re-checks each slice, and every reported bug becomes a check first. The author built it from 89 real failures, and the loop (interview, brief with "Done when" in the user's words, hour-sized slices proven on the real stack, proof pack) is a concrete definition-of-done contract.

security-review is the same rigor pointed at code: high-confidence, actually-exploitable findings only, passed through a two-pass false-positive filter with a confidence threshold, then a precise markdown report with file, line, severity, exploit scenario and fix. For a builder wiring review into a non-Claude agent, it is a drop-in path.

The Arabic skills matter beyond their niche: they encode the specific, non-obvious failure modes of connected script (letter-spacing breaking joins, wrong font fallbacks, clipped diacritics, bidi ordering) that a general model will not catch on its own.

## Usage

| You say | What happens |
|---|---|
| "Security review my uncommitted changes" | security-review audits the diff for exploitable vulnerabilities and optionally fixes each confirmed finding. |
| "Build this feature end to end, production ready" | ship-complete runs the interview, brief, sliced build, verifier and proof-pack loop. |
| "Arabic looks broken in my UI" | arabic-design fixes the letter-spacing trap, font fallbacks and RTL/bidi bugs. |
| "Get chapters for this YouTube video" | youtube-chapters pulls the timed transcript and segments it into ready-to-paste timestamps. |
| "Cut the filler words from this footage" | video-cut trims on word boundaries, color grades and burns subtitles to final.mp4. |
| "Set up my agent with the starter skills" | agent-starter-kit installs the essential skills and plugins across 70+ agents. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/JamalMohafil/claude-skills/main/security-review/SKILL.md | head -12
```

The skills activate automatically from their frontmatter; use /skills in Claude Code to list what is installed. For video-cut, confirm ffmpeg and the ElevenLabs key are in place per install.md before the first cut.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| arabic-design | Pass | Pass | Warn |
| agent-starter-kit | Pass | Pass | Fail |
| security-review | Pass | Pass | Pass |
| claude-arabic | Fail | Warn | Fail |
| youtube-chapters | Pass | Pass | Warn |
| video-cut | Pass | Pass | Pass |
| content-os-builder | Pass | Pass | Warn |
| ship-complete | Pass | Pass | Fail |

The sample covers all 8 indexed listings. Six skills pass the Gen Agent Trust Hub, but claude-arabic fails all three scanners and agent-starter-kit and ship-complete carry Snyk Fails. agent-starter-kit and ship-complete install hooks and run install scripts that modify the project, and claude-arabic installs a VS Code extension plus a launcher, so review each before running.

## Limitations

- Snapshot data, verified 2026-12-22: 661 combined installs across 8 indexed listings; 29 GitHub stars; MIT license; last pushed 2026-11-23. Counts drift over time.
- The install-heavy skills (agent-starter-kit, ship-complete, claude-arabic) write hooks, run install scripts or add VS Code extensions, which is why they carry the Fails.
- video-cut needs ffmpeg and an ElevenLabs API key; it is based on Browser Use's video-use (MIT).
- claude-arabic is macOS and Windows only, and the VS Code terminal path is the supported surface.
- Arabic-facing skills are aimed at Arabic, Persian, Hebrew and Urdu script; the non-Arabic skills are language-neutral.

## Related

- [Frontend Design Skills - UI Composition and UX Review](/hermes/skills/catalog/hueyexe-frontend-agent-skills-setup)
- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup)
- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- For a long build, name ship-complete explicitly; its "Done when" lines use your own words so completion is unambiguous.
- security-review is highest-value before merging or shipping; its confidence threshold keeps the report free of low-confidence noise.
- Use arabic-design for any Arabic text in HTML, CSS, React or UI work, not just when something "looks broken".
- For claude-arabic, the `arabic claude` launcher accepts any Claude flags, so it drops into your existing workflow.
- video-cut's helpers folder is where the transcribe, grade, render and subtitle scripts live; run them from there.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
