---
title: "TypeScript Style Guide Skills - Setup Guide"
description: "Setup guide for mkosir/typescript-style-guide: 9.0K combined installs across 10 indexed listings; concise TypeScript conventions and best practices."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mkosir-typescript-style-guide-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "typescript", "code style", "react"]
---

# TypeScript Style Guide Skills - Setup Guide

**Source:** [mkosir/typescript-style-guide](https://www.skills.sh/mkosir/typescript-style-guide) via skills.sh - 9.0K combined installs across 10 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 790 stars, MIT license, `main` branch, last pushed 2026-09-03. Nine focused skills live under `skills/<name>/SKILL.md` with shared references, plus a Docusaurus `website/` for the guide and an `skills/evals/` evaluation harness.

**Category:** TypeScript engineering conventions (types, naming, functions, React, tests, source organization)

**Quality Tier:** 🟢 Green. 10 of 10 sampled skills, 3 scanners each: 30 Pass, 0 Warn, 0 Fail.

mkosir/typescript-style-guide is a concise, opinionated set of TypeScript conventions and best practices packaged as agent skills, published both as a Docusaurus website and as skills.sh listings. The 10 indexed listings cover the complete guide plus focused topic skills for types, naming, functions, variables, discriminated unions, React, tests and source organization, with two topics (typescript-variables and typescript-discriminated-unions) carrying the bulk of installs at 4,210 and 4,231.

Each skill declares when to trigger, so a coding agent applies it automatically when the task touches TypeScript conventions. That lets a Hermes agent reviewing or writing TypeScript enforce one consistent style across the team instead of re-litigating it in review.

## Installation

Install the complete guide interactively:

```bash
npx skills add mkosir/typescript-style-guide
```

Or install one focused skill:

```bash
npx skills add mkosir/typescript-style-guide --skill typescript-style-guide
npx skills add mkosir/typescript-style-guide --skill typescript-types
npx skills add mkosir/typescript-style-guide --skill typescript-discriminated-unions
```

The complete guide loads only the sections relevant to the task, keeping the coding agent's context focused; the focused skills provide individual guide topics independently.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| typescript-discriminated-unions | 4,231 | Apply, review and explain discriminated unions: mutually exclusive variants, exhaustiveness checks and invalid-state prevention. |
| typescript-variables | 4,210 | Apply, review and explain variable conventions: const assertions, literal-union state, boolean flags and null vs undefined. |
| typescript-style-guide | 105 | The complete guide: enforce the whole convention set, loading only the sections relevant to the task. |
| typescript-naming | 72 | Enforce naming conventions for exports, identifiers, generics, React props, hooks and TSDoc. |
| typescript-types | 71 | Apply, review and explain type conventions: inference, readonly data, template literal types, any and unknown. |
| typescript-functions | 69 | Enforce function conventions: responsibility, statelessness, purity, arguments and return types. |
| typescript-tests | 66 | Enforce testing conventions: AAA structure, mocking, isolation, Testing Library queries and snapshots. |
| typescript-source-organization | 66 | Enforce source organization: feature-based layout, code colocation, import paths and monorepo structure. |
| typescript-react | 66 | Enforce React conventions: prop typing, component responsibilities, data flow and client vs server state. |
| discriminated-unions | 1 | Single-install listing for the discriminated-unions topic, mirrored by typescript-discriminated-unions above. |

All 10 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

These skills turn a human-readable style guide into machine-checked conventions, so a coding agent enforces the same rules every time instead of improvising. typescript-discriminated-unions and typescript-variables are the most-installed skills and encode the highest-value habits: modelling mutually exclusive states as a discriminated union instead of optional flags, and preferring const assertions over enums and booleans over optional state.

For a Hermes agent working in a TypeScript or React codebase, the focused skills map directly to review passes: typescript-types for the type layer, typescript-naming for identifiers and TSDoc, typescript-functions for purity and side effects, typescript-react for props and data flow, and typescript-tests for AAA, mocking and Testing Library queries. The complete typescript-style-guide skill then acts as a single entry point that pulls in only the relevant sections, keeping context small on focused tasks.

## Usage

| You say | What happens |
|---|---|
| "Review my TypeScript types" | typescript-types checks inference, readonly data, any and unknown usage and type errors. |
| "Refactor this union to be exhaustive" | typescript-discriminated-unions applies the discriminated-union pattern and prevents invalid state. |
| "Fix my variable declarations" | typescript-variables applies const assertions and literal-union state modelling. |
| "Make my components follow the convention" | typescript-react enforces prop typing, component responsibilities and data flow. |
| "Review my tests" | typescript-tests checks AAA structure, mocking, isolation and Testing Library queries. |
| "Organize this project's source" | typescript-source-organization applies feature-based layout and import conventions. |
| "Apply the whole style guide" | typescript-style-guide loads only the sections relevant to the current task. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/mkosir/typescript-style-guide/main/skills/typescript-variables/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| typescript-discriminated-unions | Pass | Pass | Pass |
| typescript-variables | Pass | Pass | Pass |
| typescript-style-guide | Pass | Pass | Pass |
| typescript-naming | Pass | Pass | Pass |
| typescript-types | Pass | Pass | Pass |
| typescript-functions | Pass | Pass | Pass |
| typescript-tests | Pass | Pass | Pass |
| typescript-source-organization | Pass | Pass | Pass |
| typescript-react | Pass | Pass | Pass |
| discriminated-unions | Pass | Pass | Pass |

The sample covers 10 of the 10 indexed listings, and every sampled skill passes all three scanners.

## Limitations

- Snapshot data, verified Dec 13, 2026: 8,957 combined installs across 10 indexed listings; 790 GitHub stars; MIT; last pushed 2026-09-03. Counts drift over time.
- The discriminated-unions listing (1 install) is a near-duplicate of typescript-discriminated-unions (4,231 installs); the topic's content lives under the focused skill and the complete guide's references tree.
- Installs are concentrated in two skills (typescript-variables and typescript-discriminated-unions); the remaining eight sit below 110 installs each.
- The skills assume an existing TypeScript codebase; they do not scaffold a project or configure a toolchain.
- The repo has been quiet since the September 2026 push, so the conventions may lag newer TypeScript releases.

## Related

- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)
- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the complete typescript-style-guide skill for broad tasks and the focused topic skills for single-concern reviews, so the agent's context stays narrow.
- typescript-variables and typescript-discriminated-unions carry the most installs; start there for the highest-value conventions.
- The website (mkosir.github.io/typescript-style-guide) mirrors the same rules for humans, so teammates can read the same conventions the agent enforces.
- Keep the AAA and mocking conventions in typescript-tests close to the test author, not just the reviewer.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
