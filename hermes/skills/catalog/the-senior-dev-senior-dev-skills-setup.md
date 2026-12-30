---
title: "Senior Dev Skills - React Review and Interview Setup"
description: "the-senior-dev/senior-dev-skills: 0.3K combined installs across 4 listings; skills that review React like a senior and run interview practice."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/the-senior-dev-senior-dev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "react", "code review", "interview prep", "senior engineering"]
---

# Senior Dev Skills - Setup Guide

**Source:** [the-senior-dev/senior-dev-skills](https://www.skills.sh/the-senior-dev/senior-dev-skills) via skills.sh - 0.3K combined installs across 4 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 26 stars, MIT license, `main` branch, last pushed 2026-06-02, skills under `skills/<skill>/SKILL.md` with a `references/` knowledge catalog, 37 files.
**Category:** Senior engineering skills (React code review, interview practice, production-readiness principles)
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

Senior Dev Skills is a small suite by TheSeniorDev that packages senior-engineer judgement into two React skills: a code reviewer and an interactive interview. Both run on the same rules catalog, one file per dimension, plus Rules of Hooks, a patterns playbook, a severity rubric and curated docs.

The 4 indexed listings include the two live skills plus two older listings (react-interview and react-senior-review) with no counterpart in the current tree. The suite is MIT-licensed and explicitly opinionated: biased toward what holds up in production rather than a neutral checklist.

## Installation

```bash
npx skills@latest add the-senior-dev/senior-dev-skills
```

As a Claude Code plugin, run `/plugin marketplace add the-senior-dev/senior-dev-skills` then `/plugin install senior-dev-skills@senior-dev-skills` and restart.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| react-senior-interview | 132 | Interactive 10-question multiple-choice React interview with per-question feedback and a scored breakdown. |
| react-senior-code-review | 125 | Senior-level review of a React feature across structure, state, performance, types and styling, with prioritized findings. |
| react-interview | 5 | Listed with 5 installs but no counterpart SKILL.md in the current tree; the live interview skill is react-senior-interview. |
| react-senior-review | 3 | Listed with 3 installs but no counterpart SKILL.md in the current tree; the live review skill is react-senior-code-review. |

No indexed listings fall below the table cutoff; all 4 appear above.

## Why This Matters for Hermes Agents

The skills encode senior mental models as reusable rules: anti-useEffect (reach for derived state, event handlers and render-time computation first), server state lives in a query layer rather than useState, state pushed down to its consumer, and colocate before you share. For a Hermes agent that means review and interview output is grounded in a consistent, named rules catalog rather than generic advice.

The reviewer produces prioritized findings (Critical down to Nit) with file:line, the why, and a concrete fix, then asks per-finding whether to apply. The interview shifts difficulty by level and returns a score with a per-dimension breakdown. Both are opinionated by design, which is the point.

## Usage

| You say | What happens |
|---|---|
| "Review this React feature" | Loads react-senior-code-review and returns prioritized findings with file:line and concrete fixes. |
| "Interview me on React" | Loads react-senior-interview and runs a 10-question quiz that adapts to junior, mid or senior level. |
| "Quiz me on state and data flow" | Loads react-senior-interview with the state topic and asks questions drawn from that dimension. |
| "Audit this checkout screen's architecture" | Loads react-senior-code-review and checks structure, boundaries, state and data flow first. |
| "Is this effect really necessary" | Loads react-senior-code-review and applies the anti-useEffect rules before suggesting derived state. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/the-senior-dev/senior-dev-skills/main/skills/react-senior-code-review/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/the-senior-dev/senior-dev-skills/main/skills/react-senior-interview/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| react-senior-interview | Pass | Pass | Pass |
| react-senior-code-review | Pass | Pass | Pass |
| react-interview | not parsed | not parsed | not parsed |
| react-senior-review | not parsed | not parsed | not parsed |

The sample covers 4 of 4 indexed listings, with 6 Pass, 0 Warn and 0 Fail across the three scanners. The two live skills are clean; react-interview and react-senior-review returned not parsed.

## Limitations

- Snapshot data, verified 2026-12-29: 265 combined installs across 4 indexed listings; 26 GitHub stars; MIT; last pushed 2026-06-02. Counts drift over time.
- Two listings (react-interview and react-senior-review) have no counterpart in the current tree; only react-senior-code-review and react-senior-interview ship as skills.
- The skills are highly opinionated by design, biased toward production patterns rather than a neutral checklist.
- Planned additions (node-senior-review, typescript-senior-review, system-design-interview) are roadmap items, not shipped skills.

## Related

- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)
- [affectUI - React UI for AI Agents Setup](/hermes/skills/catalog/flohoeller-affectui-setup)
- [Interview Coach - Job Search Coaching Skill Setup](/hermes/skills/catalog/noamseg-interview-coach-skill-setup)
- [Dot Agent Skills - Coding Agent Workflow Setup](/hermes/skills/catalog/siviter-xyz-dot-agent-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Edit the canonical references in skills/react-senior-code-review/references/ and run scripts/sync-references.sh so both skills stay in sync.
- Invoke by name with a path: `/react-senior-code-review src/features/checkout`.
- Ask for the pattern by name when one fits; the skills name known patterns rather than giving generic advice.
- Interview at the right level: the skill asks junior, mid or senior and shifts difficulty to match.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
