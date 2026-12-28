---
title: "AgentSkills - Reusable Coding Agent Skills Setup"
description: "trancong12102/agentskills: 1.2K combined installs across 32 listings; reusable skills for AI coding agents, now the ora research-agent plugin."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/trancong12102-agentskills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "code search", "code review"]
---

# AgentSkills - Setup Guide

**Source:** [trancong12102/agentskills](https://www.skills.sh/trancong12102/agentskills) via skills.sh - 1.2K combined installs across 32 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 7 stars, MIT license, `main` branch, last pushed 2026-12-22, no per-skill directories; the repository is now the ora plugin (`plugins/ora/` with two research agents, hooks and scripts), 21 files.
**Category:** AI coding agent skills (research agents, code search, code review)
**Quality Tier:** 🟡 Yellow. 20 of 32 sampled skills, 3 scanners each: 47 Pass, 13 Warn, 0 Fail.

trancong12102/agentskills is a Claude Code plugin collection by Cong Tran. skills.sh indexes 32 listings with 1,172 combined installs, but the repository has since been rebranded: the current `main` branch (last pushed 2026-12-22) ships only the ora plugin, two research agents (`explore` for the local codebase, `research` for external sources) plus an answer-log hook and an audit script. None of the 32 indexed skills have directories in the current tree, so the index reflects an earlier state of the repository.

The ora plugin is intentionally minimal. Each agent receives the outcome it is after and the bar an answer must clear, then picks its own tools through Claude Code's Bash tool. Answers are logged to `~/.claude/ora/answers.jsonl`, and `scripts/audit-answers.py` reports answers whose conclusions cite versions or dates their own sources do not carry.

## Installation

skills.sh lists `npx skills add trancong12102/agentskills`; the README carries no skills CLI command and installs the ora plugin through the Claude Code plugin marketplace instead.

```bash
/plugin marketplace add trancong12102/agentskills
/plugin install ora@agentskills
brew bundle --file ~/.claude/plugins/marketplaces/agentskills/plugins/ora/Brewfile
```

The Brewfile covers the CLIs Homebrew carries; the rest (for example the tinyfish CLI and Sourcegraph scip indexers) install separately, as the plugin README lists. Set `TINYFISH_API_KEY` to give the research agent parallel page fetches; without it, research falls back to built-in web tools.

## What It Provides

Every row below carries the skills.sh install count from the index. None of these skills have directories in the current repository and no descriptions are available, so the Use For column marks that fact rather than guessing behavior.

| Skill | Installs | Use For |
|---|---|---|
| deps-dev | 151 | Indexed listing; no counterpart in the current tree and no description available. |
| council-review | 145 | Indexed listing; no counterpart in the current tree and no description available. |
| oracle | 141 | Indexed listing; no counterpart in the current tree and no description available. |
| context7 | 86 | Indexed listing; no counterpart in the current tree and no description available. |
| conventional-commit | 57 | Indexed listing; no counterpart in the current tree and no description available. |
| godgrep | 51 | Indexed listing; no counterpart in the current tree and no description available. |
| godfetch | 51 | Indexed listing; no counterpart in the current tree and no description available. |
| react-advanced | 49 | Indexed listing; no counterpart in the current tree and no description available. |
| rust-advanced | 48 | Indexed listing; no counterpart in the current tree and no description available. |
| react-web-advanced | 48 | Indexed listing; no counterpart in the current tree and no description available. |
| react-native-advanced | 48 | Indexed listing; no counterpart in the current tree and no description available. |
| effect-advanced | 46 | Indexed listing; no counterpart in the current tree and no description available. |
| typescript-advanced | 45 | Indexed listing; no counterpart in the current tree and no description available. |
| commit | 25 | Indexed listing; no counterpart in the current tree and no description available. |
| brainstorming | 23 | Indexed listing; no counterpart in the current tree and no description available. |
| ast-grep | 23 | Indexed listing; no counterpart in the current tree and no description available. |

The remaining 16 indexed listings range from 1 to 22 installs.

## Why This Matters for Hermes Agents

The ora plugin is a lesson in what a modern research agent should ship: an outcome and an acceptance bar, not a method. Each agent searches in its own context and hands back only the answer, so a broad search does not flood the main conversation. A Hermes agent that offloads codebase or web questions to a subagent benefits from the same separation.

The answer-audit script is the notable part for builders. It flags answers whose conclusion states a version or date that none of its own sources carry, with an optional model check as a second pair of eyes. That is a concrete, cheap guard against the most common silent failure mode in research: a confident claim with no supporting evidence.

The drift between the skills.sh index and the repository is itself a caution: a listing can outlive the code it describes. Before installing any indexed skill, confirm the directory still exists in the current tree.

## Usage

| You say | What happens |
|---|---|
| "Find where authentication is handled in this repo" | The explore agent searches the local codebase and returns the answer. |
| "What changed in the latest FastAPI release?" | The research agent answers from docs, public repos and the web. |
| "Audit my logged ora answers" | scripts/audit-answers.py flags answers whose version or date claims their sources do not carry. |
| "Search the web for how to configure X" | The research agent runs its own tools and hands back only the result. |
| "Check the codebase for the auth module" | The explore agent returns the relevant files and paths, read-only. |

## Verification

Confirm the ora plugin files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/trancong12102/agentskills/main/plugins/ora/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/trancong12102/agentskills/main/plugins/ora/.claude-plugin/plugin.json
```

The repository README can intermittently return a Varnish 503 error; the raw files above return 200. After installing, `/plugin` should list ora, and the explore and research agents appear as available agents.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deps-dev | Pass | Pass | Pass |
| council-review | Warn | Warn | Warn |
| oracle | Warn | Pass | Warn |
| context7 | Pass | Warn | Warn |
| conventional-commit | Pass | Pass | Pass |
| godgrep | Pass | Pass | Pass |
| godfetch | Pass | Pass | Warn |
| react-advanced | Pass | Pass | Pass |
| rust-advanced | Pass | Pass | Pass |
| react-web-advanced | Pass | Pass | Pass |
| react-native-advanced | Pass | Pass | Pass |
| effect-advanced | Pass | Pass | Pass |
| typescript-advanced | Pass | Pass | Pass |
| commit | Pass | Pass | Pass |
| brainstorming | Pass | Pass | Pass |
| ast-grep | Pass | Pass | Pass |
| github-codebase-search | Warn | Warn | Warn |
| codebase-search | Warn | Pass | Warn |
| test-driven-development | Pass | Pass | Pass |
| ts-reuse-review | Pass | Pass | Pass |

The sample covers 20 of 32 indexed listings, with 47 Pass, 13 Warn and 0 Fail across the three scanners. Warn cells land in council-review and github-codebase-search (three each), oracle, context7 and codebase-search (two each) and godfetch (one). These verdicts cover the indexed listings, not the current ora plugin, which was not in the sample.

## Limitations

- Snapshot data, verified 2026-12-27: 1,172 combined installs across 32 indexed listings; 7 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- The 32 indexed listings have no directories in the current tree; the repository is now the ora plugin, so the skills.sh index is stale and the indexed skills cannot be installed as listed.
- Only 20 of the 32 listings carry a sampled security verdict, and those verdicts describe the stale index entries rather than the current plugin.
- The ora plugin installs no CLIs; the agents expect tools such as ast-grep, ctags, scc, difft, duckdb, syft and scip for code, and tinyfish, lightpanda, markitdown and pdftotext for web work.
- The research agent needs TINYFISH_API_KEY for parallel fetches and falls back to built-in web tools without it; the audit's optional model check needs JEV_API_KEY.

## Related

- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [Review Loop Skill - Continuous Code Review Discipline](/hermes/skills/catalog/review-loop-skill-setup)
- [Multi-Agent Review - Adversarial Code Review Setup](/hermes/skills/catalog/multi-agent-review-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Before installing any skills.sh listing, confirm the skill directory still exists in the repository tree; this index predates the ora rebrand.
- Give each agent an outcome and a bar, not a method; the prompts that work here keep only what the model cannot know.
- Keep the agent description to a few sentences on what it answers, what it hands back, and what it is not for.
- Set ORA_ANSWER_LOG=0 if you do not want the answer log, which stops growing past 32 MB.
- Run scripts/audit-answers.py with --no-jev for a deterministic, offline audit before paying for the model check.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
