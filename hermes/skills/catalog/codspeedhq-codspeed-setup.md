---
title: "CodSpeed Skills - Performance Benchmarking Setup"
description: "codspeedhq/codspeed: 1.9K combined installs across 3 listings; benchmark, optimize and catch performance regressions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/codspeedhq-codspeed-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "performance", "benchmarking", "optimization"]
---

# CodSpeed Skills - Setup Guide

**Source:** [codspeedhq/codspeed](https://www.skills.sh/codspeedhq/codspeed) via skills.sh - 1.9K combined installs across 3 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 515 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-18, three skills at `skills/<name>/SKILL.md` inside a large Rust CLI monorepo (504 files).
**Category:** Performance testing / benchmarking
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

CodSpeed is an all-in-one performance testing toolkit, and CodSpeedHQ ships three agent skills on top of it: `codspeed-optimize` for autonomous performance optimization, `codspeed-setup-harness` for wiring up benchmarks and the harness, and `codspeed-write-benchmarks` for keeping measurements valid and stable. The skills layer sits on a mature CLI that measures with CPU simulation, differential flamegraphs and memory profiling across Python, Rust, Node.js, Go and C/C++.

The skills are the agent-facing entry to a larger product: the README centers the CLI install, CI integrations and the CodSpeed dashboard, while the three SKILL.md files teach an agent to drive that pipeline. The optimizer loops on benchmark results and flamegraphs, the setup skill integrates a benchmarking framework such as criterion or pytest-benchmark, and the write-benchmarks skill handles noisy, flaky or optimized-out benchmarks.

## Installation

The README carries no `npx skills add` line; it installs the CLI and the skills.sh listing command is:

```bash
npx skills add codspeedhq/codspeed
```

The README's own install is the CLI:

```bash
curl -fsSL https://codspeed.io/install.sh | bash
```

Then authenticate and run a first benchmark:

```bash
codspeed auth login
```

The `codspeed exec` subcommand benchmarks any program; the README separates the instrument flags from the program with a double-hyphen terminator, for example `codspeed exec` followed by `python my_script.py`. The `codspeed exec` path needs no code changes; `codspeed run` wires language-specific harnesses such as pytest, criterion and vitest for deeper instrumentation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codspeed-optimize | 1,353 | Autonomously optimize code using CodSpeed benchmarks, flamegraphs and iterative improvement. |
| codspeed-setup-harness | 473 | Set up CodSpeed benchmarks and the harness, wiring a benchmarking framework for a project. |
| codspeed-write-benchmarks | 26 | Write, fix and maintain benchmarks so CodSpeed measurements stay valid and stable. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Performance regressions are easy to miss in review and expensive to find later, and a benchmark that is noisy or silently optimized out gives false confidence. CodSpeed's skills close that loop: one skill establishes stable benchmarks, another keeps them honest, and the third closes the optimization loop by reading flamegraphs and iterating. For a Hermes agent, that is a repeatable performance workflow rather than ad-hoc profiling.

The <1% variance claim matters here. CodSpeed uses CPU simulation to make measurements stable across load, which is what lets an agent trust a before-and-after comparison instead of dismissing a 4% change as noise. The differential flamegraph then pinpoints what actually got slower, commit by commit, so the optimize skill works from evidence rather than guessing.

CI integration rounds out the picture: merge protection and PR comments move performance from a manual check to a gate, and the skills know how to set up that gate. The setup skill also triggers when the optimize skill needs benchmarks that do not exist yet, so the two cooperate instead of overlapping.

## Usage

| You say | What happens |
|---|---|
| "Make this function faster" | Runs the optimize skill to benchmark, find the bottleneck and iterate. |
| "Set up CodSpeed for this repo" | Wires the harness and configures codspeed.yml with a benchmark framework. |
| "This benchmark is flaky" | Diagnoses noise and rewrites the benchmark so measurements stabilize. |
| "Why did this benchmark report no execution time?" | Detects an optimized-out benchmark and repairs it. |
| "Benchmark my binary" | Runs `codspeed exec` with no code changes and reports the instruments. |
| "Block PRs that slow us down by 5%" | Configures merge protection and status checks in CI. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/CodSpeedHQ/codspeed/main/skills/codspeed-optimize/SKILL.md | head -12
```

After installing, run a trivial program through the `codspeed exec` subcommand to confirm the CLI measures it, then `codspeed auth login` to link results to your account.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codspeed-optimize | Pass | Pass | Pass |
| codspeed-setup-harness | Pass | Pass | Pass |
| codspeed-write-benchmarks | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings. All 9 verdicts are Pass across the three scanners; there are no Warns or Fails. The CLI runs your binaries and uploads results to the CodSpeed dashboard, so review what is measured and uploaded before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,852 combined installs across 3 indexed listings; 515 GitHub stars; Apache-2.0 license; last pushed 2026-12-18. Counts drift over time.
- GitHub metadata reports Apache-2.0, but the tree carries both a LICENSE-APACHE and a LICENSE-MIT file; the repo is effectively dual-licensed, so read both before redistribution.
- The README targets the CLI and CI, not the skills; the skills.sh listing command is not documented in the README, so install via the listing and confirm the skill directories exist.
- The CLI officially supports Ubuntu 22.04, 24.04, 26.04 and Debian 12; other Linux distributions may work but are not officially supported, and memory mode needs eBPF.
- Optimization is iterative and can change code behavior; the skills propose changes, and a human or a passing test suite should confirm correctness before merge.

## Related

- [LangChain Skills Benchmarks - Agent Skill Design Testing](/hermes/skills/catalog/langchain-ai-skills-benchmarks-setup)
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let `codspeed-setup-harness` own first-time wiring and `codspeed-write-benchmarks` own ongoing maintenance; the skills name each other's boundaries explicitly.
- Prefer `codspeed exec` for a quick one-off measurement and `codspeed run` when you want benchmarks versioned in the repo.
- Trust the before-and-after comparison only after CPU simulation stabilizes the numbers; a <1% variance claim only holds on the supported instruments.
- Put merge protection in CI so the optimize skill's improvements are verified automatically before landing.
- For memory work, use `--mode memory` and note it needs eBPF and supports Rust, C/C++, Python 3.12+ and Node.js allocations.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
