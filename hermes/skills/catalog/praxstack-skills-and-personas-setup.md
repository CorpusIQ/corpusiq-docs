---
title: "Praxstack Skills and Personas Setup"
description: "praxstack/skills-and-personas: 0.6K combined installs across 91 listings; a portfolio of agent skills and personas for backend, design and teaching."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/praxstack-skills-and-personas-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "backend engineering", "svg design", "teaching", "personas"]
---

# Praxstack Skills and Personas - Setup Guide

**Source:** [praxstack/skills-and-personas](https://www.skills.sh/praxstack/skills-and-personas) via skills.sh - 0.6K combined installs across 91 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-10-25, 38 canonical skills in `new-skills/` plus `skills/`, `personas/` and `team-personas/` (3,360 files).
**Category:** Software engineering / personas / teaching agent skills
**Quality Tier:** 🟡 Yellow. 20 of 91 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

Praxstack Skills and Personas is a curated portfolio of Agent Skills for Claude Code, plus the raw personas and knowledge packs they were distilled from. The canonical portfolio lives in `new-skills/`: 38 skills that each pass a deterministic linter, a council-reviewed safety gate and a runtime smoke test, with the full audit trail kept in `new-skills/_audit/`.

The portfolio spans backend engineering (an orchestrator plus seven language variants), cross-functional team roles, design excellence, document production, creative work, learning and personal intelligence. The original personas, md-personas, team-personas and knowledge-packs are preserved so the derivation of each skill is visible. Mental-health content is scoped and documented in SAFETY.md.

## Installation

Install the whole portfolio locally:

```bash
git clone https://github.com/praxstack/skills-and-personas.git
cd skills-and-personas
bash new-skills/_audit/install.sh
```

Or install individual public skills with the Skills CLI, for example the two teaching entries:

```bash
npx skills add praxstack/skills-and-personas --skill teacher teach-pro-max
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| backend-principle-eng-cpp-pro-max | 99 | Principal backend engineering for C++ systems: plan, design, build, review, fix, optimize, refactor, debug and scale. |
| svg-logo-designer | 21 | SVG logo and brand mark design through a discovery interview, multiple concepts and a 7-criterion quality rubric. |
| lecture-alchemist | 21 | Turns lecture transcripts into structured study notes with code artifacts, intuition builders and spaced repetition. |
| backend-principle-eng-java-pro-max | 21 | Principal backend engineering for Java services and distributed systems. |
| constellation-team | 18 | Coordinates a cross-functional team workflow (PM, PE, backend, frontend, QA, DevOps) with review checkpoints. |
| transcribe-refiner | 17 | Cleans raw auto-generated captions into readable transcripts: timestamps, filler words and broken sentences. |
| backend-principle-eng-python-pro-max | 17 | Principal backend engineering for Python services and data systems. |
| backend-pe | 17 | Principal-engineer-grade backend design and review orchestrator that routes to the language-specific skills. |
| idea-capturer | 16 | Captures fleeting thoughts and develops raw ideas into actionable concepts. |
| frontend-pe | 16 | Principal-frontend-engineer workflow for production-grade, design-led UI delivery. |
| concept-cartographer | 16 | Generates concept maps, flowcharts and architecture diagrams in Mermaid from notes. |
| backend-principle-eng-typescript-pro-max | 16 | Principal backend engineering for TypeScript services. |
| backend-principle-eng-nodejs-pro-max | 16 | Principal backend engineering for Node.js runtime systems. |
| backend-principle-eng-python-ml-pro-max | 16 | Principal backend engineering for Python AI/ML systems and pipelines. |
| backend-principle-eng-javascript-pro-max | 16 | Principal backend engineering for JavaScript services. |
| chronicle | 15 | Personal journal intelligence that turns raw thoughts into structured diary entries with psychological analysis. |

The remaining 75 indexed listings range from 1 to 13 installs.

## Why This Matters for Hermes Agents

The interesting design choice here is the audit gate, not the skills themselves. Every skill in the canonical portfolio passes a deterministic linter, a council review and a runtime smoke test, and the whole trail is committed. For an agent that will load unknown third-party skills, that is a higher bar than most repositories offer.

The backend family is a clean example of the orchestrator pattern: one backend-pe skill routes to the right language-specific variant and applies a shared methodology across correctness, reliability, performance, security and operability. An agent inherits both the routing and the cross-cutting standard instead of re-deriving them.

The portfolio also models provenance honestly: personas and knowledge packs are kept alongside the distilled skills, so a skill is never a black box. For builders of agent skill libraries, that layout is worth copying.

## Usage

| You say | What happens |
|---|---|
| "Design a production backend service in Go" | backend-pe routes to the language-specific skill and applies the shared backend methodology. |
| "Design a logo for my brand" | svg-logo-designer runs a discovery interview, then produces concepts, color systems and design tokens. |
| "Turn this lecture transcript into notes" | lecture-alchemist produces topic breakdowns, cleaned code, intuition builders and flashcards. |
| "Clean up these Zoom captions" | transcribe-refiner strips timestamps and filler and reconstructs broken sentences. |
| "Review my backend like a principal engineer" | backend-pe (or a language variant) reviews for correctness, reliability, security and operability. |
| "Process my daily thoughts" | chronicle turns journal entries into structured diary entries with psychological analysis. |
| "Map this codebase for an agent" | The portfolio's audit tooling and skill layout serve as a reference for structured skill authoring. |

## Verification

Confirm the two highest-install skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/praxstack/skills-and-personas/main/new-skills/backend-pe/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/praxstack/skills-and-personas/main/new-skills/svg-logo-designer/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| backend-principle-eng-cpp-pro-max | Pass | Pass | Pass |
| svg-logo-designer | Pass | Pass | Pass |
| lecture-alchemist | Pass | Pass | Pass |
| backend-principle-eng-java-pro-max | Pass | Pass | Pass |
| constellation-team | Pass | Pass | Pass |
| transcribe-refiner | Pass | Pass | Pass |
| backend-principle-eng-python-pro-max | Pass | Pass | Pass |
| backend-pe | Warn | Pass | Pass |
| idea-capturer | Pass | Pass | Pass |
| frontend-pe | Pass | Pass | Pass |
| concept-cartographer | Pass | Pass | Pass |
| backend-principle-eng-typescript-pro-max | Pass | Pass | Pass |
| backend-principle-eng-nodejs-pro-max | Pass | Pass | Pass |
| backend-principle-eng-python-ml-pro-max | Pass | Pass | Pass |
| backend-principle-eng-javascript-pro-max | Pass | Pass | Pass |
| chronicle | Pass | Pass | Pass |
| transcript-pipeline | Warn | Warn | Pass |
| teach-pro-max | Pass | Pass | Pass |
| coding-agent-leadership-principles | Pass | Pass | Pass |
| superimprove | Pass | Pass | Pass |

The sample covers 20 of 91 listings. Every row passes Snyk, backend-pe carries a Gen Agent Trust Hub Warn, and transcript-pipeline carries Warns on both Gen Agent Trust Hub and Socket. The repo itself runs a council-reviewed safety gate and a runtime smoke test on the canonical skills, so the samples are the higher-signal subset.

## Limitations

- Snapshot data, verified 2026-12-22: 622 combined installs across 91 indexed listings; 1 GitHub star; MIT license; last pushed 2026-10-25. Counts drift over time.
- The install index lists 91 names while the canonical portfolio is 38 skills; most of the long tail are single-purpose skills with 1 to 3 installs each.
- One indexed listing carries a spaced name (Tech Tutor (Ren Nakamura Persona)) that the skills.sh index renders differently from the tree.
- The repo is framed for Claude Code; the canonical skills use Claude Code frontmatter extensions, though the base SKILL.md conforms to the open agentskills.io spec.
- Screening instruments in the mental-health skill retain their own copyrights and attribution requirements.

## Related

- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)
- [Marimo Pair - Notebook Agent Skill Setup](/hermes/skills/catalog/marimo-team-marimo-pair-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the `new-skills/` canonical portfolio over the raw `skills/` and `personas/` source folders.
- Run `python3 new-skills/_audit/smoke_test.py` after install; it verifies references resolve and YAML parses.
- Route backend work through backend-pe first, and let it pick the language variant.
- Read SAFETY.md before using the mental-health content; scope and instrument attribution are documented there.
- Use the audit trail in `new-skills/_audit/` as a template for your own skill review process.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
