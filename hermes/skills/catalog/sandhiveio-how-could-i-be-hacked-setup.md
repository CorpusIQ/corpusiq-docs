---
title: "How Could I Be Hacked - PR Security Review Setup"
description: "sandhiveio/how-could-i-be-hacked: 1.4K combined installs across 1 listing; review a PR with security checks from real open-source projects, run locally."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sandhiveio-how-could-i-be-hacked-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "security review", "code review", "pull requests"]
---

# How Could I Be Hacked - Setup Guide

**Source:** [sandhiveio/how-could-i-be-hacked](https://www.skills.sh/sandhiveio/how-could-i-be-hacked) via skills.sh - 1.4K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 226 stars, MIT license, `main` branch, last pushed 2026-12-24, a single skill under `skills/how-could-i-be-hacked/` with a bundled case library, 778 files.
**Category:** Security review and PR hardening (pre-release checks distilled from real open-source reviews)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

sandhiveio/how-could-i-be-hacked is a PR security review skill from SandHive. Your coding agent adapts security checks distilled from SandHive's daily reviews of recent public GitHub code to your diff, runs them locally, and reports what they cover beyond your existing test suite, what passed, and what still needs checking.

The bundled library holds 192 investigation and review steps across 74 anonymized cases. Library search and report generation run locally with Python and SQLite, and no API key is required.

## Installation

The README quickstart installs the skill and runs a review in the same task:

```bash
npx --yes skills add sandhiveio/How-Could-I-Be-Hacked --skill how-could-i-be-hacked -y
```

Refresh the library snapshot before each review with `npx skills update how-could-i-be-hacked`. The skill requires a coding agent with terminal access, Node.js 22.20+ to install, and Python 3.10+ with SQLite FTS5 for local library searches.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| how-could-i-be-hacked | 1,440 | Review a PR for security before release with checks from real open-source reviews, adapted to the diff and run locally. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agents review a diff with whatever the model already knows about security; this skill adds a concrete, sourced library of checks distilled from real reviews of real public code, so the agent adapts specific known failure patterns to the change instead of reasoning from general principles.

The workflow is deliberately scoped: read the diff, find the cases that apply to the changed behavior, run them locally, then report what passed, what blocks merge, and what remains unchecked. That last bucket matters most for a Hermes agent, because an honest gap list is more actionable than a green checkmark that did not actually happen.

Because library lookup and reporting run locally with Python and SQLite and need no API key, the skill is self-contained and cheap to run in CI or a pre-merge gate, which makes it a natural security layer for agents that already touch git.

## Usage

| You say | What happens |
|---|---|
| "Review my PR for security before I merge" | Reads the diff, finds relevant cases, runs local checks and reports findings, blockers and gaps. |
| "Check this module for auth issues" | Runs a scoped review of the module and records revision, scope, findings and gaps. |
| "Search the library for credential masking" | Runs the corpus.py search over the bundled case library for matching checks. |
| "Verify my installed snapshot" | Runs toolkit.py verify to check the installed library integrity. |
| "Show what this review covered beyond my tests" | Reports which checks the library added over the existing test suite. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sandhiveio/how-could-i-be-hacked/main/skills/how-could-i-be-hacked/SKILL.md | head -20
```

After installing, run `python skills/how-could-i-be-hacked/scripts/toolkit.py verify` from the repo root to confirm the snapshot integrity before a review.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| how-could-i-be-hacked | Pass | Pass | Warn |

The single sampled skill passes Gen Agent Trust Hub and Socket; the flag is Snyk-only, with 1 Warn and 0 Fail. Library lookup and report generation run locally, and the skill needs no API key, so the external risk surface is minimal.

## Limitations

- Snapshot data, verified 2026-12-23: 1,440 combined installs across 1 indexed listing; 226 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- The repository pushed date reads 2026-12-24, one day after the snapshot date; treated as a timezone artifact and carried as-is.
- Coverage is bounded by the 74-case library: the skill adapts known patterns to the diff, not a full manual audit.
- The skill needs Python 3.10+ with SQLite FTS5 and Node.js 22.20+, so constrained environments may need a Python upgrade first.
- The report flags what it could not check alongside what blocks merge; a human still decides what actually blocks release.

## Related

- [MobileBuildMCP - iOS and macOS Build Suite Setup](/hermes/skills/catalog/mobilebuildmcp-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [Factory Plugins - Official Plugin Marketplace Setup](/hermes/skills/catalog/factory-plugins-setup)
- [GPT Researcher - Autonomous Deep Research Agent Setup](/hermes/skills/catalog/gpt-researcher-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx skills update how-could-i-be-hacked` before each review to pull the latest library snapshot.
- Give the skill the whole repo or a module path plus the security behavior you want checked, rather than an open-ended "review this".
- Use `python skills/how-could-i-be-hacked/scripts/corpus.py search` to query the library directly by behavior.
- Treat the report's gaps section as the primary signal; an unchecked boundary is a finding, not a pass.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
