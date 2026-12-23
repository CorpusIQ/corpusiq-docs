---
title: "Rhys Sullivan Skills - TypeScript Quality and UX Setup"
description: "rhyssullivan/skills: 2.1K combined installs across 5 listings; TypeScript quality, Effect wrappers and UX error-handling skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rhyssullivan-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "typescript", "error handling", "effect"]
---

# Rhys Sullivan Skills - Setup Guide

**Source:** [rhyssullivan/skills](https://www.skills.sh/rhyssullivan/skills) via skills.sh - 2.1K combined installs across 5 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 116 stars, no LICENSE file, `main` branch, last pushed 2026-12-03, flat `skills/<skill-name>/SKILL.md` layout with 7 files.
**Category:** TypeScript engineering / product UX
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 15 Pass, 0 Warn, 0 Fail.

Rhys Sullivan's skills are a small set of five agent skills for TypeScript and full-stack product work. Two dominate the install counts: `quality-code` (699 installs), which encodes type-safety and testing principles, and `write-better-error-messages` (629 installs), which covers error-message UX adapted from Jenni Nadler's Wix article. The remaining three cover Effect-based client wrappers, UI-flash prevention, and startup idea evaluation with Paul Graham's framework.

The tree also contains a sixth skill, `social-post-review`, which is not yet indexed by skills.sh, so the five indexed listings understate the repository's actual contents. Every skill is a single `SKILL.md` with YAML frontmatter under `skills/`, and the repository carries no LICENSE file even though it is distributed as a public skills collection.

## Installation

Install the whole collection:

```bash
npx skills add RhysSullivan/skills
```

Or install a single skill:

```bash
npx skills add RhysSullivan/skills --skill quality-code
```

The README writes the owner as `RhysSullivan` while skills.sh indexes the source as `rhyssullivan/skills`; both resolve to the same repository.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| quality-code | 699 | Principles for writing or reviewing TypeScript and full-stack code: branded types, discriminated unions, end-to-end types, real tests over mocks, OpenTelemetry observability, and picking the right abstractions. |
| write-better-error-messages | 629 | Review, critique, rewrite, or design product error messages and error-handling UX so users know what happened, what was preserved, and what to do next. |
| effect-client-wrapper | 459 | Wrap third-party SDK clients (Stripe, Resend, AWS) with Effect using type-safe tagged errors, tracing, and clean dependency injection. |
| no-ui-flash | 299 | Stop SPA and SSR apps flashing the wrong UI before client data resolves; resolve state at the edge and seed correct paints from a hint cookie. |
| how-to-earn-a-billion-dollars | 14 | Generate and evaluate startup ideas with Paul Graham's framework (outcome = growth rate x duration). |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

These five skills target the seams where agent-written code usually degrades: type safety that erodes under iteration, error messages that leave users guessing, and client-side rendering that flashes the wrong state before data arrives. For a builder wiring a coding agent into a TypeScript or full-stack project, each skill is a compact standard the agent can apply without re-deriving it per task.

The quality-code skill is the most general: it pushes branded types and discriminated unions over stringly-typed code, real tests over mocks, and observability from the start. That maps to review work as much as greenfield work, so an agent can use it to audit an existing codebase rather than only to write new code.

The UX-facing pair, write-better-error-messages and no-ui-flash, cover outcomes that compile-time correctness cannot. An agent that can produce valid TypeScript still ships error states that confuse users and loading windows that flash the wrong UI; these skills give it the checklist to close that gap.

## Usage

| You say | What happens |
|---|---|
| "Review this TypeScript service for type safety" | Applies quality-code's branded-types and discriminated-unions checks and reports where the code is stringly typed. |
| "Rewrite these validation error messages" | Uses write-better-error-messages to state what happened, what was preserved, and the next step. |
| "Wrap this Stripe client with Effect" | Uses effect-client-wrapper's use-pattern for type-safe tagged errors, tracing, and dependency injection. |
| "Fix the login flash on my SPA" | Uses no-ui-flash to resolve state at the edge or seed correct paints from a hint cookie. |
| "Is this startup idea worth building?" | Applies how-to-earn-a-billion-dollars to evaluate outcome, growth rate, and duration. |
| "Add OpenTelemetry to this app" | Uses quality-code's observability guidance to instrument the service from the start. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rhyssullivan/skills/main/skills/quality-code/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/rhyssullivan/skills/main/skills/write-better-error-messages/SKILL.md | head -12
```

After installing, check that the skill directories exist under `skills/` and read each `SKILL.md` frontmatter to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| quality-code | Pass | Pass | Pass |
| write-better-error-messages | Pass | Pass | Pass |
| effect-client-wrapper | Pass | Pass | Pass |
| no-ui-flash | Pass | Pass | Pass |
| how-to-earn-a-billion-dollars | Pass | Pass | Pass |

All five sampled skills pass all three scanners, with zero Warn and zero Fail verdicts. The sample is exhaustive (5 of 5), so there is no unsampled remainder to verify, but re-check the pages before production use as the snapshot ages.

## Limitations

- Snapshot data, verified 2026-12-22: 2,100 combined installs across 5 indexed listings; 116 GitHub stars; no LICENSE file; last pushed 2026-12-03. Counts drift over time.
- The repository carries no LICENSE file, so there is no explicit grant covering reuse of these skills.
- The tree holds a sixth skill, `social-post-review`, that skills.sh does not index; the indexed count understates the repository contents.
- Install counts are heavily skewed toward the two top skills; the idea-generation skill sits at 14 installs and the others between 299 and 459.
- Skills are guidance-only Markdown; they perform no network or filesystem actions on their own.

## Related

- [LangChain Skills Benchmarks - Agent Skill Design Testing](/hermes/skills/catalog/langchain-ai-skills-benchmarks-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)
- [Codacy Skills - Code Quality and Coverage Setup](/hermes/skills/catalog/codacy-codacy-skills-setup)
- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need; the collection is small enough that the whole set is fine too.
- Load quality-code before a review task, not just for greenfield work, it doubles as an audit checklist.
- For error-message work, apply the what happened / what was preserved / what to do next triad consistently.
- The how-to-earn-a-billion-dollars skill is idea-stage only; it does not substitute for a go-to-market plan.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
