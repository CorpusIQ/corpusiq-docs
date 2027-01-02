---
title: "MoonBit Skills - MoonBit Language Developer Suite Setup"
description: "moonbitlang/skills: 3.1K combined installs across 9 listings; MoonBit skills for guidance, refactoring, spec testing, C FFI and OCaml migration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/moonbitlang-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "moonbit", "compiler", "ffi"]
---

# MoonBit Skills - Setup Guide

**Source:** [moonbitlang/skills](https://www.skills.sh/moonbitlang/skills) via skills.sh - 3.1K combined installs across 9 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 39 stars, no LICENSE file, `master` branch, last pushed 2026-12-17, one skill per `skills/<name>/` folder with a `SKILL.md` plus references, 43 files.
**Category:** MoonBit language development (guidance, refactoring, spec testing, C FFI, OCaml migration)
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 24 Pass, 2 Warn, 1 Fail.

moonbitlang/skills is the official MoonBit language skill collection for Claude Code and other agents, spanning the whole developer loop: orientation and toolchain guidance, idiomatic refactoring, spec-driven testing, C bindings through the native FFI, proof-carrying code, and OCaml migration. Each skill lives under `skills/<name>/` with a `SKILL.md`, references, and in several cases an `agents/openai.yaml` config for OpenAI-compatible runtimes.

Some skills are vendored from upstream repositories; `skills.sources.json` lists their sources, and a daily sync refreshes the vendored copies. The suite is aimed at builders already working in MoonBit modules and packages or porting an OCaml codebase.

## Installation

Install every skill into the portable universal skills directory, or target one agent by name:

```bash
npx skills@latest add moonbitlang/skills -g --agent universal --skill "*" --copy -y
npx skills@latest add moonbitlang/skills -g --agent codex --skill "*" --copy -y
npx skills@latest add moonbitlang/skills -g --agent claude-code --skill "*" --copy -y
```

List what the repository offers, or install one skill by name:

```bash
npx skills@latest add moonbitlang/skills --list
npx skills@latest add moonbitlang/skills -g --agent codex --skill moonbit-orientation --copy -y
```

Without npx, clone the repository and copy the `skills/<name>/` directories into `~/.agents/skills/`. Vendored skills are committed as real directories, never submodules or symlinks, so `npx skills` finds `skills/<name>/SKILL.md` after a normal clone.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| moonbit-agent-guide | 379 | Guide for writing, refactoring and testing MoonBit projects with the moon toolchain. |
| moonbit-orientation | 377 | Answers MoonBit language, compiler, package and toolchain questions from the right source of truth. |
| moonbit-refactoring | 354 | Refactors MoonBit code to idiomatic form: smaller APIs, methods, pattern matching, loop invariants. |
| moonbit-extract-spec-test | 353 | Extracts a formal spec and test suites from an existing MoonBit implementation. |
| moonbit-spec-test-development | 345 | Sets up formal spec-driven MoonBit APIs and test suites from a contract-first workflow. |
| moonbit-c-binding | 344 | Writes MoonBit bindings to C libraries through the native FFI, stubs and ownership annotations. |
| moonbit-proof | 340 | Writes and refactors proof-carrying MoonBit code for Why3-backed specifications. |
| ocaml2moonbit-migration | 308 | Migrates OCaml projects, modules and test suites to idiomatic MoonBit. |
| make-moonbit-c-bindings | 272 | Indexed listing with no matching directory in the current skills/ tree. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

MoonBit is a young language with a fast-moving toolchain, so the gap between what a model knows from training and what the current moon CLI accepts is real and grows by the month. These skills close it by pointing an agent at the right source of truth, validating fixes against live diagnostics, and keeping layout, scripting and testing conventions consistent across modules.

The highest-value skills are the ones that stop an agent guessing. moonbit-orientation routes a question to the correct MoonBit reference instead of a stale assumption; moonbit-c-binding codifies the native FFI surface, ownership annotations and AddressSanitizer validation so a C binding is checked rather than improvised; and the two spec-test skills turn a codebase into a contract-first `spec.mbt` plus generated valid and invalid test files.

For teams migrating from OCaml, ocaml2moonbit-migration maps variants, records, exceptions, refs and arrays to their MoonBit equivalents and keeps byte and string heavy behavior intact, which is the part a general model gets wrong most often.

## Usage

| You say | What happens |
|---|---|
| "Answer a question about MoonBit for me" | Loads moonbit-orientation and routes the question to the correct language, package or toolchain source. |
| "Refactor this package to be idiomatic" | Loads moonbit-refactoring and shrinks the public API, converts functions to methods and keeps tests green. |
| "Generate tests from this implementation" | Loads moonbit-extract-spec-test and produces a spec plus valid and invalid test files. |
| "Bind this C library from MoonBit" | Loads moonbit-c-binding and writes extern declarations, stubs and ownership annotations. |
| "Port this OCaml module to MoonBit" | Loads ocaml2moonbit-migration and maps OCaml constructs to their MoonBit equivalents. |
| "Set up a formal spec for this API" | Loads moonbit-spec-test-development and scaffolds a contract-first spec-driven workflow. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/moonbitlang/skills/master/skills/moonbit-orientation/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/moonbitlang/skills/master/skills/moonbit-c-binding/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| moonbit-agent-guide | Pass | Pass | Warn |
| moonbit-orientation | Pass | Pass | Warn |
| moonbit-refactoring | Pass | Pass | Pass |
| moonbit-extract-spec-test | Pass | Pass | Pass |
| moonbit-spec-test-development | Pass | Pass | Pass |
| moonbit-c-binding | Pass | Pass | Pass |
| moonbit-proof | Pass | Pass | Pass |
| ocaml2moonbit-migration | Pass | Pass | Pass |
| make-moonbit-c-bindings | Pass | Pass | Fail |

The sample covers all 9 indexed listings, with 24 Pass, 2 Warn and 1 Fail across the three scanners. The two Warn cells are moonbit-agent-guide and moonbit-orientation (Snyk); the single Fail is make-moonbit-c-bindings (Snyk).

## Limitations

- Snapshot data, verified 2027-01-02: 3,072 combined installs across 9 indexed listings; 39 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- make-moonbit-c-bindings carries an install count but has no matching directory in the current skills/ tree, so its contents could not be reviewed here.
- The repository has no top-level LICENSE file; license files live inside individual vendored skill directories where upstream provides them.
- Vendored skills are overwritten by the daily sync script from their upstream sources, so local edits to those directories will be replaced.
- The default branch is `master`, not `main`, so raw and clone paths must keep that spelling.

## Related

- [Beautiful Rust - Idiomatic Rust Skills Setup](/hermes/skills/catalog/beautifulrust-setup)
- [Actionbook Rust Skills - Rust Guidelines Setup](/hermes/skills/catalog/actionbook-rust-skills-setup)
- [Amethyst Skills - Kotlin & Compose Expertise Setup](/hermes/skills/catalog/amethyst-setup)
- [Awesome Android Agent Skills - Compose and Kotlin Setup](/hermes/skills/catalog/awesome-android-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the whole set at once makes a long skill list some agents shorten.
- Let the agent pick the skill from its description rather than naming it, so the trigger wording does the routing.
- Prefer moonbit-orientation for "does MoonBit have X" questions to avoid stale assumptions about the toolchain.
- Use the spec-test skills together so a codebase gains a spec before it gains new tests.
- For C bindings, keep the AddressSanitizer validation step; it catches ownership errors the compiler will not.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
