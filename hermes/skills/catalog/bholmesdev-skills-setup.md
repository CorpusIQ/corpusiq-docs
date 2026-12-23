---
title: "BHolmesDev Skills - Everyday Coding Helpers Setup"
description: "bholmesdev/skills: 1.0K combined installs across 6 listings; general-purpose skills for alt text, transcription, disk cleanup and code review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bholmesdev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "coding helpers", "accessibility", "media"]
---

# BHolmesDev Skills - Setup Guide

**Source:** [bholmesdev/skills](https://www.skills.sh/bholmesdev/skills) via skills.sh - 1.0K combined installs across 6 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 181 stars, MIT license, `main` branch, last pushed 2026-10-18, skills under `skills/<name>/SKILL.md` plus a root SKILL.md, 10 files.
**Category:** General-purpose coding helpers / local machine utilities
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 17 Pass, 1 Warn, 0 Fail.

bholmesdev/skills is a small collection of general-purpose skills the author uses to get things done on a computer. The set spans accessibility (alt-text), media transcription (transcribe), local disk housekeeping (free-disk-space), a taste-based judgment helper (taste-review), a worktree cleanup trigger (done) and a code-review readiness check (simplify).

The collection is deliberately small and dependency-light: a plain `npx skills add` install with one SKILL.md per skill, suitable for an agent that needs a few focused helpers rather than a large suite.

## Installation

```bash
npx skills add bholmesdev/skills
```

Each skill is a standalone directory under `skills/` with its own SKILL.md. The transcribe skill expects the Whisper CLI available on the local machine.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| simplify | 398 | Apply when code is ready for human review, and when writing or reviewing code comments. |
| done | 170 | When a feature is finished: merge a worktree back or clean it up. |
| free-disk-space | 127 | Reclaim macOS disk space by auditing build artifacts, caches and stale worktrees. |
| taste-review | 102 | Make a taste-driven call on ambiguous UI polish, prose, naming or formatting. |
| alt-text | 87 | Write concise alt text for a local image file. |
| transcribe | 73 | Create subtitle-ready .srt files for a local audio or video file using Whisper CLI. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

The two most reusable pieces here are simplify and taste-review. simplify is a self-check that fires when code is "ready for review", pushing the agent to confirm the code works and meets a stated goal before asking a human to look at it; taste-review outsources genuinely subjective calls (phrasing, naming, spacing, formatting) to a taste-driven pass instead of leaving an agent to guess or over-deliberate.

alt-text and transcribe cover concrete, local tasks that come up in content work: generating accessibility text for images and producing subtitle files from media. done and free-disk-space handle the ends of the workflow, cleaning up worktrees and reclaiming disk after long sessions.

## Usage

| You say | What happens |
|---|---|
| "This code is ready for review" | simplify confirms the code works and meets the stated goal before review. |
| "Write alt text for this image" | alt-text produces a concise description for the local image path. |
| "Transcribe this recording" | transcribe runs Whisper CLI and writes a clean .srt subtitle file. |
| "Is this phrasing any good?" | taste-review makes a taste-driven call on the ambiguous choice. |
| "My disk is full" | free-disk-space audits caches, build artifacts and stale worktrees to reclaim space. |
| "Merge the worktree back" | done merges the finished worktree and cleans up. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bholmesdev/skills/main/skills/simplify/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/bholmesdev/skills/main/skills/alt-text/SKILL.md | head -12
```

After installing, confirm the six skill directories exist under `skills/` and read each SKILL.md frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| simplify | Pass | Pass | Pass |
| done | Pass | Pass | Pass |
| free-disk-space | Pass | Pass | Pass |
| taste-review | Pass | Pass | Warn |
| alt-text | Pass | Pass | Pass |
| transcribe | Pass | Pass | Pass |

The sample covers all 6 indexed listings. One listing carries a Snyk Warn (taste-review) and nothing fails. These are prompt skills with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 957 combined installs across 6 indexed listings; 181 GitHub stars; MIT license; last pushed 2026-10-18. Counts drift over time.
- free-disk-space is macOS-specific; its cleanup paths and offload logic assume a Mac.
- transcribe depends on the Whisper CLI being installed and on the local machine; it is not a hosted transcription service.
- The collection is small and general-purpose; it does not cover domain-specific workflows.
- alt-text and transcribe both expect a local file path argument (`$0`), so they are file-centric rather than conversational.

## Related

- [Design Playful App Icons - App Icon Design Skill Setup](/hermes/skills/catalog/chunkithwang-design-playful-app-icons-setup)
- [Posit Skills - R, Quarto and Maintainer Workflows](/hermes/skills/catalog/posit-dev-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole set with one command; at six skills it is small enough to keep.
- Use simplify as a pre-review self-check rather than a gate that blocks work.
- Pass the explicit image or media path to alt-text and transcribe; both are path-driven skills.
- Keep taste-review for genuinely subjective calls, so the agent does not delegate objective decisions.
- Read each SKILL.md frontmatter `description` before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
