---
title: "AI Marketing Skills - Growth, SEO and Content Ops Setup"
description: "Setup guide for ericosiu/ai-marketing-skills: 4.9K combined installs across 53 listings; SEO, outbound, content and sales pipeline skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "seo", "content ops"]
---

# AI Marketing Skills - Growth, SEO and Content Ops Setup

**Source:** [ericosiu/ai-marketing-skills](https://www.skills.sh/ericosiu/ai-marketing-skills) via skills.sh - 4.9K combined installs across 53 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 3,944 stars, MIT license, `main` branch, last pushed 2026-12-13. Each skill is a top-level directory with a `SKILL.md`, `README.md`, `requirements.txt` and scripts, and a `skills/` directory collects the full roster.

**Category:** AI marketing (SEO, content, outbound and sales pipeline skills)

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 36 Pass, 6 Warn, 18 Fail.

ericosiu/ai-marketing-skills is an open-source suite of 53 skills for Claude Code, Codex, Cursor and OpenClaw, built around getting found in AI search (AEO/SEO) and turning that visibility into pipeline. Skills cover growth experiments, sales pipeline, content ops, outbound, SEO and finance automation.

Each skill is a self-contained directory with a SKILL.md, README, requirements and scripts, and many add a Single Brain Gateway connector for live account integration. The README points to Single Grain and its Single Brain Gateway for managed runs, and the repo is MIT licensed.

## Installation

Any agent via the skills CLI (needs Node.js 22.20 or later):

```bash
npx skills add ericosiu/ai-marketing-skills
```

Or a single skill:

```bash
npx skills add ericosiu/ai-marketing-skills -s seo-ops
```

Install for multiple agents at once:

```bash
npx skills add ericosiu/ai-marketing-skills -a claude-code -a cursor -a codex -a openclaw -y
```

Manual install without Node.js:

```bash
git clone https://github.com/ericosiu/ai-marketing-skills
```

A skill is a directory: copy the whole directory (not just the SKILL.md file) into your agent's skills folder.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| yt-competitive-analysis | 284 | Finding outlier videos and packaging patterns across YouTube channels. |
| finance-ops | 255 | Financial analysis, cost estimation and scenario modeling from QuickBooks data. |
| x-longform-post | 254 | Writing X articles that sound human with a 24-pattern AI slop detector. |
| autoresearch | 250 | Karpathy-inspired optimization loops for conversion content variants. |
| deck-generator | 238 | AI-powered slide decks with consistent visual styles and a Google Slides builder. |
| expert-panel | 203 | Auto-assembled expert panels that score and rank content. |
| cold-outbound-optimizer | 191 | Cold outbound optimization workflow for lead follow-up. |
| podcast-pipeline | 181 | Podcast-to-everything pipeline turning one episode into many pieces. |
| closed-loop-analytics-upgrade | 164 | Pull analytics after a marketing change, compare to baseline, update the playbook. |
| video-content-engine | 120 | Diagnose any video and route it into the strongest content portfolio. |
| shortform-idea-grill | 120 | Interview, score and rank proof-led short-form video ideas. |
| packaging-youtube-thumbnails | 118 | Evidence-backed title-thumbnail packages with channel profiles and scoring. |
| personal-strategic-signal-intelligence | 113 | Turn private reading and notes into source-grounded decision intelligence. |
| show-and-tell-video-slate | 109 | Rank real builds into 15-minute video episodes before production. |
| net-new-video-editor | 107 | Turn talking-head recordings into reversible, review-ready vertical drafts. |
| video-analysis | 88 | Read transcripts first and inspect video silently when visuals matter. |
| shortform-format-library | 85 | Maintain visual format references and match ideas to recording outlines. |
| shortform-production | 82 | Produce readable shorts and deliver approved clips through the API. |

The remaining 35 indexed listings range from 1 to 80 installs.

## Why This Matters for Hermes Agents

AI-search visibility and the pipeline behind it are usually stitched together from separate tools and manual spreadsheets. These skills give an agent one source for the whole loop, from finding the keywords competitors missed to scoring the content and pushing it out, so a Hermes agent can run a marketing motion rather than produce a one-off report.

The suite is organized by job, not by tool. Asked to "find keyword gaps", the agent reaches for seo-ops; asked to "turn this into a human-sounding X post", for x-longform-post; asked "did the last change move the numbers", for closed-loop-analytics-upgrade. That name-level mapping means the agent picks the right skill without re-reading a manual.

For operators, the range matters too: the catalog covers recurring content ops, outbound, sales intelligence and finance automation, not just one-off campaigns. A team that already runs Claude Code or Cursor can hand each repeat job to the matching skill and get a scored, evidence-backed result back.

## Usage

| You say | What happens |
|---|---|
| "Find keywords our competitors missed" | seo-ops builds content attack briefs and runs a GSC optimizer and trend scout. |
| "Turn this article into a human-sounding X post" | x-longform-post writes the post and runs the 24-pattern AI slop detector. |
| "Score these short-form video ideas" | shortform-idea-grill interviews, scores and ranks the ideas by five-second hooks. |
| "Make a slide deck for this" | deck-generator builds an AI-powered deck with consistent visual styles in minutes. |
| "Did the last change move the numbers?" | closed-loop-analytics-upgrade pulls analytics, compares to baseline and updates the playbook. |
| "Which of our videos are outliers?" | yt-competitive-analysis finds outlier videos and packaging patterns across channels. |
| "Give me a CFO briefing from QuickBooks" | finance-ops produces cost estimation and scenario modeling from QuickBooks data. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/ericosiu/ai-marketing-skills/main/seo-ops/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| yt-competitive-analysis | Pass | Pass | Fail |
| finance-ops | Pass | Pass | Fail |
| x-longform-post | Pass | Pass | Fail |
| autoresearch | Pass | Pass | Fail |
| deck-generator | Pass | Pass | Fail |
| expert-panel | Fail | Pass | Warn |
| cold-outbound-optimizer | Warn | Warn | Fail |
| podcast-pipeline | Warn | Pass | Warn |
| closed-loop-analytics-upgrade | Pass | Pass | Warn |
| video-content-engine | Pass | Pass | Fail |
| shortform-idea-grill | Pass | Pass | Fail |
| packaging-youtube-thumbnails | Pass | Pass | Fail |
| personal-strategic-signal-intelligence | Pass | Pass | Fail |
| show-and-tell-video-slate | Pass | Pass | Fail |
| net-new-video-editor | Pass | Pass | Fail |
| video-analysis | Pass | Pass | Fail |
| shortform-format-library | Pass | Pass | Fail |
| shortform-production | Pass | Pass | Fail |
| growth-signal-charts | Pass | Pass | Fail |
| sidebar-prioritizer | Pass | Pass | Fail |

The sample covers 20 of 53 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 4,876 combined installs across 53 indexed listings; 3,944 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- Security verdicts cover only 20 of 53 indexed listings; the other 33 are unverified by this snapshot.
- The sample carries 18 Fail cells: 16 skills fail Snyk, expert-panel fails the Gen Agent Trust Hub, and cold-outbound-optimizer fails Snyk.
- Six Warn cells sit in the sample: expert-panel (Snyk), cold-outbound-optimizer (Gen Agent Trust Hub and Socket), podcast-pipeline (Gen Agent Trust Hub and Snyk) and closed-loop-analytics-upgrade (Snyk).
- Three indexed skills (expert-panel, cold-outbound-optimizer and podcast-pipeline) have no per-skill directory or description in the repository tree, so their Use For cells are grounded in the README only.
- Install counts are spread thin across 53 skills, so individual skills carry little community signal on their own.

## Related

- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup)
- [Ads Skills - Meta, Google and Multi-Platform Ad Ops Setup](/hermes/skills/catalog/adkit-ads-skills-setup)
- [AI Marketing Skills - GTM and Content Suite](/hermes/skills/catalog/brianrwagner-ai-marketing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill first with `npx skills add ericosiu/ai-marketing-skills -s seo-ops`, then add more as repeat jobs surface.
- Prefer the npx route over `openclaw skills install git:ericosiu/ai-marketing-skills`, which needs a root SKILL.md this repo does not have.
- For multi-agent teams, `npx skills add ericosiu/ai-marketing-skills -a claude-code -a cursor -a codex -a openclaw -y` installs everywhere at once.
- When installing manually, copy the whole skill directory (SKILL.md plus its scripts and references), never just the markdown file.
- A skill directory with a `requirements.txt` expects you to install its Python dependencies per that skill's README.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*