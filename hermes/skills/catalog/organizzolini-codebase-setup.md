---
title: "Codebase - Agent Skill Suite for Code Quality Setup"
description: "organizzolini/codebase: 6.3K combined installs across 43 listings; agent skills for code generation, tracing, measurement and dependency checks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/organizzolini-codebase-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "code quality", "monorepo", "nx"]
---

# Codebase - Setup Guide

**Source:** [organizzolini/codebase](https://www.skills.sh/organizzolini/codebase) via skills.sh - 6.3K combined installs across 43 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-23, monorepo layout with skills under `.agents/skills/<name>/SKILL.md`, 10,852 files.
**Category:** Code quality / developer workflows (code generation, call-stack tracing, measurement, dependency boundaries, glossaries)
**Quality Tier:** 🟡 Yellow. 20 of 43 sampled skills, 3 scanners each: 54 Pass, 6 Warn, 0 Fail.

organizzolini/codebase is a large TypeScript monorepo (Nx, pnpm, Node 26) that packages a suite of agent skills around its own internal toolchain, the ic-suite: conformetry (code generation and template conformance), callidescope (call-stack tracing), codometer (codebase measurement against configured limits), codependix (dependency graph and boundary checks), and coinagerie (vocabulary collection and glossaries). The skills live under `.agents/skills/` and are also mirrored into each tool's `projects/` agent directory as deep-dive documentation.

The install index lists 43 listings, but the current tree and the repository's SKILL.md files only document a subset of them; several indexed names (the `-configure`, `-triage`, `-export`, `-navigate` and `-collect` variants) have no matching SKILL.md in the tree and are described below from the README's tool summaries and their sibling skills' descriptions. The write-* skills (TypeScript, React, Python, tests) encode the repo's own conventions.

## Installation

The README installs the whole repo rather than individual skills:

```bash
git clone https://github.com/organizzolini/codebase.git && cd codebase
bash scripts/installation.sh && nx show projects
```

The repository README carries no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add organizzolini/codebase
```

This is a working monorepo first and a skills package second; the skills are part of the repo's agent guidance and are not distributed as a standalone skills marketplace.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| conformetry-generate | 691 | Scaffold code with a conformetry generator, or add or change a generator or its template. |
| conformetry-configure | 691 | Configure conformetry generators, templates, instances and conformance thresholds. |
| conformetry-validate | 689 | Run a conformetry conformance check and fix its report; define instances and thresholds. |
| codependix-navigate | 385 | Navigate and read the codependix dependency graph. |
| codependix-export | 384 | Export dependency graphs. |
| codependix-configure | 384 | Configure codependix boundary rules. |
| codometer-triage | 383 | Act on a failed codometer limit or comment check. |
| codometer-measure | 383 | Run and read codometer; fix a failed check; configure limits, inputs, budgets and counters. |
| codometer-configure | 383 | Configure codometer limits, inputs, budgets and counters. |
| codependix-triage | 383 | Act on a failed codependix boundary check. |
| callidescope-trace | 381 | Run and read callidescope call-stack traces; fix a failed run; configure limits and entry points. |
| callidescope-configure | 381 | Configure callidescope tracing limits and entry points. |
| callidescope-triage | 380 | Fix a failed callidescope run, such as a limit breach or stale report. |
| coinagerie-triage | 93 | Act on a failed coinagerie glossary check. |
| coinagerie-define | 93 | List, check, or write a coinagerie glossary and define its words. |
| coinagerie-configure | 93 | Configure coinagerie excluded words and families. |
| coinagerie-collect | 93 | Collect codebase vocabulary into a glossary. |

The remaining 26 indexed listings each carry 1 install.

## Why This Matters for Hermes Agents

This suite turns the repository's own quality toolchain into agent skills, so an agent enforces the same gates the CI already runs: generated code must match its template, call stacks must respect depth and breadth limits, the dependency graph must not cross declared boundaries, and the vocabulary must stay in the glossary. Loading a skill here is faster than hand-rolling the equivalent checks for a Nx monorepo.

The write-* skills matter most for builders working inside this specific codebase: they encode strict TypeScript, the React component and hook conventions, and the test and mocking standard, which is exactly the institutional knowledge an external agent lacks. The heavier tool skills (callidescope, codometer, codependix, coinagerie) give an agent a repeatable loop of measure, fix and re-check for code quality.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new NestJS command module" | Runs conformetry-generate and renders the module from a template. |
| "Check this file against the template" | Runs conformetry-validate and reports conformance differences to fix. |
| "Trace this call stack" | Runs callidescope-trace and reports stack depth and breadth. |
| "Measure this codebase" | Runs codometer-measure and reports counters against configured limits. |
| "Why is CI failing the dependency check?" | Runs codependix-triage and points at the violated boundary rule. |
| "Collect the codebase vocabulary" | Runs coinagerie-collect and writes the glossary. |

## Verification

Confirm two skill files exist on the `main` branch before relying on them:

```bash
curl -fsSL https://raw.githubusercontent.com/organizzolini/codebase/main/.agents/skills/conformetry-generate/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/organizzolini/codebase/main/.agents/skills/write-typescript/SKILL.md | head -12
```

After cloning, list the skills the repo actually ships to confirm which indexed names have a matching directory, since the skills.sh index outruns the tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| conformetry-generate | Pass | Pass | Warn |
| conformetry-configure | Pass | Pass | Pass |
| conformetry-validate | Pass | Pass | Pass |
| codependix-navigate | Pass | Pass | Pass |
| codependix-export | Pass | Pass | Pass |
| codependix-configure | Pass | Pass | Warn |
| codometer-triage | Pass | Pass | Pass |
| codometer-measure | Pass | Pass | Warn |
| codometer-configure | Pass | Pass | Pass |
| codependix-triage | Pass | Pass | Pass |
| callidescope-trace | Pass | Pass | Warn |
| callidescope-configure | Pass | Pass | Pass |
| callidescope-triage | Pass | Pass | Pass |
| coinagerie-triage | Pass | Pass | Pass |
| coinagerie-define | Pass | Warn | Pass |
| coinagerie-configure | Pass | Pass | Pass |
| coinagerie-collect | Pass | Pass | Warn |
| write-typescript | Pass | Pass | Pass |
| write-tests | Pass | Pass | Pass |
| write-react | Pass | Pass | Pass |

The sample covers 20 of 43 indexed listings. Six listings carry a Snyk Warn (conformetry-generate, codependix-configure, codometer-measure, callidescope-trace, coinagerie-collect) and one carries a Socket Warn (coinagerie-define); there are no Fails. Re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 6,296 combined installs across 43 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-12-23. Counts drift over time.
- The skills.sh index lists 43 listings, but the current tree and the repository's SKILL.md files only document a subset; several `-configure`, `-triage`, `-export`, `-navigate` and `-collect` names have no matching SKILL.md in the tree, so their Use For cells above are derived from the README's tool summaries and sibling skills rather than a dedicated description.
- 26 of the 43 indexed listings carry a single install each, suggesting the long tail is largely historical index entries.
- The repo is a working monorepo, not a standalone skills marketplace, so installing it clones the entire codebase.

## Related

- [Codely Agent Harness - Spec and Commit Workflow Skills](/hermes/skills/catalog/codelytv-agent-harness-setup)
- [Linear CLI Skills - Linear.app Agent Skills Suite](/hermes/skills/catalog/linear-cli-skills-setup)
- [Fandhe Agent CLI Skills - Commit and PR Workflows](/hermes/skills/catalog/fandhe-agent-cli-skills-setup)
- [GitBook Skills - Docs Authoring, Review, and OpenAPI Setup](/hermes/skills/catalog/gitbook-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Clone the repo once and read `AGENTS.md` before using the write-* skills, since they encode this repo's conventions rather than generic rules.
- Pair callidescope-trace with codependix-triage when a failed CI check points at a dependency or stack-depth limit.
- Treat the `-configure` and `-triage` listings as part of their tool's workflow; confirm the matching directory exists in the tree before relying on one.
- For a new project, run conformetry-generate first so generated code starts from the template the checks expect.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
