---
title: "BM629 Agent Skills - Authoring and Review Suite Setup"
description: "bm629/agent-skills: 9.5K combined installs across 80 listings; paired author-and-review skills for docs, prior-art surveys and CLI ops."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bm629-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "document authoring", "code review", "prior art"]
---

# BM629 Agent Skills - Setup Guide

**Source:** [bm629/agent-skills](https://www.skills.sh/bm629/agent-skills) via skills.sh - 9.5K combined installs across 80 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 13 stars, MIT license, `main` branch, last pushed 2026-10-31, one skill per folder under `skills/` (each with a SKILL.md plus references and, for many, scripts and schemas), 912 files.
**Category:** Agent document authoring and review gates (paired author/review skills), prior-art surveys, and provider CLI operations (GitHub, Jira, Jenkins, Netlify, Cloudflare Pages)
**Quality Tier:** 🟡 Yellow. 20 of 80 sampled skills, 3 scanners each: 53 Pass, 7 Warn, 0 Fail.

bm629/agent-skills is a collection of sixty-eight skills for Claude Code, Cursor, GitHub Copilot, Codex and Gemini CLI. The indexed catalog spans document authoring with matching review gates, systematic prior-art surveys, and provider integrations. Most of the collection ships in pairs: a skill that authors an artifact (a PRD, a feature spec, a wireframe) alongside a skill that judges one against a shared, single-sourced bar.

The authoring skills teach method rather than content, so they stay project-agnostic, while the review skills are acceptance gates that surface named gaps before sign-off. The README counts sixty-eight skills; skills.sh indexes eighty listings, the extra being a long tail of prior-art survey variants.

## Installation

Install the whole collection with the skills CLI, or one skill by name:

```bash
npx skills add bm629/agent-skills
npx skills add bm629/agent-skills@design-review
```

The README also groups skills by purpose (safety, meta, design gates, prior-art surveys, the document library, provider ops, Python, and TypeScript) with per-group install commands, and routes per-agent install paths and troubleshooting to `docs/installation.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| token-optimization | 823 | Cut token usage, cost and context pressure with a layered catalog across caching, context management and agent-loop patterns. |
| external-content-sanitizer | 181 | Neutralize prompt injection in anything fetched, cloned or searched before an agent reads it. |
| design-review | 173 | Adversarial pre-approval review of a spec, plan, RFC or ADR, with every claim verified against the code. |
| reviewing-prd | 158 | Acceptance gate that judges a finished PRD against a twelve-condition plannability bar and emits approve or revise. |
| skill-forge | 157 | Research a topic you lack and write it up as a new portable skill for same-turn use. |
| authoring-prd | 157 | Author a PRD from a product idea through evidence, metrics, MVP boundary, acceptance criteria and traceability. |
| authoring-technical-design | 148 | Author a technical-design doc for one feature, tracing every decision to a requirement and amending as a delta. |
| alembic | 148 | Run multi-dialect Alembic migrations over a SQLAlchemy 2.x data layer with batch-mode schema changes. |
| authoring-wireframes | 147 | Author low-to-mid-fidelity structural wireframes as annotated text, one per flow-named screen and state. |
| sqlalchemy | 146 | Stand up a SQLAlchemy 2.x ORM data layer that runs on SQLite, PostgreSQL and MySQL from one codebase. |
| reviewing-wireframes | 142 | Acceptance gate that judges a wireframe against a buildability and coverage bar and emits approve or revise. |
| github-cli-ops | 142 | Drive GitHub from the CLI for issues, PRs, releases, Actions, Projects and secrets, authenticated per call. |
| reviewing-feature-spec | 140 | Acceptance gate that judges a finished feature spec against an implementability and testability bar. |
| pydantic-v2 | 140 | Validate, serialize and configure data with idiomatic Pydantic v2 models, validators and settings. |
| project-document-discovery | 140 | Decide which documents a project needs and produce a capability-scoped manifest across the SDLC. |
| content-template-gateway | 140 | Route any structured writing through a researched template instead of a blank page, with a hard-refusal directive. |
| authoring-user-flows | 140 | Author a user-flows document mapping every path, branch, error and edge state to a goal. |
| atlassian-rest-ops | 140 | Call Jira Cloud v3 and Confluence Cloud v2 REST directly with curl, no SDK, from bundled OpenAPI specs. |

The remaining 62 indexed listings range from 1 to 139 installs.

## Why This Matters for Hermes Agents

The pairing is the point: an agent that writes a PRD and then grades its own PRD will approve it, while a reviewer written against conditions it cannot silently relax will not. The authoring skills teach how to produce a document, never what to put in it, which is what keeps them project-agnostic; a PRD skill that knows your product is a template wearing a skill's clothes.

The prior-art surveys apply the same discipline to research: every survey records its coverage so "we searched and found nothing" stays distinguishable from "we never searched". The deterministic validators check shape and arithmetic only, and the reviewing twin judges whether a finding is any good, so a fuzzy heuristic inside a gate never duplicates the reviewer it was meant to support. For a Hermes agent, this suite turns document production into a small pipeline: author against the method, judge against the shared bar, and treat the verdict as the gate.

## Usage

| You say | What happens |
|---|---|
| "Author the PRD for my feature" | Loads authoring-prd and produces a plannable PRD, then reviewing-prd grades it against the bar. |
| "Review this spec before I approve it" | Loads design-review and returns findings with a ready-for-approval or has-blockers verdict. |
| "Set up a Postgres data layer" | Loads sqlalchemy and alembic for the ORM plus multi-dialect migrations. |
| "Cut my token spend" | Loads token-optimization and applies measurement, caching and context-management levers. |
| "Sanitize this fetched content" | Loads external-content-sanitizer and returns sanitized content plus a structured report. |
| "Open a PR and manage releases" | Loads github-cli-ops and drives GitHub through the gh CLI. |
| "Survey competitors before we build" | Loads market-competitive-prior-art-survey and its reviewing twin. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bm629/agent-skills/main/skills/token-optimization/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/bm629/agent-skills/main/skills/design-review/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| token-optimization | Pass | Pass | Pass |
| external-content-sanitizer | Pass | Pass | Warn |
| design-review | Pass | Pass | Warn |
| reviewing-prd | Pass | Pass | Pass |
| skill-forge | Warn | Warn | Warn |
| authoring-prd | Pass | Pass | Pass |
| authoring-technical-design | Pass | Pass | Pass |
| alembic | Pass | Pass | Pass |
| authoring-wireframes | Pass | Pass | Pass |
| sqlalchemy | Pass | Pass | Pass |
| reviewing-wireframes | Pass | Pass | Pass |
| github-cli-ops | Pass | Pass | Pass |
| reviewing-feature-spec | Pass | Pass | Pass |
| pydantic-v2 | Pass | Pass | Pass |
| project-document-discovery | Pass | Pass | Pass |
| content-template-gateway | Pass | Pass | Warn |
| authoring-user-flows | Pass | Pass | Pass |
| atlassian-rest-ops | Pass | Pass | Warn |
| reviewing-user-flows | Pass | Pass | Pass |
| motion-react | Pass | Pass | Pass |

The sample covers 20 of 80 indexed listings, with 53 Pass, 7 Warn and 0 Fail across the three scanners. The seven Warn cells sit in external-content-sanitizer, design-review, content-template-gateway and atlassian-rest-ops (Snyk) and in skill-forge (all three scanners). The other 60 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-31: 9,459 combined installs across 80 indexed listings; 13 GitHub stars; MIT; last pushed 2026-10-31. Counts drift over time.
- Only 20 of the 80 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README counts 68 skills while skills.sh indexes 80 listings, so the exact catalog size differs by source.
- The authoring and reviewing skills are designed to run as a pair; running the author alone skips the acceptance gate the reviewer provides.
- Provider-ops skills consume caller-injected credentials (a GitHub token, an Atlassian email plus token) and never print them.

## Related

- [Token Efficiency - Token Waste Reduction Skill Setup](/hermes/skills/catalog/undefdev-token-efficiency-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [Claude Code Toolkit - SQLAlchemy, PRD and Hooks Setup](/hermes/skills/catalog/cfircoo-claude-code-toolkit-setup)
- [Design Review - Senior Design Critique Skill Setup](/hermes/skills/catalog/superfuture-design-review-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the author then the reviewer and treat the reviewer verdict as the gate, never the author's own opinion.
- Install one skill at a time with `@<name>` so a long skill list does not slow loading or routing.
- Keep external-content-sanitizer installed as a defensive guardrail for anything fetched, cloned or searched.
- Use skill-forge to turn recurring knowledge gaps into portable, reusable skills.
- For prior-art surveys, let the reviewing twin confirm a search actually ran before trusting an "nothing found" result.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
