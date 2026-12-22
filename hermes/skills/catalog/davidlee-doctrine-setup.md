---
title: "Doctrine Skills - Agentic Engineering Workflow Setup"
description: "davidlee/doctrine: 4.7K combined installs across 39 listings; a Rust CLI routing coding agents through governed slice, design, plan and review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/davidlee-doctrine-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "agentic engineering", "workflow", "governance"]
---

# Doctrine Skills - Setup Guide

**Source:** [davidlee/doctrine](https://www.skills.sh/davidlee/doctrine) via skills.sh - 4.7K combined installs across 39 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 3 stars, GPL-3.0 license, `main` branch, last pushed 2026-12-08, 39 skills under `plugins/doctrine/skills/<name>/SKILL.md` alongside a Rust CLI and a large `.doctrine/` corpus of ADRs, backlog and shipped memories (14,775 files).
**Category:** Agentic engineering / workflow governance
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

Doctrine is a Rust CLI that, in its own words, "supplements coding agents with the determinism of classical software systems" and bills itself as a harness for your harness. Workflows are pushed down into finite state machines, structured data sits beside markdown so it can be traversed as a graph, and memories decay over time and resurface when the files they concern are touched. Its tagline: "freedom through constraint".

The 39 indexed skills cover a governed engineering loop. `route` gates every substantive task, `slice` scopes the change, `design` and `plan` shape it, `execute` builds it TDD-style, `dispatch` runs confined subprocess workers in isolated worktrees, then `audit`, `reconcile` and `close` land it. Memory skills (`retrieve-memory`, `record-memory`, `canon`) keep durable facts, and `spec-tech`/`spec-product` separate durable specifications from per-slice design.

## Installation

The README installs the CLI, which then distributes the skills. Install the binary:

```bash
curl -sL https://install.doctrinal.systems | sh
```

Or use a pinned prebuilt binary, or `cargo binstall doctrine` / `cargo install doctrine`. Then bootstrap a project:

```bash
cd my_project
doctrine install
```

To install the skills for other agents: `doctrine install --agent codex`, or `--agent universal` for pi and any harness that reads `.agents/skills`. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add davidlee/doctrine`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| code-review | 163 | Verified, severity-ranked findings on the RV ledger for a diff, PR, module or subsystem. |
| pair | 150 | Agentic pair programming: drive a change with a human in the loop, narrating intent and pausing at decisions. |
| handover | 146 | Emit a continuation prompt or handover.md packet when handing work to a fresh context. |
| consult | 146 | Pause before an unanticipated obstacle, a competing-tradeoff decision, or emergent complexity. |
| canon | 145 | Load the project's authoritative rules before acting on architectural or workflow assumptions. |
| retrieve-memory | 144 | Recall durable facts before non-trivial assumptions or touching an unfamiliar subsystem. |
| route | 143 | The mandatory first gate for any substantive work in a Doctrine repo. |
| record-memory | 143 | Capture durable facts, constraints, footguns and reusable workflows before they are lost. |
| plan | 143 | Expand a locked design into an executable phase plan with objective and entry/exit/verification criteria. |
| execute | 143 | Implement one planned, approved phase TDD red/green/refactor and end green. |
| design | 143 | Architecturally shape a slice before implementation until the decisions lock. |
| walkthrough | 142 | Build a reader's mental model of code, a diff, architecture or docs; audit without changing. |
| spec-tech | 142 | Author the technical specification, the durable how of a capability. |
| spec-product | 142 | Author the product specification/PRD: durable intent, requirements and acceptance gates. |
| slice | 142 | Scope emerging code-changing intent into a slice before any design or implementation. |
| preflight | 142 | Bounded up-front research to surface unknowns and assess readiness before the next step. |
| phase-plan | 142 | Expand a phase's authored plan into a disposable runtime phase sheet before executing. |
| inquisition | 142 | User-invoked adversarial hunt for deviations from doctrine, design, plan and acceptance criteria. |
| dispatch | 142 | Drive a slice's phases through confined subprocess workers in isolated worktrees. |
| close | 142 | Formally close a slice once phases are complete, audited and reconciled. |
| audit | 142 | Disposition every finding on the reconciliation review ledger (RV kind) before closure. |

The remaining 18 indexed listings range from 54 to 141 installs.

## Why This Matters for Hermes Agents

Doctrine is a worked reference for anyone building multi-agent pipelines whose failure mode is "the agent forgot the rule". It replaces prose conventions with finite state machines, so the workflow does not depend on how carefully a given prompt was written. The governed loop (route, slice, design, plan, execute, audit, reconcile, close) is a concrete, reusable shape for bounding agent autonomy at each step.

The memory model is worth copying: durable facts decay and resurface only when the files they concern are touched, which keeps context relevant without a permanently bloated prompt. The RV review ledger and the user-invoked `inquisition` skill treat adversarial self-review as a first-class stage rather than an afterthought. Because Doctrine is vendor-agnostic and routes through a single gate, cheaper or less capable models become more reliable, which matters when cost is a design input.

## Usage

| You say | What happens |
|---|---|
| "Let's design a feature..." | The route gate chooses the governing skill, then slice scopes the change before design and plan author the specs. |
| "Review this PR" | code-review produces severity-ranked findings on the RV ledger. |
| "Seek out heresy in this module" | inquisition runs an adversarial hunt for deviations from doctrine, design and acceptance criteria. |
| "Hand this off to a fresh context" | handover emits a continuation prompt or a handover.md packet. |
| "What's the right way to do X here?" | retrieve-memory surfaces the durable rules and memories tied to the files involved. |
| "Implement this phase" | execute moves the phase to in_progress and builds it red/green/refactor, ending green. |
| "Reclaim and close the slice" | audit dispositions every finding, then reconcile and close land a clean final commit. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/davidlee/doctrine/main/plugins/doctrine/skills/route/SKILL.md | head -12
```

After installing, confirm the CLI and the workflow surface:

```bash
doctrine --help
doctrine status
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| code-review | Pass | Pass | Pass |
| pair | Pass | Pass | Pass |
| handover | Pass | Pass | Pass |
| consult | Pass | Pass | Pass |
| canon | Pass | Pass | Pass |
| retrieve-memory | Pass | Pass | Pass |
| route | Pass | Pass | Pass |
| record-memory | Pass | Pass | Pass |
| plan | Pass | Warn | Pass |
| execute | Pass | Pass | Pass |
| design | Pass | Pass | Pass |
| walkthrough | Pass | Pass | Pass |
| spec-tech | Pass | Pass | Pass |
| spec-product | Pass | Pass | Pass |
| slice | Pass | Pass | Pass |
| preflight | Pass | Pass | Pass |
| phase-plan | Pass | Pass | Pass |
| inquisition | Pass | Pass | Pass |
| dispatch | Pass | Pass | Pass |
| close | Pass | Pass | Pass |

The sample covers 20 of 39 indexed listings; the only non-Pass verdict is a single Socket Warn on `plan`, with no Fails. The remaining 19 listings have no skills.sh verdicts yet.

## Limitations

- Snapshot data, verified 2026-12-21: 4,687 combined installs across 39 indexed listings; 3 GitHub stars; GPL-3.0 license; last pushed 2026-12-08. Counts drift over time.
- The repository is multi-licensed: Rust source and binaries are GPL-3.0-only, while `plugins/` and `install/` are MIT. The GitHub license field records GPL-3.0.
- Only 20 of 39 indexed listings carry skills.sh verdicts; the other 19 are unverified.
- The install is a CLI plus bundled skills, not a plain skills folder; the 14,775-file tree is dominated by the `.doctrine/` corpus of ADRs, backlog and shipped memories.
- Doctrine is an opinionated, evolving workflow. The full governed loop is heavy for small one-off tasks, and the skills are designed to be driven by Doctrine itself rather than standalone.

## Related

- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)
- [Multi-Agent Review - Adversarial Code Review Setup](/hermes/skills/catalog/multi-agent-review-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `doctrine onboard` to read the self-documenting agent memories before relying on the defaults.
- Re-run `doctrine install -y` after a new doctrine version; it re-applies templates and skills.
- Use `doctrine install --agent universal` to target pi, codex, or any harness that reads `.agents/skills`.
- The memory-only flag gives you the memory system with your own tooling: `doctrine install --agent claude --only-memory -y`.
- Customize a skill by removing its symlink and copying it out, then `doctrine install` skips existing non-symlinks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
