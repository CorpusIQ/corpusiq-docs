---
title: "Youtuber Skills - YouTube Creator Workflow Setup"
description: "ravsau/youtuber-skills: 1.9K combined installs across 27 listings; scripts, titles, thumbnails, retention and monetization skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ravsau-youtuber-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "youtube", "creators", "scripting"]
---

# Youtuber Skills - Setup Guide

**Source:** [ravsau/youtuber-skills](https://www.skills.sh/ravsau/youtuber-skills) via skills.sh - 1.9K combined installs across 27 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 15 stars, MIT license, `main` branch, last pushed 2026-12-13, `skills/<name>/SKILL.md` layout with 21 files.
**Category:** YouTube creator workflow
**Quality Tier:** 🟡 Yellow. 20 of 27 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

youtuber-skills packages a YouTube creator's workflow as agent skills: packaging, scripts, retention, outliers, monetization and channel auditing, built on techniques credited to MrBeast, Paddy Galloway and George Blackman. Every SKILL.md is under 100 lines and the skills run in Claude Code and Codex.

The README ships five principles (packaging first, earn every second, copy with taste, kill or ship, obsess the viewer). The top listing is youtube-packaging (191 installs), which turns a topic into five title and thumbnail pairs with image prompts; youtube-connect wires read-only Google API access so the metric-driven skills read real numbers instead of pasted ones.

## Installation

```bash
npx skills add ravsau/youtuber-skills
```

Install a single skill with `npx skills add ravsau/youtuber-skills --skill youtube-script`. Connect a channel once with `/youtube-connect setup` so the metric-driven skills read real numbers.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| youtube-packaging | 191 | Five title and thumbnail pairs with paste-ready image prompts from a topic. |
| youtube-retention | 170 | Timestamped fix list from a retention curve to fix video drop points. |
| youtube-outliers | 167 | Three outlier videos in a niche, their format, and three adaptations. |
| youtube-virality-gate | 156 | Eight-gate pre-publish check with a SHIP, FIX or KILL verdict. |
| youtube-script | 147 | Hook plus setup-tension-payoff script from a packaged title. |
| youtube-monetization | 142 | Ranked revenue stack and 90-day plan from niche, subs and current revenue. |
| youtube-comments-to-ideas | 133 | Five video ideas from pasted comments, each tied to the comment that proves demand. |
| youtube-channel-audit | 131 | Channel-page and upload-history audit with a top-20% publish bar and one fix per surface. |
| youtube-shorts | 124 | Shorts, long-form, or both for a topic, with a small calendar. |
| youtube-lane | 117 | Three content lanes for a channel with buyer, engine and proof titles plus a kill test. |
| youtube-edit-list | 114 | Edit decision list from a transcript, with cuts, holds, caption chunks and chapters. |
| youtube-description | 112 | Search-or-browse call then a full YouTube description with title check, tags and a fixed footer. |
| youtube-connect | 107 | Read-only Google API setup so other skills read real views, CTR and retention curves. |
| youtube-tags | 32 | Decide the YouTube Studio Tags box, defaulting to blank and adding only real misspellings. |
| youtube-discovery | 4 | Indexed listing with no counterpart in the current tree (4 installs). |
| virality-gate | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| title-formula | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| thumbnail-psychology | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| shorts-strategy | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| seo-discovery | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| script-hook-framework | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| retention-surgeon | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| production-ops | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| outlier-hunter | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| mrbeast-packaging | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| monetization-stack | 1 | Indexed listing with no counterpart in the current tree (1 install). |
| algorithm-2026 | 1 | Indexed listing with no counterpart in the current tree (1 install). |

No indexed listings fall below the threshold; all 27 appear above.

## Why This Matters for Hermes Agents

This suite turns a complete creator workflow into small, chainable skills, which is a clean model for any domain-specific agent: one skill per decision point, each under 100 lines, with a shared optional data source (the channel connection).

The packaging and gate skills are the highest-leverage pieces. youtube-packaging forces the title and thumbnail before filming, and youtube-virality-gate applies an eight-gate SHIP, FIX or KILL check before publishing. That kind of pre-commit gating generalizes beyond YouTube.

For a Hermes agent, the metric-driven skills are the interesting integration: youtube-connect grants read-only Google API access so retention, audit, description and edit-list read real numbers instead of relying on pasted Studio screenshots.

## Usage

| You say | What happens |
|---|---|
| "Package this video topic" | Uses youtube-packaging to produce five title and thumbnail pairs with image prompts. |
| "Script this video" | Uses youtube-script to build a hook plus setup-tension-payoff outline. |
| "Why did viewers drop off at 2 minutes?" | Uses youtube-retention to return a timestamped fix list from the retention curve. |
| "What should I make next?" | Uses youtube-lane or youtube-outliers to propose lanes or outlier formats. |
| "Is this video ready to upload?" | Uses youtube-virality-gate to run the eight-gate check and return SHIP, FIX or KILL. |
| "Connect my YouTube channel" | Runs /youtube-connect setup for read-only Google API access. |
| "How do I make money from this channel?" | Uses youtube-monetization for a ranked revenue stack and 90-day plan. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ravsau/youtuber-skills/main/skills/youtube-packaging/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ravsau/youtuber-skills/main/skills/youtube-script/SKILL.md | head -12
```

After installing, check that the chosen skill directory exists under the agent's skills folder, then read its `SKILL.md` frontmatter to confirm the trigger description.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| youtube-packaging | Pass | Pass | Pass |
| youtube-retention | Pass | Pass | Pass |
| youtube-outliers | Pass | Pass | Warn |
| youtube-virality-gate | Pass | Pass | Pass |
| youtube-script | Pass | Pass | Pass |
| youtube-monetization | Pass | Pass | Pass |
| youtube-comments-to-ideas | Pass | Pass | Warn |
| youtube-channel-audit | Pass | Pass | Pass |
| youtube-shorts | Pass | Pass | Pass |
| youtube-lane | Pass | Pass | Pass |
| youtube-edit-list | Pass | Pass | Pass |
| youtube-description | Pass | Pass | Warn |
| youtube-connect | Warn | Pass | Warn |
| youtube-tags | Pass | Pass | Pass |
| youtube-discovery | Pass | Pass | Pass |
| virality-gate | Pass | Pass | Pass |
| title-formula | Pass | Pass | Pass |
| thumbnail-psychology | Pass | Pass | Pass |
| shorts-strategy | Pass | Pass | Pass |
| seo-discovery | Pass | Pass | Pass |

The sample covers 20 of 27 indexed listings. No listing carries a Fail; five Warn verdicts sit on Snyk across four listings, plus a Gen Agent Trust Hub Warn on youtube-connect. The connect skill walks a browser OAuth flow, so review that before granting Google account access.

## Limitations

- Snapshot data, verified 2026-12-22: 1,859 combined installs across 27 indexed listings; 15 GitHub stars; MIT license; last pushed 2026-12-13. Counts drift over time.
- Thirteen indexed listings carry a single install and have no matching directory in the current tree; several mirror the names of the active youtube-prefixed skills, suggesting earlier unrenamed listings.
- The metric-driven skills require pasted Studio numbers unless youtube-connect has been set up; the connection is read-only Google API access that the agent scripts in your folder.
- The skills are prompt-based guidance; the README credits techniques from named creators and links its sources in RESEARCH.md.

## Related

- [YouTube Agent Skills - Eleven Channel Skills](/hermes/skills/catalog/youtube-agent-skills-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Craig Hewitt Skills - Founder, Sales and Creator Setup](/hermes/skills/catalog/craighewitt-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run packaging before filming; the README's five principles put the title and thumbnail first.
- Connect the channel once so retention, audit, description and edit-list read real numbers instead of pasted ones.
- Read EXAMPLES.md for more title and thumbnail pairs before judging output quality.
- Treat each SKILL.md as a focused prompt under 100 lines; chain them rather than loading all at once.
- For a channel relaunch, start with youtube-channel-audit and youtube-lane before scripting.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
