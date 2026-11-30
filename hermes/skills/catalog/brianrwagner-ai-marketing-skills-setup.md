---
title: "AI Marketing Skills - GTM and Content Suite"
description: "brianrwagner/ai-marketing-skills: 10.7K combined installs. 20 free AI-executed marketing skills for positioning, LinkedIn, content and outreach."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/brianrwagner-ai-marketing-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "gtm", "content", "linkedin"]
---

# AI Marketing Skills - Setup Guide

**Source:** [brianrwagner/ai-marketing-skills](https://www.skills.sh/brianrwagner/ai-marketing-skills) via skills.sh - 10.7K combined installs across 28 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)
**GitHub:** 465 stars, MIT license, main branch, last pushed 2026-11-14; 20 skill folders at the repository root, each holding a SKILL.md, plus shared scripts under scripts/.
**Category:** Marketing - 20 free AI-executed marketing skills (positioning, LinkedIn, content, outreach, audits)
**Quality Tier:** 🟡 Yellow - 14 Warn cells across the 20 sampled listings and no Fail; Snyk draws most of the warnings.

Brian Wagner (brianrwagner) publishes 20 free marketing skills that the agent executes rather than reads. Built for Claude Code as the native target, the same plain-markdown SKILL.md files also work with Codex, ChatGPT, Cursor and Grok. The suite spans positioning and strategy, content and authority, research and intelligence, conversion and sales, and productivity and operations.

The skills.sh install index lists 28 entries at 10.7K combined installs, but the current repository holds 20 skill folders. Eight older listings (de-ai-ify, reddit-insights, last30days, youtube-summarizer, plan-my-day, newsletter-creation-curation, go-mode and meeting-prep-cc) still carry install counts but no longer have folders in the tree. The November 2026 v4.0 release folded the former premium skills (Founder Intelligence, Competitor Intel Brief, Brand Voice Extractor, Brand Positioning Audit and the full AI Discoverability Audit) into the free library.

## Installation

The README recommends the repository's own installer for anything other than Claude Code:

```bash
git clone https://github.com/BrianRWagner/ai-marketing-claude-code-skills.git
cd ai-marketing-claude-code-skills
bash scripts/install.sh
```

The installer auto-detects Claude Code, Cursor and Windsurf and walks through the rest. Three flags are documented:

```bash
bash scripts/install.sh --all              # install to every detected platform
bash scripts/install.sh --platform=cursor  # specific platform only
bash scripts/install.sh --dry-run          # preview without writing files
```

For a single Claude Code profile the README's manual route is a flat copy:

```bash
mkdir -p ~/.claude/skills
cp -r ai-marketing-claude-code-skills/* ~/.claude/skills/
```

List the skills before choosing, and convert to a platform format (Cursor rules, for example):

```bash
bash scripts/list-skills.sh
bash scripts/convert.sh --platform=cursor --output-dir=./.cursor/rules
bash scripts/convert.sh --all
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| de-ai-ify | 602 | Removes AI-sounding writing patterns |
| linkedin-profile-optimizer | 575 | Audit and rewrite a LinkedIn profile with an AI visibility checklist |
| reddit-insights | 524 | Reddit research and community sentiment |
| voice-extractor | 507 | Extract and document a writing voice from samples |
| homepage-audit | 505 | Conversion audit for a homepage or landing page |
| linkedin-authority-builder | 502 | Build a LinkedIn content system for thought leadership |
| last30days | 491 | 30-day topic and trend research |
| content-idea-generator | 491 | Generate content ideas rooted in positioning |
| youtube-summarizer | 475 | Summarize YouTube videos |
| positioning-basics | 472 | Nail positioning and value proposition |
| cold-outreach-sequence | 471 | Build personalized LinkedIn and email outreach sequences |
| plan-my-day | 462 | Plan the day's priorities |
| case-study-builder | 457 | Turn client wins into formatted case studies |
| newsletter-creation-curation | 448 | Newsletter creation and curation |
| marketing-principles | 444 | Apply timeless marketing principles to decisions |
| ai-discoverability-audit | 427 | Audit brand visibility in AI search |
| daily-briefing-builder | 427 | Generate a morning brief with priorities and weather |

The remaining 11 indexed listings range from 9 to 420 installs.

The install index carries 28 listings against 20 skill folders in the current tree. Eight listings still carry install counts but have no same-named folder in the current checkout: de-ai-ify, reddit-insights, last30days, youtube-summarizer, plan-my-day, newsletter-creation-curation, go-mode and meeting-prep-cc.

## Why This Matters for Hermes Agents

Most marketing output an agent produces is generic because the input was generic. A skill with a stated output format forces the agent to collect the inputs that format requires, which is why positioning-basics asks who the alternative is before it writes a value proposition. For a builder, the leverage sits in the reuse skills: case-study-builder and testimonial-collector turn material a business already owns into collateral it does not have, and cold-outreach-sequence turns a list of prospects into a system instead of one-off messages. The two research skills are worth evaluating separately. ai-discoverability-audit measures how a brand appears in ChatGPT, Perplexity, Claude and Gemini, a space where most tools charge for the measurement, and homepage-audit returns a ranked list of conversion fixes rather than advice. An agent installing from the index should expect the 20 folders in the current tree rather than the 28 listings the index reports.

## Usage

| You say | What happens |
|---|---|
| "Audit my homepage for conversion" | homepage-audit works its checklist and returns findings ordered by expected impact |
| "Who is this product actually for?" | positioning-basics returns a for-who, against-what statement instead of adjectives |
| "Build me a cold outreach sequence for e-commerce founders" | cold-outreach-sequence produces a multi-touch LinkedIn and email sequence |
| "How do we show up in ChatGPT?" | ai-discoverability-audit reports which queries surface the brand and where it is missing |
| "Turn this client win into a case study" | case-study-builder structures the result and mechanism into a formatted case study |
| "Optimize my LinkedIn profile" | linkedin-profile-optimizer scores each section and rewrites the headline and about copy |
| "Capture my writing voice for future drafts" | voice-extractor turns samples into a reusable voice guide |

## Verification

Confirm a skill body resolves on the main branch before relying on it:

```bash
curl -fsSL https://raw.githubusercontent.com/BrianRWagner/ai-marketing-claude-code-skills/main/ai-discoverability-audit/SKILL.md | head -8
```

It should open with frontmatter naming the skill and its trigger phrases. Read the installer before running it, since it writes into every detected agent directory:

```bash
curl -fsSL https://raw.githubusercontent.com/BrianRWagner/ai-marketing-claude-code-skills/main/scripts/install.sh | head -40
```

After copying, list the skills directory and count the folders against the 20 SKILL.md files in the tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| de-ai-ify | Pass | Pass | Pass |
| linkedin-profile-optimizer | Pass | Pass | Pass |
| reddit-insights | Pass | Pass | Warn |
| voice-extractor | Pass | Pass | Pass |
| homepage-audit | Pass | Pass | Warn |
| linkedin-authority-builder | Pass | Pass | Pass |
| last30days | Pass | Warn | Warn |
| content-idea-generator | Pass | Pass | Warn |
| youtube-summarizer | Warn | Warn | Warn |
| positioning-basics | Pass | Pass | Warn |
| cold-outreach-sequence | Pass | Pass | Warn |
| plan-my-day | Pass | Pass | Pass |
| case-study-builder | Pass | Pass | Pass |
| newsletter-creation-curation | Pass | Pass | Pass |
| marketing-principles | Pass | Pass | Pass |
| ai-discoverability-audit | Pass | Pass | Warn |
| daily-briefing-builder | Pass | Pass | Pass |
| social-card-gen | Pass | Pass | Warn |
| testimonial-collector | Pass | Pass | Warn |
| go-mode | Pass | Pass | Warn |

Across the 20 sampled skills, 46 of 60 scanner cells pass, 14 are Warn and none Fail. Snyk accounts for most of the warnings, and youtube-summarizer is the only listing with a Gen Agent Trust Hub Warn.

## Limitations

- Snapshot data, verified 2026-11-30: 10,736 combined installs across 28 indexed listings; 465 GitHub stars; MIT license; last pushed 2026-11-14. Counts drift over time.
- The install index outruns the tree: 28 indexed listings against 20 skill folders, and eight listings (de-ai-ify, reddit-insights, last30days, youtube-summarizer, plan-my-day, newsletter-creation-curation, go-mode, meeting-prep-cc) have no same-named folder in the current checkout, so their current behavior is undocumented here.
- The installer writes into every detected agent directory. Review scripts/install.sh before running it on a machine with several agent platforms installed.
- The suite is built for Claude Code as the native target. Cursor and Windsurf are supported through the convert script, and other assistants need a manual SKILL.md paste.
- The library is English-language and US-market shaped, so platform-specific LinkedIn and X advice may lag those platforms.

## Related

- [Aaron Marketing Skills - Full Marketing Department Setup](/hermes/skills/catalog/aaron-marketing-skills-setup)
- [Swan GTM Skills - Go-to-Market Suite Setup](/hermes/skills/catalog/swan-gtm-skills-setup)
- [Threads Growth Skill Setup](/hermes/skills/catalog/threads-growth-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the execution mode. After v4.1 every skill supports quick, standard and deep, and saying which you want is faster than re-prompting a shallow result.
- Give positioning-basics the competitor page URL rather than the competitor name; the skill needs the alternative's claims, not its logo.
- Run voice-extractor before linkedin-authority-builder. The second writes in a voice, and without samples that voice is the model's default.
- Audit before you generate. Running ai-discoverability-audit first tells you which queries to write for, cheaper than writing and then measuring.
- Re-check the skills.sh security pages before production use; the verdicts above are a snapshot from 2026-11-30.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
