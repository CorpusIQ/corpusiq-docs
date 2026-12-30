---
title: "Hinge Profile Optimizer - Dating Profile Audit Skill Setup"
description: "b1rdmania/hinge-profile-optimizer: 0.2K combined installs across 1 listing; research-backed Hinge profile audit, photo strategy and prompt writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/b1rdmania-hinge-profile-optimizer-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "dating profile", "hinge", "personal writing"]
---

# Hinge Profile Optimizer - Setup Guide

**Source:** [b1rdmania/hinge-profile-optimizer](https://www.skills.sh/b1rdmania/hinge-profile-optimizer) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 115 stars, MIT license, `main` branch, last pushed 2026-11-28, root-level SKILL.md plus a packaged copy under `skills/hinge-profile-optimizer/`, 37 files.
**Category:** Dating profile optimization (Hinge screenshot audits, photo strategy, prompt and caption writing, settings review)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

b1rdmania publishes a single research-backed skill for rebuilding a Hinge profile in about 45 minutes. It audits profile screenshots, chooses and orders photos, runs a discovery interview, writes prompts and captions in the user's voice, reviews settings, and diagnoses weak match quality. skills.sh indexes one listing for the skill.

The process is structured in eight phases and grounded in 29 cited studies plus platform data from Hinge and OkCupid, with every claim tagged by its evidence tier. It works with ChatGPT, Codex, Claude Code and Grok Bot, and it is an independent, unofficial project not affiliated with Hinge or Match Group.

## Installation

```bash
npx skills add b1rdmania/hinge-profile-optimizer --full-depth
```

As a Claude Code plugin from a local checkout, run `claude --plugin-dir ./hinge-profile-optimizer`. For Grok Bot, paste "Install the skill from https://github.com/b1rdmania/hinge-profile-optimizer. Read the repo's AGENTS.md for instructions." The plugin contains instructions and research references only: no MCP server, authentication, telemetry or external data store.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hinge-profile-optimizer | 228 | Audit a Hinge profile through screenshot review, photo selection and ordering, conversational discovery, prompt and caption writing, settings review and post-launch troubleshooting. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Personal-writing and coaching skills are hard to make research-backed, and this one pins its advice to published studies: photos drive the swipe, specific language reads as honest, and demonstrated qualities beat claimed traits. Every claim is tagged by its evidence tier, so an agent can tell journal findings from platform data and practical experience.

The eight-phase structure (setup, audit, discovery, reality check, photos, copy, settings, implementation) gives a Hermes agent a repeatable workflow instead of the generic "love to laugh" template advice most profiles fall into. The discovery phase is the core: it spends real time on the user's humor, opinions and specific details, then uses those as the ingredients for prompts and captions.

Because the plugin ships instructions and references only, with no MCP server, credentials or external data store, it runs fully offline and locally. That makes it a low-risk way to add a domain-specific writing skill, and a clean example of plugin packaging with a root SKILL.md plus a packaged copy under `skills/`.

## Usage

| You say | What happens |
|---|---|
| "Audit my Hinge profile" | Loads the skill and scores the current profile against the audit criteria. |
| "Help me pick and order my photos" | Evaluates photos, orders them and identifies gaps. |
| "Write prompts that sound like me" | Runs the discovery interview, then writes copy from your own material. |
| "Review my Hinge settings" | Optimizes visibility and clears clutter from the settings. |
| "Why am I getting weak matches?" | Diagnoses match quality and positioning. |
| "Rebuild my profile from scratch" | Runs the full eight-phase process in about 45 minutes. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/b1rdmania/hinge-profile-optimizer/main/skills/hinge-profile-optimizer/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/b1rdmania/hinge-profile-optimizer/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hinge-profile-optimizer | Pass | Pass | Warn |

The single sampled skill carries Pass from Gen Agent Trust Hub and Socket, and Warn from Snyk.

## Limitations

- Snapshot data, verified 2026-12-30: 228 combined installs across 1 indexed listing; 115 GitHub stars; MIT; last pushed 2026-11-28. Counts drift over time.
- Independent, unofficial project; not affiliated with or endorsed by Hinge or Match Group.
- Instructions and research references only; it does not connect to Hinge or automate the app, so edits are still made in the app by hand.
- Single-skill package; the whole optimizer is one skill, so there is no partial install.
- The 45-minute figure assumes a full rebuild; focused requests about one photo or one prompt skip phases.

## Related

- [Personal Statement Skill - Application Essay Writing Setup](/hermes/skills/catalog/diamondhuntersa-personal-statement-skill-setup)
- [Resume Intelligence - Evidence-Backed Resume Builder Setup](/hermes/skills/catalog/rahulbsw-resume-builder-setup)
- [Humanize Writing Skill - AI Pattern Removal Setup](/hermes/skills/catalog/shir-danishyar-humanize-setup)
- [HireReady - Resume Benchmark and Job Application Setup](/hermes/skills/catalog/charliecl-lau-hireready-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Crop or blur names, workplaces, exact locations, children and unrelated faces before sharing screenshots or photos.
- Ask for one part (photos, copy or settings) rather than the full rebuild when you only need one.
- Give real material in the discovery interview; specific details surface better than claimed traits.
- Read claims by their evidence tier; journal studies, platform data and practical experience are tagged separately.
- Run `bash scripts/check-plugin-bundle.sh` to validate a plugin archive before submitting it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
