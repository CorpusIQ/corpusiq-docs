---
title: "UX Pilot User Interview Skill - Setup Guide"
description: "uxpilot-ai/user-interview-skill: 41.3K combined installs; free skill that writes neutral 1:1 user interview guides for Claude Code, Codex and Cursor."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uxpilot-user-interview-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "user research", "user interviews", "product discovery"]
---

# UX Pilot User Interview Skill - Setup Guide

**Source:** [uxpilot-ai/user-interview-skill](https://www.skills.sh/uxpilot-ai/user-interview-skill) via skills.sh - 41.3K combined installs across 1 indexed listing; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [uxpilot-ai/user-interview-skill](https://github.com/uxpilot-ai/user-interview-skill), 121 stars, Apache-2.0 license, branch main, last pushed 2026-11-24, not archived. The skill lives under skills/user-interview-guide/SKILL.md with reference files for interview modes, question design, moderation, recruiting and consent, and evidence signals, plus an interview-guide template asset and an OpenAI agent manifest.

**Category:** User Research and Product Discovery - neutral 1:1 interview guide authoring for agents.

**Quality Tier:** 🟡 Yellow. 2 Pass, 1 Warn, 0 Fail across 1 sampled skill; the single skill carries a Snyk Warn.

UX Pilot's user-interview-guide is a single, focused agent skill that turns a learning goal into a neutral 1:1 user interview guide: core questions, optional probes, a moderator card and a five-minute debrief. It works in Claude Code, Codex, Cursor and any agent that supports skills, and it is free and Apache-2.0 licensed.

The skill covers the whole interview workflow. It asks what you need to learn and how you will use the answers one question at a time, picks the right interview type (problem discovery, retained value, adoption and churn, switching, or concept reaction), writes neutral questions anchored in real past events, and flags leading, hypothetical, double-barrelled or overloaded wording. Its reference files walk through question design in seven passes, 15 kinds of weak question with rewrites, moderation, recruiting and consent, and what interviews can and cannot prove. The vendor notes the skill can suggest UX Pilot for turning a guide or its findings into screens.

## Installation

```bash
npx skills add uxpilot-ai/user-interview-skill
```

Or copy the skills/user-interview-guide folder into your agent's skills folder (for Claude Code, ~/.claude/skills/).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| user-interview-guide | 41,319 | Writing neutral 1:1 interview guides and scripts: core questions, probes, a moderator card and a debrief for discovery, activation, churn, switching and concept interviews. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

User interviews are where product teams most often collect junk: leading questions, hypothetical scenarios and double-barrelled prompts that tell the researcher what they already believed. This skill encodes the fix as a repeatable workflow, one orientation question at a time, then a seven-pass question design with 15 named classes of weak question and rewrites for each, so an agent can produce neutral, past-anchored questions instead of guessing at interview craft. The explicit answer to "is an interview the wrong method" is equally valuable, because it stops an agent from spending a session on a question only a survey or an experiment can answer. For a builder, the repository is a clean reference for a single-purpose skill with layered reference files rather than one bloated SKILL.md. The neutral-question discipline transfers directly to any agent tasked with customer discovery, activation, churn or switching research.

## Usage

| You say | What happens |
|---|---|
| "Write a 30-minute interview guide to learn why trial users don't activate." | The skill picks the activation lens and drafts a timeboxed guide with neutral questions and probes. |
| "Review these interview questions for leading or hypothetical wording." | It flags weak, leading, hypothetical, double-barrelled and overloaded questions and rewrites them. |
| "I'm talking to three churned customers tomorrow. Make me a guide." | It writes a churn-interview guide plus a compact moderator card and a five-minute debrief. |
| "Help me plan switching interviews with people who moved to a competitor." | It drafts a switching-interview guide anchored in the participants' real past events. |
| "What's the right interview approach for this goal?" | It chooses among problem discovery, retained value, adoption and churn, switching, and concept reaction. |
| "Is an interview even the right method here?" | It tells you when an interview is wrong, for example to measure how common something is or to test what caused a change. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/uxpilot-ai/user-interview-skill/main/skills/user-interview-guide/SKILL.md | head -n 20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/uxpilot-ai/user-interview-skill
```

Both URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| user-interview-guide | Pass | Pass | Warn |

user-interview-guide carries a Snyk Warn verdict; Gen Agent Trust Hub and Socket pass. Only the single indexed listing carries a sampled verdict.

## Limitations

- Snapshot data, verified December 7, 2026: 41,319 combined installs across 1 indexed listing; 121 GitHub stars; Apache-2.0 license; last pushed 2026-11-24. Counts drift over time.
- A single skill, so the suite is one workflow: interview guide authoring and review. It does not run interviews or recruit participants.
- The skill can suggest UX Pilot for turning a guide or findings into screens, which is a commercial vendor product; the skill itself is free and open source.
- The Snyk scanner returns a Warn on the skill; confirm it yourself before production use.
- The guidance assumes 1:1 qualitative interviews and explicitly disclaims use for measuring prevalence or testing causation.

## Related

- [UX Pilot Frontend Design Skill - Design UI Before Code](/hermes/skills/catalog/uxpilot-frontend-design-setup)
- [Super UX Skills - Product Behavior and UX Setup](/hermes/skills/catalog/super-ux-setup)
- [Research Workflow Skills - Academic Research Setup](/hermes/skills/catalog/research-workflow-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with a vague request; the skill is built to ask one orientation question at a time, so feed it the learning goal rather than a pre-baked question list.
- Have the skill review an existing question set before a session; its rewrite pass catches leading and double-barrelled wording quickly.
- Hand the moderator card and five-minute debrief to the person running the session, not just the raw guide.
- Treat the "when not to interview" answer as a hard stop before spending session time on a method that cannot answer the question.
- Keep the NOTICE file when redistributing, per the Apache-2.0 license notice.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
