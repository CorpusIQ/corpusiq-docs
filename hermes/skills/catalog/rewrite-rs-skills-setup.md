---
title: "Rust Skills - Idiomatic Rust and Language Porting"
description: "rewrite-rs/skills: 3.7K combined installs across 28 listings; idiomatic Rust skills for writing real Rust and porting code from other languages."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rewrite-rs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "rust", "porting", "idiomatic"]
---

# Rust Skills - Setup Guide

**Source:** [rewrite-rs/skills](https://www.skills.sh/rewrite-rs/skills) via skills.sh - 3.7K combined installs across 28 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [rewrite-rs/skills](https://github.com/rewrite-rs/skills), 44 stars, BSD-3-Clause license, branch main, last pushed 2026-11-21, not archived. Skills are nested under skills/<bucket>/<name>/SKILL.md across rust, porting, workflow and misc buckets.

**Category:** Rust engineering - idiomatic Rust craft, ownership and error handling, plus one porting skill per source language for moving code into Rust.

**Quality Tier:** 🟡 Yellow - the sampled skills carry Warn verdicts but no Fail.

rewrite-rs/skills is a 28-skill set that teaches Rust judgment rather than snippets. It splits into four areas: Rust craft (idioms, ownership, errors, types, async, unsafe, performance, concurrency, observability and docs), porting (one skill per source language, C, C++, Go, Java, Python and TypeScript, over a shared migration spine), workflow (review, testing, setup and a router) and misc (CI, hooks, macros, serde, FFI and supply chain).

The set treats clone, unwrap and expect as design smells to resolve rather than shortcuts to reach for, pushes illegal states into the type system, and backs every port with a parity contract so a port that compiles is not mistaken for a port that matches its source. Each skill fires on its own when a task matches its description, and rust-skills-map acts as the router that tells you which skill owns a given decision.

## Installation

Pick one route. The managed plugin routes install a read-only bundle; the file-copy routes write editable files you own. Installing through both duplicates every skill.

Claude Code, inside a session:

```
/plugin marketplace add rewrite-rs/skills
/plugin install rewrite-rs-skills@rewrite-rs
```

Or from a terminal:

```bash
claude plugin marketplace add rewrite-rs/skills
claude plugin install rewrite-rs-skills@rewrite-rs
```

Any agent via npx:

```bash
npx skills@latest add rewrite-rs/skills
```

GitHub CLI (Copilot and others):

```bash
gh skill install rewrite-rs/skills --all
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rust-performance | 161 | Profile before optimizing, cut allocation out of hot paths, and treat LTO, codegen-units, PGO and target-cpu as the last five percent. |
| idiomatic-rust | 159 | Write Rust that reads like Rust: iterator pipelines, From and Into, derives and newtypes over boilerplate. |
| rust-errors | 157 | Result over unwrap, thiserror for libraries, anyhow for binaries, and error types callers can act on. |
| rust-code-review | 152 | Two-axis review (standards and spec) over a Rust diff, layered on the repo lint configuration. |
| async-rust | 151 | Runtime choice, Send and Sync bounds, cancellation safety, and blocking work inside async contexts. |
| ownership-not-clone | 150 | Ownership and borrowing instead of clone, Rc, RefCell or Arc to silence the borrow checker. |
| rust-testing | 145 | Unit, integration, doc, property, snapshot and golden tests, plus differential tests that prove a port matches. |
| rust-concurrency | 142 | Pick the concurrency model from the workload: rayon, scoped threads, channels, and the weakest correct atomic ordering. |
| rust-api-design | 141 | Public surface, trait design and semver discipline for a crate's API. |
| port-to-rust | 138 | Parity contract, phase sequence and differential proof for a port into Rust. |
| type-driven-design | 136 | Make illegal states unrepresentable in the type system. |
| unsafe-rust | 132 | Justify, document and verify unsafe blocks with Miri. |
| rust-serde | 132 | Serde as the validating boundary between a wire format and a domain type. |
| rust-observability | 128 | Structured events with named fields, spans, and no secrets in logs. |
| setup-rust-skills | 126 | Lint, format and a recorded project posture file for a Rust repo. |
| rust-skills-map | 126 | Router over the skill set: which skill owns which decision. |
| rust-docs | 125 | Doc comments as API contract, with doctests that actually run. |
| rust-supply-chain | 123 | Dependency advisories, licenses and duplicates, each ending in a decision. |
| rust-ffi | 122 | A translating FFI boundary with explicit ownership and no panics crossing it. |
| setup-rust-ci | 121 | A GitHub Actions workflow that runs what the skills run locally. |
| rust-macros | 119 | Macros as a last resort, by-example first, with errors that point at the caller. |
| port-from-python | 119 | Python-to-Rust construct mapping and the PyO3 boundary. |
| setup-rust-pre-commit | 117 | Fast format-and-lint hooks, with CI left as the gate. |
| port-from-cpp | 113 | C++-to-Rust mapping: RAII, smart pointers, templates and the cxx bridge. |
| port-from-typescript | 112 | TypeScript and JavaScript mapping, with the napi-rs and wasm boundaries. |
| port-from-java | 110 | Java-to-Rust mapping: hierarchies to enums and exceptions to Result. |
| port-from-c | 109 | C-to-Rust mapping: pointers, ownership, unions and the bindgen boundary. |
| port-from-go | 104 | Go-to-Rust mapping: goroutines, channels, interfaces and error values. |

No indexed listings fall below the 100-install threshold; all 28 appear above.

## Why This Matters for Hermes Agents

Rust code written by an agent compiles and runs but often reads like whatever language it was translated from: index loops instead of iterators, hand-written conversions instead of From and Into, and clone or unwrap used to quiet the borrow checker instead of fixing the design. These skills push toward the shape a Rust reader expects, not just code the compiler accepts. The porting skills add the discipline a multi-language migration needs: a parity contract that names what done means, a phase sequence, and differential tests that prove the port matches its source before anyone deletes the original. The workflow skills close the loop, turning advice into lint configuration, tests that fail on behavior change and a review that ends in a verdict. For a team shipping or porting Rust, the set is a single, self-consistent standard across every decision an agent makes.

## Usage

| You say | What happens |
|---|---|
| "Make this Rust more idiomatic" | idiomatic-rust swaps index loops for iterators and hand-written conversions for From and Into. |
| "Why is my async task hanging?" | async-rust checks Send bounds, cancellation safety and blocking work inside the async context. |
| "Design an error type for this library" | rust-errors picks thiserror over anyhow and defines errors callers can match on. |
| "Review this Rust PR" | rust-code-review runs a two-axis review over the diff and ends in a verdict. |
| "Port this Python module to Rust" | port-from-python maps constructs and defines the PyO3 boundary. |
| "Which skill owns this decision?" | rust-skills-map routes the task to the single owning skill. |
| "Set up CI for this Rust repo" | setup-rust-ci writes a GitHub Actions workflow that runs what the skills run locally. |

## Verification

```bash
# Read one craft skill contract before installing
curl -fsSL https://raw.githubusercontent.com/rewrite-rs/skills/main/skills/rust/idiomatic-rust/SKILL.md | head -n 12
# Read the review workflow skill
curl -fsSL https://raw.githubusercontent.com/rewrite-rs/skills/main/skills/workflow/rust-code-review/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rust-performance | Pass | Pass | Pass |
| idiomatic-rust | Pass | Pass | Pass |
| rust-errors | Pass | Pass | Pass |
| rust-code-review | Warn | Pass | Warn |
| async-rust | Pass | Pass | Pass |
| ownership-not-clone | Pass | Pass | Pass |
| rust-testing | Pass | Pass | Pass |
| rust-concurrency | Pass | Pass | Pass |

Of the 8 sampled skills, rust-code-review carries a Gen Agent Trust Hub Warn and a Snyk Warn; none fail.

## Limitations

- Snapshot data, verified December 7, 2026: 3,670 combined installs across 28 indexed listings; 44 GitHub stars; BSD-3-Clause license; last pushed 2026-11-21. Counts drift over time.
- All 28 indexed listings sit at or above the 100-install threshold, so the table above is complete with no tail.
- Skills are nested under skills/<bucket>/<name>/, so a plain clone does not surface them; the plugin route or the flatten-and-copy loop is required.
- The OpenAI Codex plugin route is documented as untested and not run end to end.
- The skills.sh security scanners sampled 8 of the 28 listings; the other 20 carry no verdict.

## Related

- [Beautiful Rust - Idiomatic Rust Skills Setup](/hermes/skills/catalog/beautifulrust-setup)
- [Actionbook Rust Skills - Rust Guidelines Setup](/hermes/skills/catalog/actionbook-rust-skills-setup)
- [Rust Skills - 265 Rules Across 26 Categories](/hermes/skills/catalog/rust-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run rust-skills-map first when a task spans several skills; it routes you to the single owning skill.
- Treat clone, unwrap and expect as design smells to resolve, not shortcuts; every clone should be explainable.
- For a port, write the parity contract before the code so done means parity with the source, not just compiling.
- Keep unsafe behind a written invariant and Miri, so a violation is a report rather than a production incident.
- Install through one route only; the plugin and file-copy routes duplicate skills and drift apart.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
