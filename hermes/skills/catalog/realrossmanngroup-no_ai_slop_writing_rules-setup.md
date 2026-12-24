---
title: "No AI Slop Writing Rules - Rossmann Voice Setup"
description: "realrossmanngroup/no_ai_slop_writing_rules: 0.8K combined installs across 2 listings; anti-slop writing rules plus a Louis Rossmann voice profile."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/realrossmanngroup-no_ai_slop_writing_rules-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "anti-slop", "voice"]
---

# No AI Slop Writing Rules - Setup Guide

**Source:** [realrossmanngroup/no_ai_slop_writing_rules](https://www.skills.sh/realrossmanngroup/no_ai_slop_writing_rules) via skills.sh - 0.8K combined installs across 2 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 727 stars, no LICENSE file, `main` branch, last pushed 2026-05-30, skills mirrored under both `skills/<name>/SKILL.md` and `.claude/skills/<name>/SKILL.md`, 11 files.
**Category:** Writing quality and voice: anti-slop rules plus a data-driven voice profile.
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

realrossmanngroup/no_ai_slop_writing_rules is a portable Agent Skills package for writing in Louis Rossmann's voice without AI slop. It is general-purpose: essays, scripts, posts, documentation, emails, anything made of sentences, and it is not tied to any wiki, CMS or publishing system.

The package gives an agent two things. First, a hard rule set that strips the patterns marking machine-generated text: em dashes, intensifiers, filler phrases, hollow statements, fabricated facts, AI transition words, dramatic headings and the rest. Second, a data-driven voice profile built from corpus analysis of 513,683 words of Rossmann's writing, with testable-number density, high sentence-length variance, claim-then-proof structure and contempt shown through precision rather than adjectives.

## Installation

```bash
npx skills add realrossmanngroup/no_ai_slop_writing_rules
```

Skills install to `.agents/skills/` in your project. As a Claude Code plugin, run `/plugin marketplace add realrossmanngroup/no_ai_slop_writing_rules` then `/plugin install no-ai-slop-writing-rules`. To install by hand, clone the repo and copy the folders:

```bash
git clone https://github.com/realrossmanngroup/no_ai_slop_writing_rules.git
cp -r no_ai_slop_writing_rules/skills/* your-project/.agents/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| no-ai-slop | 484 | Rules and worked examples for prose that does not read like AI-generated slop. |
| rossmann-voice | 297 | Louis Rossmann voice profile: number density, sentence-length variance, claim-then-proof. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

An agent that writes prose for a human needs an explicit negative: the list of tells that make output read as machine-generated, and a self-check that runs against that list before anything is returned. This package is that negative, written down and stealable.

The voice skill is the rarer asset. It is not a style sheet of adjectives but a statistical fingerprint extracted from a half-million-word corpus, so an agent can match sentence-length variance and number density the way it would match a formatting rule, instead of guessing at what "blunt" means.

For builders, the two skills separate cleanly: no-ai-slop is the safety rail that applies to every output, and rossmann-voice is the optional persona that applies when someone asks for it. Both are worked examples, because every file in the repo obeys its own rules.

## Usage

| You say | What happens |
|---|---|
| "This reads like AI slop, fix it" | Loads no-ai-slop and strips the tells, then runs the self-check against the banned-words reference. |
| "Write this in Louis Rossmann's voice" | Loads rossmann-voice and applies the number-density and claim-then-proof rules. |
| "Add anti-slop rules to my project" | Copies the skills into `.agents/skills/` so every agent in the repo reads them first. |
| "Review my draft before I send it" | Runs the output against the detection reference and flags leftover tells. |
| "Make this doc read like a person wrote it" | Applies both skills so the prose reads human while staying accurate. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/realrossmanngroup/no_ai_slop_writing_rules/main/skills/no-ai-slop/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/realrossmanngroup/no_ai_slop_writing_rules/main/skills/rossmann-voice/SKILL.md | head -12
```

After installing, read `skills/no-ai-slop/references/ai-writing-detection.md` to confirm the full banned-words reference is present before relying on the self-check.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| no-ai-slop | Pass | Pass | Pass |
| rossmann-voice | Pass | Pass | Pass |

Both indexed listings were sampled and every verdict is Pass across all three scanners: 6 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 781 combined installs across 2 indexed listings; 727 GitHub stars; no LICENSE file; last pushed 2026-05-30. Counts drift over time.
- The voice profile examples are repair-themed because that is what the source corpus covers; the traits themselves are structural and apply to any subject.
- The anti-slop rules ban em dashes, filler and AI transition words, so outputs will read terse and plain by design.
- There is no LICENSE file, so treat reuse terms as unspecified despite the open README.
- Only 2 listings exist, so the sample coverage is complete but small.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [CC Polymath - Atomic Skills Discovery Setup Guide](/hermes/skills/catalog/rand-cc-polymath-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat every file in the repo as a worked example; it obeys its own rules, so reading it teaches the voice.
- Run the banned-words self-check on any prose before you return it, not after.
- Use no-ai-slop for every output and rossmann-voice only when the persona is explicitly wanted.
- Keep the two skills separate: the rules are the guardrail, the voice is optional style.
- The claim-then-proof structure is the single highest-value rule to copy into any writer persona.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
