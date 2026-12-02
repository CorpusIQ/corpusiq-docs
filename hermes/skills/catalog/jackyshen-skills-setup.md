---
title: "Trainer Skills - Consultant and Workshop Toolkit Setup"
description: "mebusw/awesome-jackyshen-skills: 3.0K combined installs across 21 indexed listings. Trainer and consultant skills built on McKinsey and ORID."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jackyshen-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "trainer", "consultant", "workshop"]
---

# Trainer Skills - Setup Guide

**Source:** [mebusw/awesome-jackyshen-skills](https://www.skills.sh/mebusw/awesome-jackyshen-skills) via skills.sh - 3.0K combined installs across 21 indexed listings.

**GitHub:** [mebusw/awesome-jackyshen-skills](https://github.com/mebusw/awesome-jackyshen-skills), 4 stars, MIT license, branch main, last pushed 2026-04-18, not archived. Ten skills live in skills/<name>/SKILL.md, with my-writing-style and release-skills under .claude/skills/, plus a bilingual English and Chinese README.

**Category:** Trainer and consultant enablement - workshop design, video and article scripts, quizzes, facilitation frameworks.

**Quality Tier:** 🟢 Green. 10 of 21 listings sampled: 30 Pass, 0 Warn, 0 Fail verdicts across the three scanners.

mebusw/awesome-jackyshen-skills is a trainer and consultant toolkit packaged as agent skills. It turns workshop design, course scripting, quiz authoring and facilitation prompts into load-on-demand skills, each grounded in a named methodology: McKinsey frameworks (MECE, the Pyramid Principle, SCQA), Training from the Back of the Room, ORID facilitation, Bloom's Taxonomy, and NLP patterns.

The collection is harness-agnostic: it works in Claude Code and via npx skills. Skills activate automatically from a description match, and the README also lists explicit slash commands for each. The install index lists 21 listings; the table below shows the 9 with 20 or more installs.

## Installation

Prerequisites from the README: a Node.js environment and the ability to run `npx bun` commands.

```bash
npx skills add mebusw/awesome-jackyshen-skills
```

Claude Code plugin alternative:

```
/plugin marketplace add mebusw/awesome-jackyshen-skills
/plugin install /jackyshen-design-workshop-outline@awesome-jackyshen-skills
/plugin install /jackyshen-list-methods@awesome-jackyshen-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jackyshen-gen-short-video-script | 2,733 | 30s-3min short video scripts for WeChat Channels, Douyin, Xiaohongshu, TikTok and Reels |
| jackyshen-write-wechat-article | 75 | Engaging WeChat Official Account articles with the Pyramid Principle |
| jackyshen-seedance-promptor | 32 | Storyboard prompts for Seedance 2.0 |
| jackyshen-gen-recording-course-script | 28 | Recorded video course scripts with curriculum and production guidance |
| jackyshen-design-workshop-outline | 21 | Workshop outlines with MECE structure, TfBR 4Cs and VAK-inclusive learning |
| jackyshen-design-quiz | 20 | Quiz questions and knowledge checks tied to learning objectives |
| jackyshen-create-opening-remarks | 20 | Opening speeches, icebreakers and intros for training sessions |
| jackyshen-create-invitation-email | 20 | Invitation emails for training programs, workshops and events |
| my-writing-style | 20 | Jacky Shen's practitioner writing style for agile and technical leadership |

The remaining 12 indexed listings range from 1 to 19 installs.

## Why This Matters for Hermes Agents

This is a strong reference for methodology-backed skill design. Each skill is grounded in a named framework (MECE, the Pyramid Principle, SCQA, TfBR, ORID, Bloom's Taxonomy, NLP patterns) rather than free-form advice, and the foundational jackyshen-list-methods skill centralizes those methodologies so the other skills can reference them instead of restating them. Skills open with descriptions that name the exact phrasings a user types, so the right one loads on description match without explicit invocation. Because only the name and description sit in context until a skill matches, the 21-listing surface stays cheap to browse. The bilingual README and the mix of content-generation skills (video, article, quiz) with facilitation-method skills make it a compact model for a trainer-focused suite.

## Usage

| You say | What happens |
|---|---|
| "Write a short video script for Douyin" | jackyshen-gen-short-video-script drafts a 30s-3min script for the named platform |
| "Generate a workshop outline for leadership training" | jackyshen-design-workshop-outline builds a MECE-structured agenda with TfBR 4Cs design |
| "Create quiz questions for after the class" | jackyshen-design-quiz generates questions tied to the learning objectives |
| "Write an invitation email for our training program" | jackyshen-create-invitation-email drafts the mass email |
| "What McKinsey frameworks apply here?" | jackyshen-list-methods explains MECE, PREP, SCQA and the other methodologies |
| "Write a WeChat article on this topic" | jackyshen-write-wechat-article drafts an article with the Pyramid Principle and hooks |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/mebusw/awesome-jackyshen-skills/main/skills/jackyshen-gen-short-video-script/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jackyshen-gen-short-video-script | Pass | Pass | Pass |
| jackyshen-write-wechat-article | Pass | Pass | Pass |
| jackyshen-seedance-promptor | Pass | Pass | Pass |
| jackyshen-gen-recording-course-script | Pass | Pass | Pass |
| jackyshen-design-workshop-outline | Pass | Pass | Pass |
| jackyshen-design-quiz | Pass | Pass | Pass |
| jackyshen-create-opening-remarks | Pass | Pass | Pass |
| jackyshen-create-invitation-email | Pass | Pass | Pass |
| my-writing-style | Pass | Pass | Pass |
| jackyshen-list-methods | Pass | Pass | Pass |

All 10 sampled listings returned Pass from all three scanners. The remaining 11 listings have no published verdicts.

## Limitations

- Snapshot data, verified 2026-12-02: 3,035 combined installs across 21 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-04-18. Counts drift over time.
- Scope is a single author's trainer toolkit (ten content and method skills plus two personal skills), not a broad multi-author library.
- The English README is complete, but the my-writing-style skill and the Chinese README (README.zh-cn.md) ship descriptions in Chinese.
- Only 10 of 21 listings have published security verdicts; the rest are un-sampled.
- Install requires the npx skills CLI or the Claude Code plugin marketplace; there is no npm package or other registry entry.

## Related

- [Corporate Role Skills - Role-Based Claude Skills Setup](/hermes/skills/catalog/corporate-role-skills-setup)
- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Skills load by description match, so you rarely name one; phrase the task and the right skill loads.
- To invoke a skill deliberately, name it: "use the jackyshen-design-workshop-outline skill."
- Ask jackyshen-list-methods first to ground a task in MECE, SCQA, ORID or TfBR before generating content.
- Install the whole set and let description matching pick the skill, rather than hunting for one.
- The video and article skills target Chinese social platforms (WeChat Channels, Douyin, Xiaohongshu); confirm the platform before generating.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
