---
title: "Advise Project Approach - Evidence-First Planning Setup"
description: "aaravkashyap12/advise-project-approach: 0.5K combined installs across 1 listing; evidence-first project planning and stack advice skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aaravkashyap12-advise-project-approach-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "project planning", "architecture", "stack selection"]
---

# Advise Project Approach - Setup Guide

**Source:** [aaravkashyap12/advise-project-approach](https://www.skills.sh/aaravkashyap12/advise-project-approach) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 333 stars, MIT license, `main` branch, last pushed 2026-12-01, SKILL.md at skills/advise-project-approach/SKILL.md alongside an evals/ suite, .claude-plugin/plugin.json and a packaged dist archive.
**Category:** Project planning and evidence-first stack advice
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

aaravkashyap12/advise-project-approach is a portable project-planning skill. Its single SKILL.md loads in Codex, Claude Code, pi, Hermes and other Agent Skills-compatible harnesses, and it exists to replace vibes-based project advice with evidence: constraints, comparable real-world projects, tradeoffs, cost and lock-in, and the conditions under which a recommendation becomes wrong.

The repo is unusually rigorous for a skill: a 563-file evals/ suite, a packaged .skill archive, plugin metadata, and a v0.8.0 release that asks for empirical proof whenever a recommendation rests on a comparison.

## Installation

```bash
npx skills@latest add AaravKashyap12/advise-project-approach --skill advise-project-approach
```

Inspect the available skill before installing:

```bash
npx skills@latest add AaravKashyap12/advise-project-approach --list
```

Manual install: download dist/advise-project-approach.skill and upload it via your agent's skill settings, or copy the folder into the directory your harness scans:

```bash
cp -r skills/advise-project-approach <your-agent-skill-directory>/
```

Harness locations: pi (~/.agents/skills/ or ~/.pi/agent/skills/), Claude Code (~/.claude/skills/), Codex (~/.codex/skills/). Installing the skill needs only Node.js/npm; the packaged archive is a zip of the skill folder.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| advise-project-approach | 487 | Research and advise on how to approach a software project: architecture, stack, implementation strategy, cost tradeoffs and comparable real-world projects, before, during or after a build. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Hermes agent asked "what stack should I use" will otherwise answer from training-data vibes. advise-project-approach forces evidence first: real constraints, comparable real-world projects, tradeoffs, cost and lock-in, and the exact conditions under which the recommendation becomes wrong.

It is portable across Codex, Claude Code, pi and Hermes, and its runtime is one self-contained SKILL.md, so a builder can drop the same workflow into any Agent Skills-compatible harness. The v0.8.0 release goes further, marking recommendations that rest only on reasoning as provisional and requiring measurements for "faster" and "cheaper" claims.

For Hermes builders, the skill is a decision-quality upgrade: pre-build it researches and plans, mid-build it inspects the repo for what is actually wrong, and post-build it reviews against mature comparables.

## Usage

| You say | What happens |
|---|---|
| `What's the best way to build a self-hosted bookmark manager?` | Researches comparable projects and returns a build plan with tradeoffs. |
| `Research comparable projects before I start this.` | Finds and verifies similar real-world projects, separating what transfers from what does not. |
| `I'm halfway through building a Node/Express API. Is my approach right?` | Inspects the repo and returns a prioritized list of changes by impact. |
| `Review my finished project at github.com/owner/repo.` | Reviews the project against mature comparables and lists gaps to close. |
| `Should I use Postgres or SQLite for this?` | Weighs the two against constraints, cost and lock-in before recommending. |
| `Should I use Supabase/Firebase/Neon/Vercel, or will pricing hurt later?` | Distinguishes free-to-start from cheap-to-operate for the vendors in question. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/aaravkashyap12/advise-project-approach/main/skills/advise-project-approach/SKILL.md | head -12
```

The runtime skill spec lives in that file; everything else in the repo exists to package, explain, test or distribute it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| advise-project-approach | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. advise-project-approach carries Pass on the Gen Agent Trust Hub and Socket, and Warn on Snyk.

## Limitations

- Snapshot data, verified 2026-12-16: 487 combined installs across 1 indexed listing; 333 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- The skill's guardrails are instructions, not guarantees of model behavior; verify material advice and sources.
- The author's August 31 audit found real failures and did not show a general advantage over a no-skill baseline; treat eval results as historical observations, not calibrated quality.
- Portability across harnesses is a design contract, not proof of identical behavior in every host.
- Installing the skill does not need Python, but the developer-only build (scripts/package_skill.py, scripts/validate_skill.py) does.

## Related

- [Planning With Files - Agent Planning Methodology Setup](/hermes/skills/catalog/planning-with-files-setup)
- [Spec Kit Skills - Specify, Plan, Implement](/hermes/skills/catalog/speckit-agent-skills-setup)
- [Specsfy Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/specsfy-setup)
- [System Design Skills - Reasoning-Driven Architecture](/hermes/skills/catalog/system-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use --list before installing to inspect the available skill first.
- Copy the folder into your harness's skill directory for an offline install.
- Run the skill pre-build, mid-build and post-build; it changes mode by context.
- Ask "what not to build yet" to get the defer/avoid half of the decision.
- The packaged .skill archive is a zip of the skill folder; unzip it to read the runtime SKILL.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
