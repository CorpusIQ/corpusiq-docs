---
title: "Christofferbergj Agent Skills - Engineering Suite Setup"
description: "christofferbergj/agent-skills: 14.8K combined installs across 94 listings; planning, engineering, review and communication skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/christofferbergj-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "engineering", "code review", "planning", "workflow"]
---

# Christofferbergj Agent Skills - Setup Guide

**Source:** [christofferbergj/agent-skills](https://www.skills.sh/christofferbergj/agent-skills) via skills.sh - 14.8K combined installs across 94 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-21, skills grouped in `skills/agents`, `skills/planning`, `skills/engineering`, `skills/reviews`, `skills/communication` and `skills/principles` subdirectories (1,297 files).
**Category:** Engineering workflows / planning and code review
**Quality Tier:** 🟠 Orange. 20 of 94 sampled skills, 3 scanners each: 47 Pass, 10 Warn, 3 Fail.

Christofferbergj Agent Skills is a large, opinionated library of coding-agent skills for planning, building, reviewing and explaining software. The indexed roster spans 94 listings across six categories: agent workflows, planning and design, implementation and tooling, reviews, writing and explanation, and a set of `principle-*` skills that encode design and coding rules the workflows select from. The README frames the whole library around a plan-through-code loop: `pstack-mode` plans through prototypes rather than written plans, and a longer effort runs `grill-with-docs` then `to-spec` then `to-tickets` then `implement-spec`, finishing each ticket through a `pstack-mode` playbook and closing with `review-loop`.

Two details make this library notable. First, it ships a "required companions" table that maps every skill to the other skills it depends on, because the skills CLI does not install dependencies transitively; the complete-library install covers every row. Second, it is a curated adaptation: the README's license note records upstream provenance for Matt Pocock, Lauren Tan, Cursor, the OpenClaw Foundation, Emil Kowalski, Oliver Cederborg, Ayoub Ghriss, Hugo Richard, Theo Browne, Maze and Matt Carey, with `UPSTREAM.md` records kept inside each adapted skill directory.

## Installation

Install the complete library and choose your agents when prompted:

```bash
npx skills@latest add christofferbergj/agent-skills \
  --skill '*' --global
```

To pin a single skill such as `domain-modeling` in a project, replace `<full-sha>` with the full commit hash:

```bash
npx skills@1.10.1 add https://github.com/christofferbergj/agent-skills/tree/<full-sha>/skills/planning/domain-modeling --copy
```

Check the revision in `skills-lock.json`. Because the CLI does not install dependencies transitively, the README says to install each companion's own companions too; the complete-library install above covers every row. Invoke skills through your agent's skill picker or command syntax.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| update-dependencies | 186 | Update JavaScript and TypeScript dependencies with package-manager resolution, release research and validation. |
| bro | 175 | Restate the last message in plain human language, with no jargon. |
| audit-agent-documentation | 174 | Audit and improve agent documentation across a codebase while preserving project contracts. |
| linting-alignment | 170 | Align lint and formatting toolchains; upgrade or migrate linters, formatters and presets with evidence. |
| thermos | 167 | Run parallel correctness and maintainability reviews of a change, then combine findings. |
| test-audit | 166 | Review test quality or clean up tests within a focused scope or an entire suite. |
| next-options | 166 | End replies with the next step or one or two lettered options. |
| maintain-skills | 166 | Adopt upstream changes into the skill library while keeping local adaptations, and audit its skills. |
| thermo-nuclear-review | 166 | Comprehensive security and correctness audit of a branch's changes. |
| thermo-nuclear-code-quality-review | 166 | Extremely strict maintainability review for abstraction quality and giant files. |
| pstack-mode | 165 | Concise, detailed agent style with deliberate subagents, unslopped prose and verified work. |
| pr | 165 | Write a pull request body. |
| grill-with-docs | 165 | Relentless interview to sharpen a plan or design, creating docs (ADRs and glossary) as it goes. |
| code-review | 165 | Review changes since a fixed point along Standards and Spec axes in parallel sub-agents. |
| tdd | 164 | Test-driven development: build features or fix bugs test-first. |
| pstack-setup | 164 | Configure Pstack model roles, effort budgets, review providers and the skill-edit source repo. |
| domain-modeling | 164 | Build and sharpen a project's domain model, glossary and ADRs. |
| design-prototype | 164 | Build a throwaway prototype to answer a design question. |
| writing-for-agents | 164 | Write documents for agents: skills, AGENTS.md and CLAUDE.md. |
| setup-matt-pocock-skills | 164 | Configure the issue tracker, triage labels and domain doc layout for the engineering skills. |
| implement | 164 | Implement a piece of work based on a spec or set of tickets. |
| implement-spec | 164 | Implement the result of to-spec and to-tickets in code on one integration branch. |
| grilling | 164 | Grill the user relentlessly about a plan, decision or idea as a design tree. |
| grill-me | 164 | A relentless interview to sharpen a plan or design. |
| diagnosing-bugs | 164 | Diagnosis loop for hard bugs and performance regressions. |

The remaining 69 indexed listings range from 151 to 163 installs.

## Why This Matters for Hermes Agents

The plan-through-code loop is the real value here. Most libraries hand you isolated skills; this one wires them into a repeatable sequence where open design questions become prototypes and sketches instead of written plans, and implementation ends with a cross-model review loop that only stops when a round is clean.

The companion map is the second thing worth copying. Because skills.sh does not resolve skill dependencies, this repo documents them explicitly, so a partial install does not silently break at runtime. If you build a multi-skill suite for Hermes, that dependency table is the difference between a curated workflow and a pile of SKILL.md files.

The review stack is unusually deep: `code-review` splits standards and spec, `thermos` combines correctness and maintainability, and the two thermo-nuclear skills are the strict, harsh-review tier. A builder wiring adversarial review into an agent loop can lift those prompts directly.

## Usage

| You say | What happens |
|---|---|
| "Build this feature and tell me how you'll know it works" | `pstack-mode` plans through code, opening prototypes and `architect` sketches for the open design questions. |
| "Clarify this idea and capture the decisions" | `grill-with-docs` interviews you and produces ADRs and a glossary as decisions land. |
| "Write a spec and split it into tickets" | `to-spec` then `to-tickets` turn the plan into tracked tickets. |
| "Implement the agreed work" | `implement` or `implement-spec` builds it, with `implement-spec` running the whole spec on one integration branch. |
| "Review this branch" | `review-loop`, `code-review` or `thermos` assess the change and report findings. |
| "Diagnose this bug" | `diagnosing-bugs` runs a loop for hard bugs and performance regressions, resolving the project's domain model first. |
| "Keep this library up to date" | `maintain-skills` adopts upstream changes while keeping local adaptations. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/christofferbergj/agent-skills/main/skills/agents/pstack-mode/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/christofferbergj/agent-skills/main/skills/reviews/thermos/SKILL.md | head -12
```

After installing, check the revision in `skills-lock.json` and open your agent's skill picker to confirm the installed skills appear.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| update-dependencies | Pass | Pass | Fail |
| bro | Pass | Pass | Pass |
| audit-agent-documentation | Pass | Pass | Warn |
| linting-alignment | Pass | Pass | Pass |
| thermos | Pass | Pass | Warn |
| test-audit | Pass | Pass | Pass |
| next-options | Pass | Pass | Warn |
| maintain-skills | Pass | Pass | Warn |
| thermo-nuclear-review | Pass | Pass | Warn |
| thermo-nuclear-code-quality-review | Pass | Pass | Pass |
| pstack-mode | Pass | Pass | Warn |
| pr | Pass | Pass | Warn |
| grill-with-docs | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| tdd | Pass | Pass | Pass |
| pstack-setup | Pass | Pass | Warn |
| domain-modeling | Pass | Pass | Fail |
| design-prototype | Pass | Pass | Pass |
| writing-for-agents | Pass | Pass | Warn |
| setup-matt-pocock-skills | Pass | Pass | Fail |

The sample covers 20 of 94 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; 10 carry a Snyk Warn and 3 carry a Snyk Fail (update-dependencies, domain-modeling, setup-matt-pocock-skills). Treat the remaining 74 unlisted skills as unverified and check their skills.sh security pages before use.

## Limitations

- Snapshot data, verified 2026-12-21: 14,807 combined installs across 94 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-21. Counts drift over time.
- The library is a personal, opinionated collection from a single publisher with 1 star; the review, planning and principle skills encode that publisher's workflow rather than a neutral standard.
- Skills.sh does not install skill dependencies transitively; a partial install silently skips companions unless you use the complete-library install or follow the README's companion table.
- Security verdicts are sampled for only 20 of 94 listings, and 3 sampled skills carry a Snyk Fail; the rest are unverified.
- The repo is an adaptation: many skills vendored from Matt Pocock, Cursor, Emil Kowalski and others keep `UPSTREAM.md` provenance records, so licensing and behavior inherit from those upstreams.

## Related

- [Matt Pocock Skills - Engineering Workflows Setup](/hermes/skills/catalog/timschoch-mattpocock-skills-setup)
- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)
- [LangChain Skills Benchmarks - Agent Skill Design Testing](/hermes/skills/catalog/langchain-ai-skills-benchmarks-setup)
- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the complete library (`--skill '*' --global`) unless you plan to walk the companion table by hand; partial installs break when a skill calls a companion that is not there.
- Start features and bugs with `pstack-mode`; its plan-through-code habit keeps open design questions as prototypes rather than prose.
- Read the README's "required companions" table before pinning a single skill with the `--copy` command.
- For harsh review passes, reach for `thermos` first, then the thermo-nuclear skills when the change is security or maintainability sensitive.
- Use `maintain-skills` to pull upstream changes while preserving your local adaptations and provenance records.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
