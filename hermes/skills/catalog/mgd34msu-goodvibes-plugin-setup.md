---
title: "GoodVibes Plugin - Agent Skills and MCP Servers Setup"
description: "mgd34msu/goodvibes-plugin: 1.6K combined installs across 32 listings; a Claude Code plugin for code intelligence, cost analytics, and API workbench."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mgd34msu-goodvibes-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "claude code plugin", "mcp", "code intelligence", "cost analytics"]
---

# GoodVibes Plugin - Setup Guide

**Source:** [mgd34msu/goodvibes-plugin](https://www.skills.sh/mgd34msu/goodvibes-plugin) via skills.sh - 1.6K combined installs across 32 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-08-23, one Claude Code plugin with 25 tools across three MCP servers (intel 15, analytics 7, connect 3) and six `SKILL.md` files under `plugins/goodvibes/skills/` (484 files).
**Category:** Developer tooling / code intelligence / cost analytics
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 48 Pass, 8 Warn, 4 Fail.

GoodVibes is a Claude Code plugin by Mike Davis (mgd34msu) that adds structure-aware code intelligence, session cost analytics, and an authenticated API workbench across three MCP servers. The docs are explicit that the plugin is additive: native tools are never blocked, redirected, or deprecated, every hook fails open, and exactly one hook can stop a command (to keep credentials out of a commit).

The skills.sh index lists 32 skills. The current main tree (v2.3.6) ships six SKILL.md files; the other 26 indexed listings are the retired v1 skill library, which still lives on the `v1` branch. The table below covers the indexed listings at or above the threshold; Use For cells for the retired skills are grounded in their v1 SKILL.md descriptions.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add mgd34msu/goodvibes-plugin
```

The README's own install path is the Claude Code plugin marketplace:

```bash
claude plugin marketplace add mgd34msu/goodvibes-plugin
claude plugin install goodvibes@goodvibes-market
```

Restart Claude Code to activate the servers. Tool schemas load on demand when Tool Search is active; native dependencies install automatically in the background and live in `~/.claude/.goodvibes/deps/`. If a native dependency is missing, run `/goodvibes:setup` for the foreground repair path.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| error-recovery | 75 | Systematic recovery when execution goes wrong: tool failures, build/test/type errors, tiered escalation, and post-recovery logging. |
| state-management | 71 | Server, client, form, and URL state patterns: TanStack Query, Zustand, React Hook Form, and search params. |
| code-review | 67 | A 10-dimension weighted review rubric covering correctness, security, performance, architecture, and testing. |
| task-orchestration | 65 | Decompose work into parallel subagent tasks using native Workflow/Task tooling and the WRFC template. |
| debugging | 64 | Diagnose failures via error and stack analysis, runtime and network inspection, state and type diagnosis. |
| project-onboarding | 62 | Map an unfamiliar codebase's architecture with the intel server analyzers before making changes. |
| component-architecture | 60 | Design and build UI components: composition, prop typing, render optimization, and compound patterns. |
| accessibility-audit | 60 | WCAG 2.1 AA compliance across semantic HTML, ARIA, keyboard navigation, and color contrast. |
| security-audit | 59 | Security review and hardening: auth, access control, injection prevention, and OWASP mapping. |
| refactoring | 59 | Improve code structure without changing behavior: extract, rename, deduplicate, and simplify. |
| performance-audit | 59 | Speed and bundle optimization: N+1 queries, re-renders, tree-shaking, and Core Web Vitals. |
| goodvibes-memory | 58 | Documents the .goodvibes/memory/ cross-session files (decisions, patterns, failures, preferences). |
| testing-strategy | 57 | Vitest/Jest, React Testing Library, Playwright, and MSW mocking with coverage targets. |
| authentication | 56 | Login and access control: sessions, JWT, OAuth2, RBAC, and security hardening. |
| ai-integration | 56 | AI and LLM features: chat, streaming, RAG, embeddings, tool calling, and provider abstraction. |
| precision-mastery | 55 | Token-efficient file operations, search, and command execution via extract modes and batching. |

The remaining 16 indexed listings range from 3 to 54 installs.

## Why This Matters for Hermes Agents

GoodVibes is a study in what to keep and what to cut. v1 was a 73-tool replacement harness across six MCP engines; a measured review found the platform had absorbed its best ideas, so v2 kept the verified winners, fixed every field defect, and retired the rest. The current plugin is explicitly additive rather than a replacement, which is the right posture for a Hermes tool that must coexist with native capabilities.

The trust-boundary design for the connect server is the part to copy. Credentials are pinned to their registered origins, destinations are allowlisted, writes are per-service opt-in, and "open" mode is a human-only ephemeral toggle that announces itself every session. That is a concrete, testable answer to the question of how an agent should reach authenticated APIs without leaking secrets.

The analytics server prices the running session from transcript actuals and self-reports token cost on every response, which is a useful pattern for Hermes builders who want cost observability without a separate telemetry pipeline.

## Usage

| You say | What happens |
|---|---|
| "How much did this session cost?" | /goodvibes:analytics prices the running session and can write an HTML report. |
| "Map this codebase before I change it" | project-onboarding runs the intel analyzers to outline the architecture. |
| "Split this feature across subagents" | task-orchestration decomposes the work into parallel tasks with the WRFC template. |
| "Review this PR and score it" | code-review applies the 10-dimension rubric and reports defects by severity. |
| "Call this authenticated API from the agent" | service-integration registers the service and runs api_request through the connect boundary. |
| "Check this screen for accessibility issues" | accessibility-audit checks WCAG 2.1 AA across semantics, ARIA, and contrast. |

## Verification

Confirm the in-tree skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mgd34msu/goodvibes-plugin/main/plugins/goodvibes/skills/goodvibes-memory/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mgd34msu/goodvibes-plugin/main/plugins/goodvibes/skills/task-orchestration/SKILL.md | head -12
```

After installing, run `/goodvibes:plugin` to check status and `/goodvibes:analytics` to confirm the analytics server answers.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| error-recovery | Pass | Pass | Warn |
| state-management | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |
| task-orchestration | Warn | Warn | Pass |
| debugging | Fail | Pass | Pass |
| project-onboarding | Pass | Pass | Pass |
| component-architecture | Warn | Pass | Pass |
| accessibility-audit | Pass | Pass | Pass |
| security-audit | Pass | Pass | Fail |
| refactoring | Fail | Pass | Pass |
| performance-audit | Pass | Pass | Pass |
| goodvibes-memory | Pass | Pass | Pass |
| testing-strategy | Pass | Pass | Pass |
| authentication | Pass | Pass | Pass |
| ai-integration | Fail | Pass | Pass |
| precision-mastery | Pass | Pass | Warn |
| service-integration | Pass | Pass | Warn |
| payment-integration | Pass | Pass | Warn |
| api-design | Pass | Pass | Pass |
| review-scoring | Pass | Warn | Pass |

The sample covers 20 of 32 indexed listings, with 48 Pass, 8 Warn, and 4 Fail across 60 verdict cells. The four Fails are three Gen Agent Trust Hub Fails (debugging, refactoring, ai-integration) and one Snyk Fail (security-audit). The plugin runs code locally and reaches authenticated APIs, so review the servers and the trust boundary before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 1,563 combined installs across 32 indexed listings; 6 GitHub stars; MIT license; last pushed 2026-08-23. Counts drift over time.
- The install index outruns the tree: 32 indexed listings versus six SKILL.md directories in the current main branch; the other 26 live on the retired `v1` branch.
- The plugin is a Claude Code plugin; its hooks, slash commands, and marketplace install are Claude Code conventions, though the SKILL.md layer is readable by Hermes.
- Some capabilities need native dependencies installed in the background; anything missing returns a run /goodvibes:setup message instead of failing.
- connect is restricted by default and pins credentials to origins; open mode is a human-only, ephemeral toggle.

## Related

- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [Claude Plugins (Bankr) - Web3 Development Toolkit](/hermes/skills/catalog/claude-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Restart Claude Code after install to activate the servers; schemas load on demand via Tool Search.
- Run /goodvibes:setup if a native dependency is missing; the servers still boot and non-native tools work.
- Keep connect in its default restricted mode; credentials are pinned to their registered origins.
- Use code_read outline and code_grep files mode for token-cheap structure questions.
- Treat the indexed skill library as historical: the six in-tree skills are the current v2 set.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
