---
title: "ADR Skill - Architecture Decision Records Setup"
description: "skillrecordings/adr-skill: 0.5K combined installs across 1 listing; create and maintain Architecture Decision Records for agentic coding workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skillrecordings-adr-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "architecture", "adr", "documentation"]
---

# ADR Skill - Setup Guide

**Source:** [skillrecordings/adr-skill](https://www.skills.sh/skillrecordings/adr-skill) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 92 stars, no LICENSE file, `main` branch, last pushed 2026-02-13, the skill under `skills/adr-skill/` (mirrored into `.agents/skills/`, `.claude/skills/`, `.cursor/skills/` and `.pi/skills/`), 27 files.
**Category:** Architecture decision records (ADR creation, review and lifecycle)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

skillrecordings/adr-skill turns Architecture Decision Records into executable specifications for coding agents: an agent reads the ADR and implements the decision, while a human reviews and approves. It targets the case where an agent makes an ADR-worthy decision mid-coding and needs to capture it cleanly.

The skill runs a four-phase workflow: scan the codebase, capture intent through Socratic questioning, draft the ADR with an implementation plan, then review it against an agent-readiness checklist.

## Installation

```bash
npx skills add skillrecordings/adr-skill
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| adr-skill | 455 | Create and maintain ADRs with Socratic intent capture and an agent-readiness review. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

An ADR that an agent can implement from directly is a useful artifact for any team where agents and humans share a codebase: it names affected files, patterns to follow or avoid, dependencies and verification criteria, so the decision is a work order rather than a memo.

The Socratic intent capture is the notable part: the skill interviews before drafting, and a human confirms an intent summary before any file is written. That gate prevents an agent from recording a decision no one actually made.

Bidirectional code linking (ADRs name files, code comments reference ADRs back) keeps decisions navigable from either side, which matters when an agent is told to consult existing ADRs before changing behavior.

## Usage

| You say | What happens |
|---|---|
| "Record a decision about our database" | The skill scans existing ADRs, asks questions one at a time and drafts the ADR. |
| "Bootstrap an ADR folder" | bootstrap_adr.js initializes the ADR directory and index. |
| "Create a new ADR" | new_adr.js creates a record, auto-detecting conventions. |
| "Update this ADR's status" | set_adr_status.js updates the YAML or inline status. |
| "Deprecate this old decision" | The skill records the deprecation with the lifecycle convention. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/skillrecordings/adr-skill/main/skills/adr-skill/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| adr-skill | Pass | Pass | Pass |

The single sampled listing is clean across all three scanners: 3 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 455 combined installs across 1 indexed listing; 92 GitHub stars; no LICENSE file; last pushed 2026-02-13. Counts drift over time.
- The repo ships no LICENSE file, so the terms of reuse are unclear despite the skill being freely readable.
- The skill mirrors itself into several agent skills directories (.agents, .claude, .cursor, .pi), so a manual install should pick one target.
- The bundled scripts (new_adr, set_adr_status, bootstrap_adr) are Node.js and assume the repo has the skill's own scripts available.

## Related

- [Stack Diagram - Architecture Diagram Skill Setup](/hermes/skills/catalog/caru-ini-stack-diagram-setup)
- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)
- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)
- [jev - Typed Decisions From the Shell Setup](/hermes/skills/catalog/okooo5km-jev-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the Socratic phase run before writing; the intent summary gate is what keeps the ADR honest.
- Keep the implementation plan specific (affected files, verification criteria) so an agent can execute from the ADR alone.
- Link code comments back to ADRs (ADR-0004) for two-way navigation.
- Choose the MADR template for decisions with competing options and drivers.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
