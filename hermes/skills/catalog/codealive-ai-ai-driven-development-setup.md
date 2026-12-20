---
title: "AI-Driven Development Skills - Coding Agent Practices Setup"
description: "codealive-ai/ai-driven-development: 1.8K combined installs across 33 listings; practices, protocols and skills for AI-driven software development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/codealive-ai-ai-driven-development-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "agent engineering", "practices", "prompting"]
---

# AI-Driven Development Skills - Setup Guide

**Source:** [codealive-ai/ai-driven-development](https://www.skills.sh/codealive-ai/ai-driven-development) via skills.sh - 1.8K combined installs across 33 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 197 stars, MIT license, `main` branch, last pushed 2026-12-18, 23 skills under `skills/` plus a `hooks/balanced-safety-hooks/` directory (2,416 files).
**Category:** AI-driven development practices
**Quality Tier:** 🟡 Yellow. 20 of 33 sampled skills, 3 scanners each: 38 Pass, 19 Warn, 0 Fail.

AI-Driven Development is an umbrella collection of practices, protocols and skills that work across Claude Code, Codex CLI, OpenCode, Cursor, Gemini CLI, Antigravity and any agent supporting the Agent Skills standard. The README frames it as 23 skills plus one standalone safety hook.

The suite spans engineering practices, agent reflection and meta-skills, research, multi-agent orchestration and system health. Several listings have since been consolidated or moved to sibling repositories: the management skills were folded into `coding-agents-management`, `agents-consilium` moved to CodeAlive-AI/pragmatic-orchestration, and `apple-app-store-reviewer` moved to CodeAlive-AI/vibe-stack. The install index still counts those older listings.

## Installation

The README recommends the Skills CLI, which works across 12+ agents:

```bash
npx skills add CodeAlive-AI/ai-driven-development
npx skills add CodeAlive-AI/ai-driven-development --skill prompt-engineering
```

A Claude Code plugin marketplace route is also documented:

```text
/plugin marketplace add CodeAlive-AI/ai-driven-development
/plugin install ai-driven-development@ai-driven-development
```

Restart the agent for changes to take effect. The Bash safety hook ships separately under `hooks/balanced-safety-hooks/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| maintaining-windows-health | 246 | Windows 11 disk cleanup, optimization and proactive health alerting playbook. |
| prompt-engineering | 196 | Universal prompt engineering techniques for any LLM. |
| maintaining-macos-health | 119 | macOS disk cleanup, optimization and health alerting playbook. |
| fpf-problem-solving | 96 | First Principles Framework library with 36 domain frameworks for rigorous thinking. |
| ubiquitous-language | 88 | Maintains a project thesaurus following DDD ubiquitous language principles. |
| code-that-fits-in-your-head | 85 | Heuristics for code shape after Mark Seemann's book, updated for coding agents. |
| bug-fix-protocol | 63 | 8-step protocol treating each production bug as a code defect plus a testing gap. |
| hooks-management | 60 | Managed hooks and automation across coding agents (now consolidated into coding-agents-management). |
| agents-consilium | 60 | Convened a council of architect models on risky changes (moved to pragmatic-orchestration). |
| skills-management | 59 | Search, install, remove, update and sync skills across 13+ agents. |
| investigating-repository-history | 55 | Investigates git history and PRs before risky code changes. |
| mcp-management | 53 | Searched, installed and configured MCP servers across coding agents (now consolidated). |
| windows-qa-engineer | 51 | Windows desktop app testing via UFO UIA/Win32 automation MCP. |
| settings-management | 51 | Viewed and configured coding-agent settings files (now consolidated). |
| fetch-url-as-markdown | 49 | Fetches a URL and returns clean Markdown via local trafilatura. |
| semantic-scholar-deep | 46 | Deep research over the Semantic Scholar Graph API. |
| plugins-management | 46 | Created, published and deleted coding-agent plugins (now consolidated). |
| plan-mode | 46 | Enforces a planning gate before editing code. |
| agentic-readiness | 46 | Audits and improves repositories for reliable agentic work. |

The remaining 14 indexed listings range from 1 to 45 installs.

## Why This Matters for Hermes Agents

Coding agents fail in predictable ways: they skip planning, trust a stale test, name things inconsistently and bloat the codebase. This collection turns the fixes into named skills, so the agent reaches for a protocol instead of improvising, and the "not for" boundaries in each skill keep the protocols from colliding.

The safety-hook design is worth borrowing. `bug-fix-protocol` treats every production bug as two failures, the code defect and the testing system that let it through, which is the kind of discipline that compounds across a long project.

The consolidation history is a cautionary note on drift: install counts still list skills that have since been folded into `coding-agents-management` or moved to other repositories. When you import a large suite, expect the index to outrun the current tree, and check the current repo before trusting a listing.

## Usage

| You say | What happens |
|---|---|
| "Plan this feature before touching code" | Loads `plan-mode` and enforces an evidence-based planning gate. |
| "Fix this production bug" | Loads `bug-fix-protocol` and runs the 8-step disciplined fix. |
| "Improve this prompt" | Loads `prompt-engineering` and applies the universal toolkit. |
| "Why does this code exist here?" | Loads `investigating-repository-history` and cites git and PR evidence. |
| "Audit this repo for agentic readiness" | Loads `agentic-readiness` and reviews AGENTS.md and CLAUDE.md routing. |
| "What should I call this module?" | Loads `ubiquitous-language` and checks the project thesaurus. |
| "Free up space on this Mac" | Loads `maintaining-macos-health` and runs the cleanup playbook. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/CodeAlive-AI/ai-driven-development/main/skills/prompt-engineering/SKILL.md | head -12
```

After installing, list your agent's skills directory and confirm the installed skill names match the current tree; note that `hooks-management`, `mcp-management`, `settings-management`, `plugins-management` and `agents-consilium` no longer have matching directories in this repository.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| maintaining-windows-health | Pass | Warn | Warn |
| prompt-engineering | Pass | Warn | Pass |
| maintaining-macos-health | Pass | Warn | Warn |
| fpf-problem-solving | not parsed | not parsed | not parsed |
| ubiquitous-language | Pass | Pass | Warn |
| code-that-fits-in-your-head | Pass | Pass | Warn |
| bug-fix-protocol | Pass | Pass | Pass |
| hooks-management | Pass | Pass | Pass |
| agents-consilium | Pass | Warn | Warn |
| skills-management | Pass | Pass | Warn |
| investigating-repository-history | Pass | Pass | Warn |
| mcp-management | Pass | Warn | Warn |
| windows-qa-engineer | Pass | Warn | Warn |
| settings-management | Warn | Pass | Pass |
| fetch-url-as-markdown | Pass | Pass | Warn |
| semantic-scholar-deep | Pass | Pass | Warn |
| plugins-management | Pass | Warn | Pass |
| plan-mode | Pass | Pass | Pass |
| agentic-readiness | Pass | Pass | Pass |
| clipboard | Pass | Pass | Pass |

The sample covers 20 of 33 listings. Most verdicts are Pass with a spread of Warns on Socket and Snyk; no sampled skill carries a Fail. One sampled skill (`fpf-problem-solving`) returns `not parsed` across all three scanners, so its verdicts are not available from skills.sh. The system-health and MCP skills carry the most Warn cells and run local cleanup or config tooling, so read those before adopting.

## Limitations

- Snapshot data, verified 2026-12-19: 1,808 combined installs across 33 indexed listings; 197 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The install index outruns the tree: `hooks-management`, `mcp-management`, `settings-management`, `plugins-management` and `agents-consilium` carry install counts but no longer have matching directories here, having been consolidated or moved to sibling repositories.
- One sampled skill (`fpf-problem-solving`) has no parsed skills.sh verdicts across all three scanners.
- The README's skills CLI and plugin marketplace routes are Claude-Code-centric; other agents follow the Agent Skills standard layout.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)
- [Apple Skills - iOS and macOS Development Suite Setup](/hermes/skills/catalog/apple-skills-setup)
- [Claude Codex Settings - Configs, Plugins and Hooks Setup](/hermes/skills/catalog/claude-codex-settings-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Check the current tree before installing any listing, since several skills have moved or been consolidated since the index was built.
- Treat `bug-fix-protocol` as a template for your own post-mortem workflow, not just a bug-fix tool.
- Use `plan-mode` on anything larger than a one-line edit; it refuses to touch code before a plan exists.
- Read the "not for" clauses in each skill so overlapping protocols route to the right owner.
- The Bash safety hook ships separately, so install it from `hooks/balanced-safety-hooks/` if you want the guard.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
