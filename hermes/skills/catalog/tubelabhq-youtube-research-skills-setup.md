---
title: "YouTube Research Skills - TubeLab Suite Setup"
description: "tubelabhq/youtube-research-skills: 9.6K combined installs across 27 listings; YouTube research skills for niches, channels, scripts and sponsors."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tubelabhq-youtube-research-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "youtube", "research", "niche", "monetization"]
---

# YouTube Research Skills - Setup Guide

**Source:** [tubelabhq/youtube-research-skills](https://www.skills.sh/tubelabhq/youtube-research-skills) via skills.sh - 9.6K combined installs across 27 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 1,759 stars, MIT license, `main` branch, last pushed 2026-12-16, one skill per folder under `skills/<name>/SKILL.md` plus six role agents, three playbooks and worked examples, 65 files.
**Category:** YouTube research, niche discovery and channel monetization for agents
**Quality Tier:** 🟠 Orange. 20 of 27 sampled skills, 3 scanners each: 40 Pass, 17 Warn, 3 Fail.

tubelabhq/youtube-research-skills is a suite of agent skills for YouTube research, powered by the TubeLab MCP. It covers the whole research lifecycle: finding working niches, bending a proven format into a new market, explaining why a video broke out, writing trend reports, generating ideas and titles, roasting a channel, auditing monetization risk, reverse engineering channels and niches, mining comments and transcripts, and prospecting sponsors and creators.

Together the skills behave like a six-role YouTube agency: a niche scout, a validator, a trend analyst, a script analyst, a packaging team and a monetization team. Each skill is a short research workflow that carries expert judgment, traps to avoid, and a report to produce, with every finding cited to a linked channel, title, view count, outlier ratio and date. Most workflow skills require the TubeLab MCP and some need TubeLab's paid plan for best results; the skills themselves are open source.

## Installation

Install from the skills.sh listing:

```bash
npx skills add TubeLabHQ/youtube-research-skills
```

Claude Code can install it as a plugin, which registers the TubeLab MCP at the same time:

```bash
claude plugin marketplace add TubeLabHQ/youtube-research-skills
claude plugin install youtube-research@tubelab
```

Then connect the TubeLab MCP once in your client at `https://public-api.tubelab.net/mcp`. Update an `npx skills` install with `npx skills update --discover`. Grok Build reads skills from a copied `skills/` folder, and any chat client can use the skills by pasting a single `SKILL.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| thumbnail-concepts | 580 | Get thumbnail concepts or images for a video, or see which thumbnails work in a niche. |
| script-breakdown | 563 | Break down a video's hook, structure and beat sheet, or outline a new script. |
| niche-finder | 563 | Find new YouTube niche ideas, or untapped and faceless channel ideas, ranked by opportunity. |
| title-formulas | 554 | Get titles and title formulas for a video or topic, or a title rewrite. |
| tubelab-mcp | 551 | Drive the TubeLab tools well: costs, craft rules and quirks; the data layer every workflow skill assumes. |
| trend-report | 551 | See what works now in a niche, why a video blew up, and which hooks to copy. |
| niche-validator | 551 | Decide whether a niche or a shortlist of niches is worth entering or already saturated. |
| video-ideation | 550 | Get ranked video ideas for a channel from its winning formats, its niche and related niches. |
| reverse-engineer-channel | 546 | Reverse engineer a channel into the format, title, thumbnail, hook and script formulas that work for it. |
| comment-mining | 541 | Mine top comments for questions, objections, requests and audience language. |
| niche-watchlist | 535 | Monitor niches on a schedule and get a digest of new or breakout channels. |
| niche-bending | 535 | Bend a proven YouTube format into a new market or language. |
| audit-channel-risk | 521 | Check whether a channel is at risk of demonetization or termination, with scores and what to fix first. |
| reverse-engineer-niche | 491 | Reverse engineer a niche, or a channel's competitors, into what works and what flops. |
| revenue-maxxing | 485 | Raise what a channel or niche earns, from RPM and buyer intent to newsletter, products and sponsors. |
| roast-channel | 468 | Roast or analyze any channel: what works, what holds it back, and what to change first. |

The remaining 11 indexed listings range from 1 to 291 installs.

## Why This Matters for Hermes Agents

YouTube research is mostly judgment wrapped around data, and that judgment is exactly what a generic agent gets wrong: ranking by raw views instead of outlier ratio, widening a search window without saying so, or treating a revenue estimate as fact. These skills package the expert strategist's rules of thumb, the traps to avoid, and the report shape to produce, so a Hermes agent researching a channel or niche gets a citable, decision-ready artifact instead of a pile of search results.

The tubelab-mcp skill matters for context economy and correctness: it holds the tool costs, craft rules and quirks every other workflow skill assumes, so an agent can load one data-layer skill plus the one workflow skill a job needs rather than all twenty-seven at once. The six-role agency split also maps cleanly onto how a builder should scope an agent: one thin wrapper per role that loads its skills and returns the finished report.

For builders shipping research products, the design principles are transferable: workflow first, outlier over raw views, recency first with explicit windows, cited outputs, and estimates labelled as estimates. Those are reusable even if you point the skills at your own data source instead of TubeLab.

## Usage

| You say | What happens |
|---|---|
| "Find me unsaturated faceless niche ideas in English with real money in them, ranked." | niche-finder and niche-validator score niches and return ranked ideas with a go or no-go. |
| "Trend report for my channel this month, hooks word for word." | trend-report pulls what is winning now with the hooks copied verbatim. |
| "Roast this channel. Why did the last six videos underperform?" | roast-channel loads and returns positioning, what works, what holds it back, and what to change first. |
| "Reverse engineer this channel. What formats and hooks can I copy?" | reverse-engineer-channel loads and maps the channel's winning formulas from its video list. |
| "Find sponsors for my channel at my size and audience." | sponsor-prospecting loads and lists the brands already paying channels like yours, with a pitch each. |
| "We sell an invoicing app to US freelancers. Find us creators to sponsor." | creator-prospecting loads and returns creators scored by how well their audience matches the buyer. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tubelabhq/youtube-research-skills/main/skills/niche-finder/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/tubelabhq/youtube-research-skills/main/skills/tubelab-mcp/SKILL.md | head -12
```

After installing, read a skill's frontmatter to confirm its trigger wording, and check `examples/` for real outputs and `playbooks/youtube-agency.md` for the full six-role chain.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| thumbnail-concepts | Pass | Pass | Warn |
| script-breakdown | Pass | Pass | Warn |
| niche-finder | Pass | Pass | Warn |
| title-formulas | Pass | Pass | Warn |
| tubelab-mcp | Pass | Pass | Fail |
| trend-report | Pass | Pass | Warn |
| niche-validator | Pass | Pass | Warn |
| video-ideation | Pass | Pass | Warn |
| reverse-engineer-channel | Pass | Pass | Warn |
| comment-mining | Pass | Pass | Warn |
| niche-watchlist | Pass | Pass | Warn |
| niche-bending | Pass | Pass | Fail |
| audit-channel-risk | Pass | Pass | Warn |
| reverse-engineer-niche | Pass | Pass | Fail |
| revenue-maxxing | Pass | Pass | Warn |
| roast-channel | Pass | Pass | Warn |
| sponsor-prospecting | Pass | Pass | Warn |
| creator-prospecting | Pass | Pass | Warn |
| sponsorship-prospecting | Pass | Pass | Warn |
| competitor-research | Pass | Pass | Warn |

The sample covers 20 of 27 indexed listings: 40 Pass, 17 Warn and 3 Fail across the three scanners. The three Fails are all Snyk verdicts on tubelab-mcp, niche-bending and reverse-engineer-niche; every sampled skill is Pass on Gen Agent Trust Hub and Socket. The remaining 7 listings were not sampled, so check their pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-24: 9,590 combined installs across 27 indexed listings; 1,759 GitHub stars; MIT; last pushed 2026-12-16. Counts drift over time.
- Most workflow skills require the TubeLab MCP, and some need TubeLab's paid plan for best results; the skills are open source but the data (revenue predictions, semantic search, audience estimates) is what costs money.
- Revenue, RPM and audience figures are model outputs shown as labelled bands, not measurements; treat estimates as estimates.
- Only 20 of 27 indexed listings were sampled for the security verdicts above; the remaining 7 carry no verdicts here.
- The repo supports many agents, but the six role agents only load in Claude Code; other clients use the same skills directly.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [YouTube Research Skills - Video Research Suite Setup](/hermes/skills/catalog/mohcen56-ytb-research-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load tubelab-mcp first so its costs, rules and quirks are in context before any workflow skill runs.
- Rank by outlier ratio, not raw views: a 50K video on a 5K-average channel says more than 2M on a giant.
- Keep search windows explicit and widen one step at a time, saying so, rather than looping a paid search.
- Pair title-formulas with thumbnail-concepts and run titles first, since the thumbnail follows the chosen title.
- Read examples/ for the report shape a skill produces before wiring it into your own pipeline.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
