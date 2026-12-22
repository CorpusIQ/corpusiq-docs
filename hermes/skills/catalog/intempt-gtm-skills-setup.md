---
title: "GTM Skills - Go-to-Market Agent Team Setup"
description: "intempt/gtm-skills: 1.8K combined installs across 96 listings; 97 go-to-market skills across 8 GTM roles for any coding agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/intempt-gtm-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "go-to-market", "marketing", "sales"]
---

# GTM Skills - Setup Guide

**Source:** [intempt/gtm-skills](https://www.skills.sh/intempt/gtm-skills) via skills.sh - 1.8K combined installs across 96 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 13 stars, MIT license, `master` branch, last pushed 2026-12-22, 97 skills under `skills/<job>/<skill>/SKILL.md` with 620 files; mirrored at both `intempt/gtm-skills` and `sidchaudhary/gtm-skills`.
**Category:** Go-to-market automation (marketing, sales, paid media)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 39 Pass, 3 Warn, 18 Fail.

GTM Skills, built by Intempt founder Sid Chaudhary, is a free MIT-licensed suite of 97 skills that models a full go-to-market team as eight jobs: Brand Designer, Lifecycle Marketer, Experimentation Lead, Data Analyst, SDR, Account Executive, GTM Engineer and Performance Marketer. Nine of the skills are store automations that run the others on a schedule, and every skill builds its own product context, so there is no setup skill to run first.

The suite is organized by job rather than by tool. Each job carries a subset of skills weighted toward where the work piles up, and each skill ships reference files with real frameworks, benchmarks and methodology. The performance-marketer set (28 skills) is adapted from Kelpi's MIT-licensed meta-ads-skills and google-ads-skills, with the mapping recorded in a NOTICE file.

## Installation

Install everything in one command:

```bash
npx skills add intempt/gtm-skills -g --all
```

Or install one job at a time:

```bash
npx skills add intempt/gtm-skills/skills/performance-marketer
npx skills add intempt/gtm-skills/skills/sdr
```

The README spells the source as `sidchaudhary/gtm-skills` (the GitHub repo is mirrored at both `intempt/gtm-skills` and `sidchaudhary/gtm-skills`), and offers a git clone fallback: `git clone https://github.com/sidchaudhary/gtm-skills.git`. There is no separate setup skill; the first skill you run builds the shared `.agents/product-context.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-photography | 37 | Turn a product into photography direction as a shootable set of subject, styling, lighting and composition. |
| claymation-ad | 30 | Turn an approved ad angle into a shot-by-shot claymation video ad with a locked style block. |
| tone-of-voice | 29 | Extract a checkable brand voice profile from content samples: dimensions, vocabulary and a scorecard. |
| creative-brief | 29 | Turn a product and audience into a creative brief with angles mapped to funnel stages and channels. |
| paper-animation-ad | 27 | Turn an approved ad angle into a shot-by-shot cut-paper video ad. |
| onboarding-video | 27 | Produce a short conversion-focused onboarding video in Remotion, mapped to activation milestones. |
| hook-writer | 27 | Generate four scored hook variants for a LinkedIn post opening, each on a distinct framework. |
| talking-character-ad | 26 | Turn a script into an animated talking-character video ad with a beat plan. |
| song-ad | 26 | Turn a product into a song-style video ad with two or three song scripts and a beat plan. |
| meta-ad-library | 26 | Read a rival's live Meta ads and separate proven messages from noise using variation count and longevity. |
| appointment-setting | 26 | Turn a warm conversation into a booked meeting, including reschedules and no-show recovery. |
| skeleton-ad | 24 | Turn a product into an escalating-progression video ad with a curiosity-gap hook and a payoff. |
| explainer-stage-ad | 24 | Turn a script into a narrated explainer ad staged on one background as a continuous camera journey. |
| list-cleaning | 23 | Clean a raw prospect list before sequencing: dedupe and flag wrong titles, roles and broken data. |
| lead-scoring | 23 | Score an existing account list against ICP criteria into High, Medium and Low priority tiers. |
| lead-list | 23 | Build and qualify a prospect list from an ICP definition, scored Hot, Warm, Cold or Skip. |
| intent-data | 23 | Rank a batch of intent signals into an ordered outreach list with a rationale and channel per account. |
| inbox-management | 23 | Sort inbound sales replies into Interested, Later, Referred, Objection, Dead or Angry. |
| email-sequence | 23 | Build and audit multi-touch email sequences for outbound and lifecycle use. |
| cold-email | 23 | Write a complete cold email body under 120 words, personalized to a trigger signal. |

The remaining 76 indexed listings range from 6 to 20 installs.

## Why This Matters for Hermes Agents

Most marketing skill packs are a flat folder of prompts with no map to which one to use. GTM Skills instead gives the agent a job description, so the same request always routes to the right role and skill, and the skills share product context instead of re-researching the business every session.

The design has two properties worth copying for any agent team. First, every skill drafts and proposes but does not act: contact decisions, live price conversations and annoyed-customer replies stay with a human. Second, the store automations are read-and-propose by default, so a scheduled loop can run every morning and still stop at a gate that a person approves.

For a Hermes agent, the SDR and Performance Marketer jobs are the most directly reusable, since they cover outbound messaging and paid media with the same evidence-before-action discipline the platform already enforces.

## Usage

| You say | What happens |
|---|---|
| "Write a cold email to this prospect" | Uses cold-email to write a signal-personalized body under 120 words from the research you provide. |
| "Score this account list" | Uses lead-scoring to return priority tiers with a one-sentence rationale per account. |
| "What is our brand voice?" | Uses tone-of-voice to extract a voice profile and a publish-ready scorecard from content samples. |
| "Where is our funnel leaking?" | Uses conversion-funnel to diagnose drop-offs against benchmarks and prioritize fixes. |
| "Build a landing page for the free trial" | Uses landing-page to emit deployable HTML with Tailwind, not a wireframe. |
| "Which ads are wasting spend?" | Uses paid-media-audit to triage channels by ROAS, CAC and spend concentration. |
| "Set up a daily margin check for the store" | Uses the store automations to run a read-and-propose loop with a gate that can fail. |

## Verification

Confirm a skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sidchaudhary/gtm-skills/master/skills/brand-designer/product-photography/SKILL.md | head -12
```

The same path resolves under the `intempt/gtm-skills` mirror. After installing, confirm the shared context file appears at `.agents/product-context.md` once the first skill runs.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-photography | Pass | Pass | Fail |
| claymation-ad | Pass | Pass | Fail |
| tone-of-voice | Pass | Pass | Fail |
| creative-brief | Pass | Pass | Warn |
| paper-animation-ad | Pass | Pass | Fail |
| onboarding-video | Pass | Pass | Fail |
| hook-writer | Pass | Pass | Fail |
| talking-character-ad | Pass | Pass | Fail |
| song-ad | Pass | Pass | Fail |
| meta-ad-library | Pass | Pass | Fail |
| appointment-setting | Pass | Pass | Fail |
| skeleton-ad | Pass | Pass | Fail |
| explainer-stage-ad | Pass | Pass | Fail |
| list-cleaning | Pass | Pass | Fail |
| lead-scoring | Pass | Pass | Fail |
| lead-list | Warn | Pass | Fail |
| intent-data | Pass | Pass | Warn |
| inbox-management | Pass | Pass | Fail |
| email-sequence | Pass | Pass | Fail |
| cold-email | Pass | Pass | Fail |

The sample covers 20 of 96 indexed listings. Snyk flags 18 of the 20 as Fail and 2 as Warn, and the Gen Agent Trust Hub flags one Warn (lead-list); the remaining cells pass. The suite is Markdown skills plus reference files and Python QA scripts, so review the scripts before giving an agent access to live ad accounts.

## Limitations

- Snapshot data, verified 2026-12-22: 1,798 combined installs across 96 indexed listings; 13 GitHub stars; MIT license; last pushed 2026-12-22. Counts drift over time.
- The README counts 97 skills while skills.sh indexes 96 listings; one repo skill has no matching index entry, or vice versa.
- The source is named `intempt/gtm-skills` on skills.sh but `sidchaudhary/gtm-skills` in the README; both GitHub repos resolve to the same code and metadata.
- The branch is `master`, not `main`; keep `master` in any raw URLs and clone commands.
- 18 of the 20 sampled skills carry a Snyk Fail, so re-check the security pages before production use.

## Related

- [Google Ads Skills - Paid Search Playbooks for Agents](/hermes/skills/catalog/google-ads-skills-setup)
- [HyperFX Marketing Skills - Paid Media and Audience Playbooks](/hermes/skills/catalog/hyperfx-marketing-skills-setup)
- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)
- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Do not install all 97 on day one; the README's week-by-week order starts with account-plan and cold-email, then adds objection-handling and pipeline-review.
- Let the first skill you run build `.agents/product-context.md`, and let later skills read it instead of re-asking about the business.
- Keep contact, price and annoyed-customer replies with a human; every skill here drafts and proposes, not acts.
- Use the store automations as read-and-propose loops with an objective gate that can fail, so a scheduled run stops before it changes a price or a budget.
- Edit the canonical references at the repo root, then run `scripts/sync-references.sh`; each skill ships its own copy of the references it cites.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
