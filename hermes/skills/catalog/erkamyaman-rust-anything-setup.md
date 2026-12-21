---
title: "Rust Anything - Code Migration to Rust Setup"
description: "erkamyaman/rust-anything: 0.5K combined installs across 1 listing; rewrite any app in Rust piece by piece, checked against the original."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/erkamyaman-rust-anything-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "rust", "migration", "code porting", "performance"]
---

# Rust Anything - Setup Guide

**Source:** [erkamyaman/rust-anything](https://www.skills.sh/erkamyaman/rust-anything) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 17,772 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill at `skills/rust-anything/SKILL.md` plus a Rust CLI, demo fixtures and docs (4,114 files).
**Category:** Rust / code migration and porting
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Rust Anything is a single agent skill plus a free, open source CLI that rewrites an app in Rust piece by piece while checking each port against the original. It records what the original program does, replays the same inputs against the Rust port and shows where the two differ, from one hot function up to a whole app.

The CLI works on TypeScript, JavaScript, Python, Go, Ruby, Java, C, PHP, C#, Kotlin, PowerShell and Swift, and runs locally with or without a coding agent, with no account and no telemetry. The skill drives the same loop inside an agent: profile, plan, bridge, record, port, diff, bench, shadow and gate.

## Installation

Install the CLI with Cargo and check the toolchain:

```bash
cargo install rust-anything
rust-anything doctor
rust-anything analyze .
```

The skill installs through the repo layout; the skills.sh listing command is:

```bash
npx skills add erkamyaman/rust-anything
```

Run `rust-anything setup` to connect a coding agent, and `rust-anything mcp` for the MCP server. `doctor` checks the runtimes; `analyze` ranks migration candidates by runtime dependency without using a model or changing your code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rust-anything | 524 | Port TS/JS, Python, Go, Ruby, Java, C, PHP, C#, Kotlin, PowerShell or Swift to Rust, checked against the original. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A migration fails when nobody defines which behavior must stay the same. Rust Anything makes that explicit: record the original first, port one unit, replay the same inputs, and let the gate decide whether the port cleared the checks. For a Hermes builder delegating a port to an agent, that is a verifiable acceptance loop instead of a vibes-based rewrite.

The tool is honest about its own limits. A passing gate names what its tests did not show, `worth-it` measures the ceiling speedup before any port and says keep the original when Rust would not pay off, and `drift` re-asks the original every recorded input to catch behavior that changed underneath the port.

The recorded results are concrete: Prettier, ESLint and json-server were ported and replayed end to end, with json-server serving all 514 recorded HTTP requests without Node. That evidence base is what makes the skill credible for production migrations rather than a toy.

## Usage

| You say | What happens |
|---|---|
| "Is porting this Python function to Rust worth it?" | `worth-it` profiles one real run and reports the ceiling speedup and token cost. |
| "Port this TypeScript module to Rust" | `bridge` creates the crate and bindings, then record, port, diff and gate run in order. |
| "Migrate this whole Express server" | `app record` captures requests and `app replay` tracks matches and fallbacks per route. |
| "Did the original behavior change?" | `drift` re-asks the original every recorded input and shows each changed answer. |
| "Check my port against the original" | `diff` compares the port with the recording and `gate` runs behavior, build and test checks. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/erkamyaman/rust-anything/main/skills/rust-anything/SKILL.md | head -12
```

After installing, run `rust-anything doctor` to confirm the toolchain, then `rust-anything analyze .` in a project to confirm the CLI reads it without modifying code.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rust-anything | Pass | Pass | Warn |

The single sampled skill passes the Gen Agent Trust Hub and Socket and carries Warn on Snyk. The README states the CLI, its MCP server and the bundled skill send no code, recordings or results anywhere and collect no telemetry; what reaches the network is what you run (Cargo, package managers, the RustSec database when gating). Review the Snyk report before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 524 combined installs across 1 indexed listing; 17,772 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The last-pushed date (2026-12-21) is one day after the snapshot date (2026-12-20); it is carried verbatim and likely reflects a timezone offset.
- Recording runs the original's real code, so work on a copy and point servers at a test database; `record --sandbox` limits network and makes the repo read-only.
- A passing gate still names what its tests did not show; untested inputs can behave differently.
- Language support varies by confidence: several languages are verified on real code and several are tested on fixtures only.

## Related

- [Rust Skills - Idiomatic Rust and Language Porting](/hermes/skills/catalog/rewrite-rs-skills-setup)
- [Esri Developer Agent Skills - ArcGIS Development Setup](/hermes/skills/catalog/esri-developer-agent-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Python Skills - Engineering Standards Suite Setup](/hermes/skills/catalog/wdm-python-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `rust-anything worth-it .` with your workload command after it before porting anything; it says keep the original when Rust would not pay off.
- Record the original first with integration tests or golden files, and include failures and side effects you care about.
- Move one slice at a time and keep both versions running; `shadow` compares calls while the original still answers.
- Batch hot loops so they run in Rust on all cores rather than crossing the language boundary per call.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
