---
title: "Bsene Skills - Coding-Agent Skill Library Setup"
description: "bsene/skills: 3.2K combined installs across 87 listings; on-demand software-engineering skills from Git, testing and refactoring to architecture."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bsene-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "code review", "testing", "refactoring"]
---

# Bsene Skills - Setup Guide

**Source:** [bsene/skills](https://www.skills.sh/bsene/skills) via skills.sh - 3.2K combined installs across 87 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 7 stars, no LICENSE file, `main` branch, last pushed 2026-12-20, skills at `<name>/SKILL.md` at the repo root with a handful under `.agents/skills/` (498 files).
**Category:** Software engineering practices and coding-agent skills
**Quality Tier:** 🟠 Orange. 20 of 87 sampled skills, 3 scanners each: 51 Pass, 6 Warn, 3 Fail.

Bsene Skills is a coding-agent skill library: focused knowledge packs that load on demand when a prompt touches the right topic. The suite spans the whole craft of building software, from Git discipline and code explanation through testing, refactoring and code review, up to architecture, communication and documentation.

The library is language-aware as well as process-aware. Alongside the cross-cutting skills (clean-code, review, mikado-method, testing, dantotsu) it ships dedicated packs for TypeScript, Go, OCaml, Ruby, Rust, Java, Elixir and several Lisp dialects, each with its own references directory. The README frames install as "install, describe your problem, get a tailored workflow" with no manual loading or configuration.

## Installation

The README carries no `npx skills` line; it distributes two companion agents as Claude Code plugins from a marketplace. The skills.sh listing command is:

```bash
npx skills add bsene/skills
```

The two agents install via Claude Code marketplace commands:

```bash
/plugin install fetch-pr-corpus --marketplace bsene/skills
/plugin install instagram-profile-to-skill --marketplace bsene/skills
```

`fetch-pr-corpus` needs an authenticated `gh`, `curl`, and OCaml with `dune` and `yojson`; `instagram-profile-to-skill` needs Claude in Chrome with a logged-in Instagram session.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| git-hero | 200 | Git help in French or English: commits, branching, merge/rebase, conflict resolution, reflog, Conventional Commits, Gitmoji and GitLab CI. |
| explain-code | 183 | Explaining how code works with C4 diagrams, analogies and step-by-step walkthroughs for onboarding and orientation. |
| tcrdd | 182 | The TCRDD loop (test, commit, or revert) and red-green-refactor discipline from the testing skill. |
| testing | 181 | Designing and reviewing test strategy, portfolios and quality, including TCR, BDD review and HTTP API smoke tests. |
| dantotsu | 170 | Toyota-derived root-cause analysis for bugs and defects: 5 whys, postmortems and recurring Kaizen triage. |
| show-me-the-code | 163 | Presenting requested code changes as unified diffs with context, only when a diff is explicitly asked for. |
| refactoring | 162 | In-place refactoring of a function, class or file: Extract Method, Replace Conditional, Rename and Move. |
| mikado-method | 161 | Graph-driven refactoring for large changes where one naive edit cascades into many failing call sites. |
| clean-code | 138 | Readability and CUPID review: naming, complexity, comments, and the constructive hacker ethos. |
| writing-a-good-agents-md | 133 | Authoring an agent-facing AGENTS.md well; the repo-docs skill covers this with its Diataxis guidance. |
| typescript | 131 | JS/TS best practices and rule enforcement, including Zod runtime validation, error handling and Deno. |
| simple | 130 | Keeping designs simple and avoiding YAGNI debates; clean-code routes simplicity questions here. |
| review | 126 | Reviewing the current diff: reads the actual changes, checks tests and CI first, then reports risk and evidence. |
| c4-diagram | 70 | Generating C4 model architecture diagrams in Structurizr DSL or Mermaid. |
| ocaml | 67 | Writing, reviewing and debugging OCaml and dune projects, including ReasonML syntax. |
| golang | 59 | Idiomatic Go: error handling, concurrency, web services, testing and project structure. |

The remaining 71 indexed listings range from 1 to 54 installs.

## Why This Matters for Hermes Agents

A general coding agent is broad by default and shallow in every specific craft. This library is built on the opposite assumption: ship a focused knowledge pack into a shared location the host reads, and let the matching skill activate when the prompt touches its topic. For a builder wiring these into an agent, that is a proven pattern for keeping instructions sharp without bloating the system prompt.

The skills are structured as trees, not flat files. A top-level skill like testing routes into sub-references for TCRDD, smoke tests, acceptance testing and unit-testing principles, so the agent loads a small slice on demand instead of a single giant document. The README documents the router pattern explicitly and points at repo-docs for how to replicate it.

The suite also encodes process discipline that plain code review misses: dantotsu forces a root cause before a fix, mikado-method maps prerequisites before touching code, and review reads the actual diff and CI status before opining. Those are habits worth copying into any agent that writes or reviews code.

## Usage

| You say | What happens |
|---|---|
| "Why did this bug slip past review?" | dantotsu runs a root-cause analysis and prioritizes the fixes to ship. |
| "Refactor this 400-line method safely" | refactoring extracts methods and classes in place; mikado-method maps the graph for larger changes. |
| "Review my uncommitted changes" | review reads the diff, checks changed tests and CI, and reports blockers, concerns and nits. |
| "Show me that change as a patch" | show-me-the-code emits a unified diff with context, nothing else. |
| "How does this service work?" | explain-code walks the architecture with a C4 diagram and step-by-step orientation. |
| "Set up test-first development for my team" | tcrdd enforces the test, commit or revert loop, and testing designs the strategy. |

## Verification

Confirm two core skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bsene/skills/main/git-hero/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/bsene/skills/main/clean-code/SKILL.md | head -12
```

Each top-level skill is a directory holding SKILL.md plus a references tree; sub-skills live in their parent directory (for example `golang/testing/SKILL.md` and `typescript/type-system/SKILL.md`).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| git-hero | Pass | Pass | Fail |
| explain-code | Pass | Pass | Pass |
| tcrdd | Pass | Warn | Pass |
| testing | Pass | Pass | Fail |
| dantotsu | Pass | Pass | Warn |
| show-me-the-code | Pass | Pass | Pass |
| refactoring | Pass | Pass | Fail |
| mikado-method | Pass | Pass | Pass |
| clean-code | Pass | Pass | Warn |
| writing-a-good-agents-md | Pass | Pass | Pass |
| typescript | Pass | Pass | Pass |
| simple | Pass | Pass | Pass |
| review | Pass | Pass | Warn |
| c4-diagram | Pass | Pass | Pass |
| ocaml | Pass | Pass | Pass |
| golang | Pass | Pass | Warn |
| communication | Pass | Pass | Warn |
| smoke-tests | Pass | Pass | Pass |
| markdown | Pass | Pass | Pass |
| monoids | Pass | Pass | Pass |

The sample covers 20 of 87 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket, and all but six pass Snyk; the three Snyk Fails are git-hero, testing and refactoring, with Warns on tcrdd, dantotsu, clean-code, review, golang and communication. These are mostly instruction files rather than executable code, so the risk is low, but read the pages before trusting any skill that shells out.

## Limitations

- Snapshot data, verified 2026-12-21: 3,216 combined installs across 87 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-12-20. Counts drift over time.
- The repo ships no LICENSE file, so treat the content as source-available with no stated reuse terms until the publisher adds one.
- The index is broader than the README's Available Skills table: several listings (writing-a-good-agents-md, simple, tcrdd) are documented as references or sub-skills rather than standalone SKILL.md files.
- Two skills (fetch-pr-corpus, instagram-profile-to-skill) ship only as agent plugins, not as skills.sh listings, and need external tools.

## Related

- [Rust Skills - 265 Rules Across 26 Categories](/hermes/skills/catalog/rust-skills-setup)
- [Solid Skills - SOLID and TDD Coding Standards](/hermes/skills/catalog/solid-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load skills on demand rather than all at once; the README's router pattern keeps context cost low.
- Read a skill's references tree before relying on it: the top-level SKILL.md is a router, and the detail lives in references.
- For Go, install the parent `golang` skill and let its sub-skills (concurrency, testing, web, types) load per topic.
- Use dantotsu on recurring defects and mikado-method on large refactors; they are designed to be used together.
- The suite ships benchmark scenarios under `.benchmarks/`; skim them to see how each skill is meant to be exercised.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
