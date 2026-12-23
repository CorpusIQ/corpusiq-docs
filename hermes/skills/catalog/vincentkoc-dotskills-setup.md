---
title: "Dotskills - Codex and OpenClaw Skills Setup"
description: "vincentkoc/dotskills: 0.7K combined installs across 23 listings; curated Codex and OpenClaw skills for automation, debugging, and agent workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vincentkoc-dotskills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "codex", "openclaw", "technical writing"]
---

# Dotskills - Setup Guide

**Source:** [vincentkoc/dotskills](https://www.skills.sh/vincentkoc/dotskills) via skills.sh - 0.7K combined installs across 23 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 111 stars, MIT license, `main` branch, last pushed 2026-12-16, first-party skills under `skills/` plus vendored third-party skills under `vendor/`, 242 files.
**Category:** Agent tooling / Codex and OpenClaw (automation, technical docs, repo operations, skill mining)
**Quality Tier:** 🟡 Yellow. 20 of 23 sampled skills, 3 scanners each: 47 Pass, 13 Warn, 0 Fail.

dotskills is a personal .skills repository for Codex, Cursor, OpenClaw, and agent-first tooling. It treats a skill as a runtime module rather than a one-off prompt: a stable interface, an opinionated workflow, and bundled resources that can be installed, versioned, tested, and reused.

The repo is a `catalog.yaml`-driven collection of first-party skills plus vendored upstream skills (Reverse Engineer Anything and Anthropic's skill-creator). The top listings are the documentation and integration skills, with a long tail of maintainer tooling for Vincent's own repos (graincrawl, crawlkit, ghcrawl) and OpenClaw PR operations.

## Installation

Install one skill at a time with the skills CLI:

```bash
npx skills add vincentkoc/dotskills --skill ghcrawl-cluster-operator -y
npx skills add vincentkoc/dotskills --skill technical-documentation -y
```

List available public skills with `npx skills add vincentkoc/dotskills --list`. A `make sync` workflow also installs skills and Codex slash-command prompts for the `codex` profile.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| technical-documentation | 242 | Build, review and audit docs with Simplified Technical English and sharded large-tree audits. |
| technical-integrations | 98 | Hunt existing integration patterns and design vendor-agnostic API, RFC and SDK plans. |
| technical-deslop | 90 | Remove AI-style noise from staged and branch diffs while preserving behavior. |
| technical-skill-finder | 79 | Mine agent logs to discover high-value candidate skills and draft creation recommendations. |
| opik-optimizer | 40 | Optimize LLM prompts, tools and agents in Opik; removed from the current tree, SKILL.md at historical commit e0b7247b. |
| opik-integrations-auditor | 37 | Audit and document Opik integrations across SDKs and backend; removed from the current tree, SKILL.md at historical commit e0b7247b. |
| semantic-slicing | 34 | Build local semantic review slices from feature maps and threat candidates for focused review. |
| openclaw-github-dedupe | 27 | Triage GitHub issue and PR clusters, preserving contributor credit while selecting canonical fixes. |
| operations-worktree | 9 | Create managed Git worktrees from a verified healthy owner and report checkout outcomes. |
| graincrawl | 8 | Maintain, verify and release graincrawl, the local-first Granola archive CLI. |
| crawlkit | 8 | Maintain and release the crawlkit Go library with downstream compatibility. |
| codebase-memory-mcp | 8 | Index and verify codebase-memory-mcp graphs through the guarded CLI, and audit duplicate caches. |
| ghcrawl-cluster-operator | 7 | Inspect a ghcrawl SQLite store, refresh summaries and clusters, and extract evidence. |
| codex-session-recovery | 6 | Recover Codex or Claude sessions from tmux panes and agent logs without overwriting evidence. |
| codex-goal-mining | 5 | Mine structured Codex /goal history into evidence-backed rerun suites. |
| tmux-lane-orchestrator | 4 | Manage one tmux agent lane from its matching ops pane and produce manager summaries. |
| tmux-agent-lane-orchestrator | 4 | Monitor one tmux agent lane, classify progress and blockers, and produce concise summaries. |
| openclaw-pr-batch-sweep | 4 | Select, review, repair and land bounded batches of low-risk OpenClaw contributor PRs. |
| crabpot-perf-metrics | 4 | Interpret Crabpot and OpenClaw performance metrics without over-reading noisy samples. |

The remaining 4 indexed listings range from 1 to 2 installs.

## Why This Matters for Hermes Agents

technical-documentation is the headline skill: it applies Simplified Technical English (ASD-STE100) to prose, scales to huge docs trees with sharded audits and ledgers, and fans out to sub-agents. For any agent that writes or reviews documentation, this is a reusable standard rather than ad-hoc style advice.

technical-deslop and technical-skill-finder form a self-improvement loop: one strips AI noise from your own diffs, and the other mines your agent logs to find skills worth building next. Together they turn an agent's accumulated sessions into a signal source.

The OpenClaw maintenance skills (dedupe, PR batch sweep, org branch cleanup) encode conservative, evidence-first operations on real repositories, with immutable snapshots and resumable ledgers, which is a good reference for agents doing bulk GitHub work safely.

## Usage

| You say | What happens |
|---|---|
| "Clean up the AI noise in this diff" | Loads technical-deslop and removes slop while preserving behavior and style. |
| "Audit these docs" | Loads technical-documentation and rewrites prose to Simplified Technical English. |
| "Find skills worth building from my logs" | Loads technical-skill-finder and mines Codex and Cursor session history for candidates. |
| "Dedupe these GitHub issues" | Loads openclaw-github-dedupe and selects canonical fixes while preserving credit. |
| "Recover my crashed tmux session" | Loads codex-session-recovery and rebuilds context without overwriting evidence. |
| "Sweep the next 20 contributor PRs" | Loads openclaw-pr-batch-sweep and lands bounded low-risk batches. |
| "Clean up stale branches" | Loads org-branch-cleanup and prunes merged branches with snapshots and revalidation. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vincentkoc/dotskills/main/skills/technical-documentation/SKILL.md | head -12
```

After installing, read the skill's frontmatter `description` to confirm the trigger wording. Note that opik-optimizer and opik-integrations-auditor were removed from the current tree; their SKILL.md files are only available at historical commits.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| technical-documentation | Warn | Pass | Pass |
| technical-integrations | Pass | Pass | Pass |
| technical-deslop | Pass | Pass | Pass |
| technical-skill-finder | Pass | Pass | Pass |
| opik-optimizer | Pass | Pass | Warn |
| opik-integrations-auditor | Pass | Pass | Pass |
| semantic-slicing | Pass | Pass | Warn |
| openclaw-github-dedupe | Pass | Warn | Warn |
| operations-worktree | Pass | Warn | Pass |
| graincrawl | Pass | Warn | Pass |
| crawlkit | Pass | Pass | Pass |
| codebase-memory-mcp | Pass | Pass | Pass |
| ghcrawl-cluster-operator | Pass | Pass | Warn |
| codex-session-recovery | Pass | Pass | Pass |
| codex-goal-mining | Pass | Pass | Pass |
| tmux-lane-orchestrator | Warn | Warn | Pass |
| tmux-agent-lane-orchestrator | Pass | Pass | Pass |
| openclaw-pr-batch-sweep | Pass | Warn | Warn |
| crabpot-perf-metrics | Pass | Pass | Warn |
| org-branch-cleanup | Pass | Pass | Pass |

The sample covers 20 of 23 indexed listings. No skill carries a Fail; 13 carry Warns spread across Gen Agent Trust Hub, Socket, and Snyk. These are prompt-and-workflow skills, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 720 combined installs across 23 indexed listings; 111 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- opik-optimizer and opik-integrations-auditor were removed from the current tree (commits ad4cfb08 and 10037132) but remain in the skills.sh index; their SKILL.md files are only available at historical commits.
- github-airplane-mode only switches an already-installed compatible low-data guard; installing the skill does not install a network guard or change its mode.
- Some skills are maintainer tooling for Vincent's own repos (graincrawl, crawlkit, ghcrawl-cluster-operator) and assume those specific projects.
- Vendored upstream skills (Reverse Engineer Anything, skill-creator) ship their own licenses and separate install paths.

## Related

- [Context Engineering Kit - Prompt and MCP Setup](/hermes/skills/catalog/context-engineering-kit-setup)
- [Java Development Plugin - 12-Skill Java Engineering Setup](/hermes/skills/catalog/custom-plugin-java-setup)
- [Honeycomb Agent Skill - Observability Setup](/hermes/skills/catalog/honeycomb-agent-skill-setup)
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill` rather than syncing the whole repo.
- Reach for technical-deslop to ship clean diffs and technical-documentation for Simplified Technical English.
- Mine your own agent logs with technical-skill-finder before hand-writing a new skill.
- Use openclaw-pr-batch-sweep for bounded batches of low-risk contributor PRs.
- Keep private skills under `private-skills/` so they are never published to the public repository.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
