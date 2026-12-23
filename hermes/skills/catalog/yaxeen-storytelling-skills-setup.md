---
title: "Storytelling Skills - Psychology-Based Content Setup"
description: "yaxeen/storytelling-skills: 1.7K combined installs across 9 listings; psychology-based storytelling skills for video, email and web content."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yaxeen-storytelling-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "storytelling", "content creation", "youtube"]
---

# Storytelling Skills - Setup Guide

**Source:** [yaxeen/storytelling-skills](https://www.skills.sh/yaxeen/storytelling-skills) via skills.sh - 1.7K combined installs across 9 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 62 stars, MIT license, `main` branch, last pushed 2026-07-16, `skills/<skill-name>/SKILL.md` layout with 33 files plus `dist/*.skill` single-file packages.
**Category:** Storytelling and content creation skills
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 25 Pass, 2 Warn, 0 Fail.

Storytelling Skills is a suite of nine Claude Code skills that apply the same six psychology-based storytelling levers across every content format: short-form video, long-form YouTube, titles and thumbnails, carousels, email and website wireframes. The six levers are a curiosity gap, an emotional mirror, a conflict engine, relatability, pattern-plus-surprise and three-act structure, with the full psychology living in the storytelling-hooks skill and the others recapping it and linking back.

The suite is deliberately general-purpose, built for any niche, any business and any workspace with no format-specific jargon or narrow examples. A post-publish loop closes the circuit: retention-audit diagnoses where a video died from its retention graph, and channel-formula extracts a channel's winning formula from its own winners versus flops.

## Installation

The README carries no `npx skills add` line. Its recommended route clones the repo and runs the installer, which copies each skill into `~/.claude/skills/`:

```bash
git clone https://github.com/yaxeen/storytelling-skills.git
cd storytelling-skills
./install.sh
```

On Windows PowerShell, run `./install.ps1` instead. Each skill is also packaged as a standalone `.skill` file in `dist/`, which you can unzip into the skills directory:

```bash
unzip dist/storytelling-hooks.skill -d ~/.claude/skills/
```

Or copy any folder from `skills/` into `~/.claude/skills/` by hand. Restart Claude Code after installing, since skills load at session start. The skills.sh listing command for the collection is `npx skills add yaxeen/storytelling-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| storytelling-hooks | 417 | Write short-form video hooks and scroll-stopping openings; the shared six-lever psychology core. |
| retention-audit | 288 | Diagnose why a published video underperformed by reading its retention graph and drop-off points. |
| long-form-youtube | 264 | Write, outline or structure a long-form YouTube script and diagnose mid-video viewer loss. |
| titles-and-thumbnails | 194 | Write video titles and design thumbnail concepts that win the click without clickbait. |
| channel-formula | 145 | Extract a channel's winning content formula from its winners versus flops. |
| carousel-narratives | 110 | Write multi-slide carousel posts for Instagram or LinkedIn and diagnose low saves. |
| wireframe-writer | 106 | Plan a landing or sales page as a section-by-section narrative toward one conversion. |
| wireframe-reviewer | 105 | Critique an existing wireframe or page on narrative flow, hierarchy and conversion path. |
| email-hooks | 103 | Write email subject lines, preview text and openers, and diagnose low open or click rates. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

The six levers give a Hermes agent a single, transferable engine instead of a pile of format-specific templates. An agent that learns the curiosity gap and emotional mirror can apply them to a reel hook, an email subject line or a landing page headline without relearning a new playbook each time.

The suite also encodes the right-target discipline that content agents usually miss: hooks, titles and pages qualify the viewer they want rather than chasing the most eyeballs, because wrong-audience attention kills retention and conversion.

The post-publish loop is what makes it a system rather than a prompt pack. retention-audit maps a video's drop-off points to script beats, channel-formula codifies what an audience actually comes for, and both feed the next script, so an agent can improve content from its own performance data instead of guessing.

## Usage

| You say | What happens |
|---|---|
| "Write me a reel hook about morning routines" | Loads storytelling-hooks to write a first-two-seconds hook using the six levers. |
| "Script a 12-minute YouTube video on saving money" | Loads long-form-youtube to structure a script with retention across the middle. |
| "Give me title and thumbnail ideas" | Loads titles-and-thumbnails to pair a title with a thumbnail concept. |
| "Turn this into an Instagram carousel" | Loads carousel-narratives to build a swipeable multi-slide post. |
| "Plan the wireframe for my landing page" | Loads wireframe-writer to plan a narrative-to-conversion page structure. |
| "My video flopped, here is the retention graph" | Loads retention-audit to diagnose drop-off zones and map them to beats. |
| "Why do some of my videos work and others die?" | Loads channel-formula to compare winners against flops and codify the formula. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yaxeen/storytelling-skills/main/skills/storytelling-hooks/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/yaxeen/storytelling-skills/main/skills/retention-audit/SKILL.md | head -12
```

After installing, confirm the skills appear under `~/.claude/skills/`, restart Claude Code, and read one `SKILL.md` frontmatter to confirm its `description` is a "Use when" trigger.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| storytelling-hooks | Pass | Pass | Pass |
| retention-audit | Pass | Pass | Pass |
| long-form-youtube | Pass | Pass | Pass |
| titles-and-thumbnails | Pass | Pass | Pass |
| channel-formula | Pass | Pass | Warn |
| carousel-narratives | Pass | Pass | Pass |
| wireframe-writer | Pass | Pass | Pass |
| wireframe-reviewer | Pass | Pass | Warn |
| email-hooks | Pass | Pass | Pass |

The sample covers all 9 indexed listings with 25 Pass and 2 Warn verdicts, and no Fail. The two Warn results sit on Snyk for channel-formula and wireframe-reviewer. The skills are pure markdown guidance with no bundled scripts, so the attack surface is limited to the content an agent loads.

## Limitations

- Snapshot data, verified 2026-12-22: 1,732 combined installs across 9 indexed listings; 62 GitHub stars; MIT license; last pushed 2026-07-16. Counts drift over time.
- The suite targets Claude Code specifically; the install script and `.skill` packages assume the `~/.claude/skills/` layout, and a restart is required after install.
- The repo was last pushed 2026-07-16, so the guidance predates more recent platform changes and should be treated as stable but not current.
- Two sampled skills carry a Snyk Warn; read the security pages before production use.
- A GitHub Action rebuilds `dist/*.skill` from `skills/` on push, so the packages track source but should be verified against the current tree.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Craig Hewitt Skills - Founder, Sales and Creator Setup](/hermes/skills/catalog/craighewitt-skills-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Giulioco Skills - Social Growth and Sales Setup](/hermes/skills/catalog/giulioco-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with storytelling-hooks; it is the shared psychology core the other eight skills recap and link back to.
- Use retention-audit and channel-formula together after publishing so the next script is informed by the last video's data.
- Qualify the viewer in the hook and title rather than chasing the widest audience.
- Read the `patterns.md` swipe file in skills that ship one for ready bad-to-good examples.
- Install one way only and restart Claude Code, since skills load at session start.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
