---
title: "Crushable Wingman - Dating Conversation Coach Setup"
description: "yxp934/crushable-wingman-skill: 0.1K combined installs across 1 listing; texting and dating conversation coaching with context-first reply advice."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yxp934-crushable-wingman-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "conversation coaching", "texting", "relationship advice"]
---

# Crushable Wingman - Setup Guide

**Source:** [yxp934/crushable-wingman-skill](https://www.skills.sh/yxp934/crushable-wingman-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 49 stars, no LICENSE file, `main` branch, last pushed 2026-10-28, single skill at the repository root (`SKILL.md`) with references and a local memory store script, 13 files.
**Category:** Texting and dating conversation coaching (reply options, screenshot transcripts, relationship analysis, date ideas)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

yxp934/crushable-wingman-skill is an agent skill that coaches texting and dating conversations with a context-first, no-manipulation rule. The single skill (crushable-wingman) recommends one reply plus 3 to 5 labeled alternatives, transcribes chat screenshots, analyzes relationships from shared signals, and suggests date ideas.

Context is stored locally as plain Markdown (profiles, per-person snapshots and append-only session logs) under ~/.codex/state/crushable-wingman/, managed by a small Python store script. The skill ships an OpenAI Codex config and ground rules that forbid harassment, coercion, stalking, doxxing, impersonation and deception.

## Installation

Install the skill with the skills CLI:

```bash
npx skills add yxp934/crushable-wingman-skill
```

The skill works with coding agents that support Agent Skills (it ships an OpenAI Codex config in agents/openai.yaml). State lives in ~/.codex/state/crushable-wingman/ and can be relocated with the CRUSHABLE_WINGMAN_STATE_DIR environment variable.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| crushable-wingman | 125 | Texting and dating conversation coaching: reply options, screenshot transcript, relationship analysis, date ideas. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Conversation coaching is a use case where a model's default output is exactly what you do not want: confident, one-sided advice that assumes the other person's intent. This skill is built around the opposite, asking for the missing context before guessing and grounding every reading in what the user actually shared.

For a Hermes agent, the skill's structure is the transferable part: it recommends one reply with the tradeoff explained, offers alternatives labeled by tone, and plans follow-ups for both warm and quiet outcomes. Its ground rules are explicit and worth copying into any agent that gives relationship or communication advice: no manipulation, no coercion, and a default to respectful directness when consent is unclear.

## Usage

| You say | What happens |
|---|---|
| "Help me reply to this text" | crushable-wingman recommends one reply plus 3 to 5 labeled alternatives. |
| "Read this screenshot of our chat" | crushable-wingman transcribes the visible text and marks uncertainty before advising. |
| "What does this mean?" | crushable-wingman offers 2 to 3 interpretations grounded in what you shared. |
| "Suggest a date" | crushable-wingman proposes 2 to 3 concrete plans with timing and an invitation. |
| "What should I ask them?" | crushable-wingman asks 2 to 4 clarifying questions when context is missing. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yxp934/crushable-wingman-skill/main/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and that the local state directory is writable before the first reply.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| crushable-wingman | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell sits in Snyk. The skill stores conversation context locally as Markdown and ships explicit anti-harassment and anti-deception ground rules.

## Limitations

- Snapshot data, verified 2027-01-02: 125 combined installs across 1 indexed listing; 49 GitHub stars; no LICENSE file; last pushed 2026-10-28. Counts drift over time.
- The repository carries no LICENSE file, so treat the skill as all-rights-reserved by default before reuse.
- Conversation context is stored as plain local Markdown, so it is only as private as the machine it runs on.
- The skill advises on emotionally sensitive topics; its output should be treated as coaching, not a substitute for judgment.
- With a single listing, the coverage of this guide is narrow; the skill has no sibling skills to fall back on.

## Related

- [Hinge Profile Optimizer - Dating Profile Audit Skill Setup](/hermes/skills/catalog/b1rdmania-hinge-profile-optimizer-setup)
- [Humanizer - Anti-AI-Slop Text Humanizer Setup Guide](/hermes/skills/catalog/humanizer-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)
- [Unslop - De-AI Writing Skill for Agents](/hermes/skills/catalog/unslop-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Share the relevant context (who, what, how long) before asking for a reply so the advice is grounded.
- Treat the reply as a tradeoff to choose from, not a script to send verbatim.
- Confirm the screenshot transcript is correct before acting on advice drawn from it.
- Let the local memory store build profiles so you do not repeat context each session.
- Respect the ground rules: no manipulation, and default to direct, respectful communication when unsure.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
