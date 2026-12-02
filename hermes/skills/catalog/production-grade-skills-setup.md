---
title: "Production Grade Skills - Agent Engineering Setup"
description: "a-tokyo/agent-skills: 2.8K combined installs across 6 indexed listings. Production-grade engineering, verification and skill authoring for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/production-grade-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "code quality", "skill authoring"]
---

# Production Grade Skills - Setup Guide

**Source:** [a-tokyo/agent-skills](https://www.skills.sh/a-tokyo/agent-skills) via skills.sh - 2.8K combined installs across 6 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [a-tokyo/agent-skills](https://github.com/a-tokyo/agent-skills), 18 stars, MIT license, branch main, last pushed 2026-11-08, not archived. Skills live in skills/<name>/SKILL.md, with .agents/skills/ and .claude/skills/ copies of two additional reference skills.

**Category:** Software Engineering - production-grade coding and agent skill authoring

**Quality Tier:** 🟠 Orange. 6 of 6 skills sampled: 14 Pass, 3 Warn, 1 Fail verdicts across the three scanners. Fail skill: app-ai-guardrails (Snyk); Warn skills: production-grade and tribunal (Snyk), create-skill-autoresearch (Gen Agent Trust Hub).

a-tokyo/agent-skills is a collection of reusable agent skills for AI coding assistants, compatible with Cursor, Claude Code, Codex, and 40+ agents via npx skills. Six skills are indexed: production-grade, tribunal, database-documentation, create-skill-autoresearch, app-ai-guardrails, and tailwind-v3-to-v4-migration.

The collection centers on engineering rigor: a principle-engineering posture for production-grade code, a doer-verifier-panel consensus loop for shipping decisions, and database documentation with provable schema parity. It also authors skills, with create-skill-autoresearch a factory that builds production-grade skills and tribunal its verifier. The repo additionally ships two reference skills (skill-creator and writing-great-skills, the latter from mattpocock/skills per the README) that are not among the six indexed listings.

## Installation

```bash
npx skills add a-tokyo/agent-skills
```

Or install specific skills:

```bash
npx skills add a-tokyo/agent-skills --skill production-grade
npx skills add a-tokyo/agent-skills --skill tailwind-v3-to-v4-migration
npx skills add a-tokyo/agent-skills --skill create-skill-autoresearch
npx skills add a-tokyo/agent-skills --skill tribunal
npx skills add a-tokyo/agent-skills --skill database-documentation
npx skills add a-tokyo/agent-skills --skill app-ai-guardrails
```

Claude Code plugin alternative:

```
/plugin marketplace add a-tokyo/agent-skills
/plugin install production-grade@a-tokyo-skills
/plugin install all-skills@a-tokyo-skills
```

create-skill-autoresearch coordinates companion skills (autoresearch, premortem, handoff) at runtime; install those too, or use the batteries-included agent-skills-harness.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| production-grade | 995 | Principle-engineering posture for production-grade code |
| tribunal | 925 | Doer-verifier-panel consensus verification before shipping |
| database-documentation | 675 | Grounded database docs with provable 100% schema parity |
| create-skill-autoresearch | 82 | Factory for building production-grade, benchmarked agent skills |
| app-ai-guardrails | 52 | Scaffolding new apps with the agentic-AI guardrail canon |
| tailwind-v3-to-v4-migration | 26 | Migrating Tailwind CSS v3 projects to v4 safely |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This suite treats the agent itself as the thing being engineered. production-grade encodes a posture, reading the repo before coding, shipping the simplest correct change, and writing tests in the same diff, so a Hermes builder gets a reusable standard for review and generation alike. tribunal is the verification half, a doer-verifier loop where acceptance criteria are frozen before implementation and an independent panel adjudicates a ship decision with evidence. database-documentation shows how to ground an agent in a live system, introspecting the real database and diffing the docs back to prove parity. create-skill-autoresearch closes the loop by turning skill authoring into a benchmarked, autonomously improved pipeline. The benchmark discipline is the standout: same-model with-skill versus without, scored by execution, honest negatives included, so claims are measurable rather than asserted.

## Usage

| You say | What happens |
|---|---|
| "Plan this non-trivial change" | production-grade reads the repo first and ships the simplest correct change |
| "Verify this deliverable before we ship" | tribunal convenes a doer-verifier panel and logs a ship or block verdict |
| "Document our database schema" | database-documentation introspects the live DB and diffs the docs back to prove parity |
| "Build me a new skill" | create-skill-autoresearch runs its interview-to-verification pipeline |
| "Scaffold a new app for AI agents" | app-ai-guardrails bakes the guardrail canon in from the first commit |
| "Upgrade us to Tailwind v4" | tailwind-v3-to-v4-migration runs the codemod, then fixes what it cannot |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/a-tokyo/agent-skills/main/skills/production-grade/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| production-grade | Pass | Pass | Warn |
| tribunal | Pass | Pass | Warn |
| database-documentation | Pass | Pass | Pass |
| create-skill-autoresearch | Warn | Pass | Pass |
| app-ai-guardrails | Pass | Pass | Fail |
| tailwind-v3-to-v4-migration | Pass | Pass | Pass |

app-ai-guardrails fails Snyk; production-grade and tribunal carry a Snyk Warn; create-skill-autoresearch carries a Gen Agent Trust Hub Warn.

## Limitations

- Snapshot data, verified 2026-12-01: 2,755 combined installs across 6 indexed listings; 18 GitHub stars; MIT license; last pushed 2026-11-08. Counts drift over time.
- app-ai-guardrails is greenfield-only at v1; it assumes repo-root ownership and does not retrofit an existing codebase.
- create-skill-autoresearch needs companion skills (autoresearch, premortem, handoff) installed to run its full loop.
- Benchmark numbers are single-pass arms; in real use the skills run inside a retrying verifier panel, so read them as a floor rather than a ceiling.
- The repo ships two further skills (skill-creator, writing-great-skills) that are not among the six indexed listings.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Agentic Coding - Agent Rules and Skills Setup](/hermes/skills/catalog/sammcj-agentic-coding-setup)
- [Clanker Discipline - Agent Coding Discipline Setup](/hermes/skills/catalog/clanker-discipline-setup)
- [TStack - Agentic Coding Workflow Skills](/hermes/skills/catalog/tstack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole set, not one skill: production-grade, tribunal and database-documentation compose into a review pipeline.
- Install create-skill-autoresearch with its companions (autoresearch, premortem, handoff) or use agent-skills-harness.
- Read a benchmark's README before trusting a number; single-pass arms are a floor, not a ceiling.
- Use app-ai-guardrails only for greenfield scaffolds, since it assumes repo-root ownership.
- Pair tribunal with the production-grade posture so the verifier panel judges against the same bar the doer was held to.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
