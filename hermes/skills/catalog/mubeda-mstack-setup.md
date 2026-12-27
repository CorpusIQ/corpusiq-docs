---
title: "mstack Skills - Spec to Build Agent Workflow Setup"
description: "mubeda/mstack: 2.1K combined installs across 39 listings; daily-driver agent skills for specs, plans, builds, reviews and handoffs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mubeda-mstack-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "spec", "plan", "build", "handoff"]
---

# mstack Skills - Setup Guide

**Source:** [mubeda/mstack](https://www.skills.sh/mubeda/mstack) via skills.sh - 2.1K combined installs across 39 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 0 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-23, one skill per plugin at `plugins/<name>/skills/<name>/SKILL.md` with per-host manifests, 4,986 files.
**Category:** Multi-session agent workflow and delivery (spec, plan, build, review, benchmark, handoff)
**Quality Tier:** 🟠 Orange. 20 of 39 sampled skills, 3 scanners each: 38 Pass, 18 Warn, 4 Fail.

mstack is a single-repository plugin marketplace of daily-driver agent skills by mubeda, read natively as a marketplace by Claude Code and Codex CLI; Antigravity installs each plugin by its folder address. It ships 30 plugins with one canonical SKILL.md each, all running on Claude Code, Codex and Antigravity.

The skills chain cleanly: mstack-brainstorm turns an idea into an approved design brief, mstack-write-specs writes an approved EARS specification, mstack-plan builds a reviewed plan folder, and mstack-build executes it while recording who wrote the code. Review, benchmark, diagnose, handoff and setup helpers surround that loop, with product-work skills (evidence, decisions, anonymize) for non-code tasks. skills.sh indexes 39 listings; 9 are replaced workflow plugins that merged into mstack-build.

## Installation

Claude Code:

```bash
/plugin marketplace add mubeda/mstack
/plugin install mstack-setup@mstack
/reload-plugins
```

Codex: `codex plugin marketplace add mubeda/mstack` then `codex plugin add mstack-setup@mstack`. Antigravity: `agy plugin install https://github.com/mubeda/mstack/tree/main/plugins/mstack-setup`. The skills CLI installs everything as plain skill folders: `npx skills add mubeda/mstack`.

After installing, run mstack-setup: it checks your machine and installs missing skills plus codegraph, ponytail and vendor CLIs from one list after one confirmation. Install single skills with `/plugin install mstack-plan@mstack` (Claude) or `codex plugin add mstack-plan@mstack` (Codex).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mstack-plan | 96 | Turn an approved spec into a reviewed, test-first implementation plan with phases, red-green tasks and progress files. |
| mstack-write-specs | 95 | Interview until decisions are settled, then write an approved EARS specification with scenarios and an independent read. |
| mstack-diagnose | 95 | Find and prove the root cause of a crash, bug, regression, flaky failure, slowdown, hang or leak before fixing. |
| mstack-handoff | 93 | Write one resumable handoff file (branch, HEAD, gates, decisions, next commands) so a fresh session continues cleanly. |
| mstack-backlog-triage | 92 | Read open tracker issues in full, check duplicates, classify with evidence and sort into now, next and defer. |
| mstack-skill-creator | 82 | Create or improve portable agent skills with static checks, benchmarks, plugin packaging and cross-vendor review. |
| mstack-best-model-for | 82 | Pick the model and effort for a task, subagent, lane or reviewer across Claude, Codex and Antigravity. |
| mstack-setup | 81 | Check and install what the mstack skills need at user scope on Linux, macOS and Windows. |
| mstack-find-skills | 80 | Score installed skills per task, vet public candidates on skills.sh and install only after explicit choices. |
| mstack-receive-review | 78 | Process review findings as claims, fix verified ones test-first and log every outcome with a drafted reply. |
| mstack-brainstorm | 78 | Turn an unformed idea into an approved design brief through open questions and numbered rounds. |
| mstack-chief-of-staff | 74 | Own a multi-session goal (release, backlog, migration) with a wiki of dated claims and commit links. |
| mstack-explain-me-better | 69 | Explain AI answers and reports in plain everyday language, dropping nothing that matters. |
| mstack-evidence | 63 | Turn customer feedback into script-verified problem counts and exact quotes without cross-vendor sharing. |
| mstack-product-plan | 62 | Interview about a whole product initiative and produce ordered now/next/later epics with measurable outcomes. |
| mstack-epic | 62 | Detail one epic into scope, plain acceptance statements, fixed limits and open questions. |
| mstack-decisions | 62 | Extract decisions, deciders, open points and action items from meeting notes or transcripts. |

The remaining 22 indexed listings range from 13 to 57 installs.

## Why This Matters for Hermes Agents

mstack's core value is a complete, handoff-safe delivery loop: an idea becomes a spec, a spec becomes a plan, a plan becomes shipped work, and every stage records enough state to resume from a fresh session. For Hermes agents that run long, multi-session jobs, the handoff and chief-of-staff skills solve the hardest practical problem: context loss. The build skill even documents unattended runs where nobody can answer questions.

The review stack is unusually disciplined: independent read-only reviews from up to three vendors, deterministic benchmark scoring, and a receive-review skill that treats every finding as a claim to verify against the code rather than an order to obey. That is the verification-integrity discipline builders want in their own pipelines.

Most advanced features are explicitly opt-in and shipped with rollback instructions, and every experimental capability carries a "live host trials remain BLOCKED" caveat. That candor about what is measured versus promised is rare and worth copying.

## Usage

| You say | What happens |
|---|---|
| "Write a spec for this feature" | Loads mstack-write-specs, interviews until decisions settle and returns an approved EARS spec. |
| "Plan the build for this spec" | Loads mstack-plan and produces a phased, test-first plan folder with progress.md. |
| "Deliver this plan folder" | Loads mstack-build and executes the plan in isolated lanes, then opens one PR with serialized CI. |
| "Review my uncommitted changes" | Loads mstack-code-review and runs read-only reviews from the vendors you pick. |
| "Hand off this work to a fresh session" | Loads mstack-handoff and writes a resumable handoff file without committing or leaking secrets. |
| "What model should I use for this review" | Loads mstack-best-model-for and picks model and effort from one dated table. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mubeda/mstack/main/plugins/mstack-plan/skills/mstack-plan/SKILL.md | head -8
```

After installing, run mstack-setup and confirm each dependency reports its state before starting a build.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mstack-plan | Pass | Warn | Warn |
| mstack-write-specs | Pass | Pass | Fail |
| mstack-diagnose | Pass | Pass | Warn |
| mstack-handoff | Pass | Pass | Warn |
| mstack-backlog-triage | Pass | Pass | Warn |
| mstack-skill-creator | Pass | Warn | Warn |
| mstack-best-model-for | Pass | Pass | Warn |
| mstack-setup | Pass | Pass | Warn |
| mstack-find-skills | Pass | Pass | Warn |
| mstack-receive-review | Pass | Pass | Fail |
| mstack-brainstorm | Pass | Pass | Warn |
| mstack-chief-of-staff | Pass | Pass | Warn |
| mstack-explain-me-better | Pass | Pass | Warn |
| mstack-evidence | Pass | Pass | Warn |
| mstack-product-plan | Pass | Pass | Warn |
| mstack-epic | Fail | Pass | Fail |
| mstack-decisions | Pass | Pass | Pass |
| mstack-research | Pass | Pass | Warn |
| mstack-auto | Pass | Pass | Warn |
| mstack-codex-review-workflow | Pass | Pass | Warn |

The sample covers 20 of 39 indexed listings with 38 Pass, 18 Warn and 4 Fail across the three scanners. The four Fail cells land on mstack-write-specs (Snyk), mstack-receive-review (Snyk) and mstack-epic (Gen Agent Trust Hub and Snyk). The other 19 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 2,059 combined installs across 39 indexed listings; 0 GitHub stars; Apache-2.0; last pushed 2026-12-23. Counts drift over time.
- The repo has 0 GitHub stars and is a single-author personal project.
- skills.sh indexes 39 listings while the repo ships 30 plugins; 9 are replaced workflow plugins that merged into mstack-build.
- Many advanced features are opt-in and experimental, with live host trials marked BLOCKED until separately authorized.
- Antigravity loads only the first 24,000 bytes of a skill body, and longer bodies fail the marketplace check.

## Related

- [Research-Plan-Implement Skills - Agent Workflow Setup](/hermes/skills/catalog/maibornwolff-acf-research-plan-implement-skills-setup)
- [Sentimony Agentic Workflow - Spec to PR Setup](/hermes/skills/catalog/sentimony-agentic-workflow-setup)
- [Filip Stack - Agent Workflow Skills Setup](/hermes/skills/catalog/filipgutica-filip-stack-setup)
- [Niracler Skills - Personal Agent Workflow Plugins Setup](/hermes/skills/catalog/niracler-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install mstack-setup first and let it pull the shared dependencies (codegraph, ponytail, vendor CLIs) in one pass.
- Install only the skills a job needs with `--skill`; a short skill list routes more reliably.
- Ask for the result, not the skill name; mstack-auto routes "use mstack for this" prompts to the right skill.
- Treat reviews as claims to verify: mstack-receive-review fixes only findings it can reproduce.
- For unattended runs, state "Nobody can answer questions" and give the answers up front so the run never stalls.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
