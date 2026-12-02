---
title: "Skill Stack - Context Engineering Skills Setup"
description: "cdeistopened/skill-stack: 2.9K combined installs across 44 listings. Context-engineering skills marketplace and newsletter for creative intelligence."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skill-stack-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "context engineering", "content creation", "writing", "video", "voice"]
---

# Skill Stack - Setup Guide

**Source:** [cdeistopened/skill-stack](https://skills.sh/cdeistopened/skill-stack) via skills.sh - 2.9K combined installs across 44 indexed listings

**GitHub:** [cdeistopened/skill-stack](https://github.com/cdeistopened/skill-stack), 32 stars, MIT license, branch main, last pushed 2026-07-08, not archived. Skills live in .claude/skills/<name>/SKILL.md in Claude Code format with a public/skills/ mirror; the README describes the folder as 22+ content skills.

**Category:** Context engineering - content skills for writing, voice, video, and publishing

**Quality Tier:** 🟡 Yellow. 10 of 44 skills sampled: 29 Pass, 1 Warn, 0 Fail verdicts across the three scanners.

cdeistopened/skill-stack is a newsletter and skills marketplace about context engineering: teaching AI what you know so it can work the way you think. Its core thesis is that model intelligence is no longer the limit; your ability to engineer context is. The author, Charlie Deist (@chdeist), is Head of Content at OpenEd, a producer for the Naval Podcast, and author of Commanding the Page.

The repo carries 44 indexed listings on skills.sh for a combined 2,879 installs, all content-transformation skills: YouTube scripts and titles, image prompts, anti-AI writing, Amazon KDP category research, hooks and headlines, ghostwriting, voice matching, and video captions. The skills sit under .claude/skills/ in Claude Code format with a public/skills/ mirror, and the site is built on React, Vite, TypeScript, and Convex. The table below shows the eight listings with the most installs.

## Installation

The repo README documents the website development loop (npm install, npm run dev, npm run sync) but no skills install command. Use the npx skills form the skills.sh listing implies:

```bash
npx skills add cdeistopened/skill-stack
```

Skills sit under .claude/skills/<name>/SKILL.md in Claude Code format, with a public/skills/ mirror of the published set.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| youtube-scriptwriting | 1,056 | Structured checkpoint workflow from raw idea to polished YouTube script |
| image-prompt-generator | 296 | Gemini image generation for thumbnails, social posts, and headers |
| anti-ai-writing | 235 | Strip AI tells from drafts into authentic human prose |
| amazon-category-research | 226 | KDP category selection with BSR analysis and ghost-category avoidance |
| hook-and-headline-writing | 87 | 15 proven formulas plus sticky techniques for hooks and headlines |
| youtube-title-creator | 80 | High-CTR titles and thumbnails matched to 119 Creator Hooks formulas |
| ghostwriter | 77 | Turn transcripts and notes into polished prose with a distinctive voice |
| video-caption-creation | 67 | Short-form captions and hooks with platform-specific optimization |

The remaining 36 indexed listings range from 6 to 44 installs.

## Why This Matters for Hermes Agents

Skill Stack is a strong worked example of the context-engineering premise: instead of more model capability, the skills encode reusable prompts, workflows, and voice patterns so an agent produces output the way its user thinks. The voice pipeline is the notable pattern: voice-matching-wizard and voice-analyzer turn writing samples into a codified voice style, and ghostwriter plus anti-ai-writing apply that style to fresh drafts. The top skill, youtube-scriptwriting, shows the value of a checkpointed workflow (research, hook, structure, body, editing) where each phase has a concrete deliverable the agent can hand back. anti-ai-writing is worth reading for its concrete AI-tell detection patterns, useful well beyond this publisher. Because each skill is single-purpose and loads by description match, the 44-skill surface stays cheap to browse even as it spans writing, voice, video, and publishing.

## Usage

| You say | What happens |
|---|---|
| "Write a YouTube script from this transcript" | youtube-scriptwriting walks research, hook, structure, and body through checkpoints |
| "This AI draft reads like AI" | anti-ai-writing detects the tells and rewrites toward authentic prose |
| "Make thumbnails for this post" | image-prompt-generator brainstorms concepts, picks a direction, and generates via the Gemini API |
| "Match the way I write" | voice-matching-wizard analyzes samples and produces a reusable voice skill |
| "Which KDP category should my book use?" | amazon-category-research weighs BSR and ghost categories for the 3-category decision |
| "Give me 10 headline options" | hook-and-headline-writing applies the formulas and the 4 U's test, then picks the best |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/cdeistopened/skill-stack/main/.claude/skills/youtube-scriptwriting/SKILL.md
```

The canonical Claude Code skills live under .claude/skills/; the site also publishes a separate set under public/skills/ with a manifest.json.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| youtube-scriptwriting | Pass | Pass | Pass |
| image-prompt-generator | Pass | Pass | Pass |
| anti-ai-writing | Pass | Pass | Pass |
| amazon-category-research | Pass | Pass | Warn |
| hook-and-headline-writing | Pass | Pass | Pass |
| youtube-title-creator | Pass | Pass | Pass |
| ghostwriter | Pass | Pass | Pass |
| video-caption-creation | Pass | Pass | Pass |
| voice-matching-wizard | Pass | Pass | Pass |
| voice-analyzer | Pass | Pass | Pass |

Nine of the 10 sampled skills returned Pass from all three scanners; amazon-category-research carries a single Snyk Warn. The remaining 34 skills have no published verdicts.

## Limitations

- Snapshot data, verified 2026-12-02: 2,879 combined installs across 44 indexed listings; 32 GitHub stars; MIT license; last pushed 2026-07-08. Counts drift over time.
- Only 10 of 44 skills have published security verdicts; the remaining 34 are un-sampled.
- The README is a website and marketplace README, not an agent install guide: it documents npm install, npm run dev, and npm run sync, and no skills install command, so the npx skills form above comes from the skills.sh listing.
- Skills live in two trees that overlap but are not identical: .claude/skills/ (Claude Code format) and public/skills/ (the site's published set with a manifest.json). The repo also vendors Anthropic's official skills under .claude/skills/anthropic-skills/skills/, which covers the docx, pdf, pptx, xlsx, canvas-design and related listings near the tail.
- The skills are prompt-and-workflow guides for writing, voice, video, and publishing, not executable tooling or MCP servers.

## Related

- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)
- [Research Workflow Skills - Academic Research Setup](/hermes/skills/catalog/research-workflow-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Skills load by description match, so phrase the task (write a script, remove AI tells, match a voice) and the right skill loads without you naming it.
- The voice pipeline is the suite's spine: voice-matching-wizard or voice-analyzer turns samples into a reusable voice skill, then ghostwriter and anti-ai-writing apply it to drafts.
- Review a skill's SKILL.md before relying on it; these are prompt-and-workflow guides, not code.
- Install the publisher once and let description matching surface the right skill instead of browsing the 44 listings by name.
- The README describes the skills folder as 22+ content skills; confirm a skill exists in the current tree before depending on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
