---
title: "Octocode Skills - Code Research Platform Setup"
description: "bgauryy/octocode: 4.3K combined installs across 40 listings; code research platform that finds, understands and proves context across code and GitHub."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bgauryy-octocode-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "code research", "mcp", "github", "developer tools"]
---

# Octocode Skills - Setup Guide

**Source:** [bgauryy/octocode](https://www.skills.sh/bgauryy/octocode) via skills.sh - 4.3K combined installs across 40 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 987 stars, MIT license, `main` branch, last pushed 2026-12-16, skills under `skills/<name>/SKILL.md` (40 indexed listings; the Octocode 20.0.0 release removed 5 of them); 6,242 files.
**Category:** Code research / MCP tooling
**Quality Tier:** 🟠 Orange. 20 of 40 sampled skills, 3 scanners each: 41 Pass, 13 Warn, 6 Fail.

Octocode is a code research platform for AI agents from bgauryy. One npm package, `octocode-mcp`, is both the MCP server and the CLI, exposing 17 tools across local code, GitHub code, package lookups, dependency graphs, security advisories and semantic classification. The skills layer turns those tools into reusable workflows: from code research and PR review to brainstorming, RFC generation and multi-agent orchestration.

The suite is active and sizeable: 987 GitHub stars, MIT license, last pushed 2026-12-16. Five indexed listings (prompt-optimizer, graph-eval, chrome-devtools, subagent, mannequin) still carry install counts and security verdicts but were removed from the tree in the 20.0.0 release, so their skill files now live only at the prior commit.

## Installation

Install the MCP server and CLI from one npm package (requires Node.js 24.15 or later):

```bash
npx -y octocode-mcp install --enable-local true
npx -y octocode-mcp auth login
```

The install command lets you name a client, as in `npx -y octocode-mcp install --ide cursor --enable-local true`. Without `--enable-local true` the server lists only the GitHub and package tools; `--preset full` enables every tool. After signing in, restart the client.

To install a bundled skill into a Codex project, run from its root:

```bash
npx -y octocode-mcp skill install octocode-research --platform codex --project-dir .
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| octocode-research | 525 | Find how code works and why it changed: trace callers, history and cited lines across local, GitHub and package sources. |
| octocode-roast | 316 | Harshly critique code or a design: rank verified defects by impact, then give a pointed critique, repair and proving check. |
| octocode-brainstorming | 247 | Brainstorm ideas, alternatives or challenges with web and GitHub evidence, refuting each option against sources. |
| octocode-rfc-generator | 243 | Write, revise or review an RFC, design proposal or migration plan, tracing each decision to tasks and rollout. |
| octocode-skills | 239 | Find, create, audit, improve, install or sync Agent Skills (SKILL.md) with trigger and instruction checks. |
| octocode-documentation | 238 | Write, shorten or review READMEs, guides, runbooks and docstrings, verifying claims, commands and links. |
| octocode-scraping | 233 | Extract text, prices, tables or links from public pages into a saved, searchable, citable corpus. |
| octocode-prompt-optimizer | 206 | Make an agent prompt, tool schema, policy or handoff clearer, safer, cheaper and measurable against behavior. |
| octocode-graph-eval | 124 | Run a measurable keep/discard loop with KPIs, baselines, held-out checks and eval suites. |
| octocode-chrome-devtools | 124 | Pull live Chrome DevTools/CDP evidence: network failures, console errors, performance, screenshots and cookies. |
| octocode-subagent | 122 | Spawn workers or offload work: subagents, A2A peers, sealed packets, challenge techniques and local one-shots. |
| octocode-mannequin | 122 | Pose, animate or explain a 3D human manikin with anatomical joints and a Three.js viewer. |
| octocode-pr-review | 113 | Review a GitHub pull request: check the diff and affected consumers, then give a merge verdict with evidence. |
| octocode-engineer | 113 | Choose how to implement or restructure code, weighing APIs, data structures and failure paths. |
| octocode-clean-agentic-code | 113 | Remove dead code, duplicate helpers and debug leftovers, verifying behavior survives each removal. |
| octocode-agentic | 113 | Design or audit an AI agent or harness, tracing what the model receives and decides, then measuring with evals. |

The remaining 24 indexed listings range from 1 to 112 installs.

## Why This Matters for Hermes Agents

Code questions are the highest-volume work an engineering agent gets, and most of them fail on the same problem: the answer is asserted but not shown. Octocode exists to close that gap, giving the agent tools that return the cited line, the caller, the commit and the advisory, not a paraphrase.

The skills make that tool surface agent-native. Each SKILL.md encodes a decision procedure: pick the right source first, then trace behavior, callers and history before answering. A research skill that refuses to guess is worth more to a builder than a faster model call, because downstream actions depend on the answer being right.

The roster also covers the full lifecycle around code: brainstorm and RFC before building, PR review and roast after, plus orchestration and messaging skills for coordinating multiple agents on one task.

## Usage

| You say | What happens |
|---|---|
| "Who calls this function?" | Finds the declaration, feeds it to symbol search, then reads a returned call site. |
| "What could break if we change this module?" | Builds a dependency snapshot and queries importers and impact before you test. |
| "Which change introduced this behavior in our dependency?" | Resolves the locked version, browses the release ref and follows history to the patch. |
| "Does this advisory affect the version we ship?" | Looks up the advisory and checks the affected range against the lockfile. |
| "Review this PR" | Checks the diff and affected consumers, then returns a merge verdict with evidence. |
| "Brainstorm alternatives to this proposal" | Generates options and refutes each with verified web or GitHub sources. |

## Verification

Confirm the research skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bgauryy/octocode/main/skills/octocode-research/SKILL.md | head -12
```

The five listings removed in the 20.0.0 release (prompt-optimizer, graph-eval, chrome-devtools, subagent, mannequin) still resolve at the prior commit, for example:

```bash
curl -fsSL https://raw.githubusercontent.com/bgauryy/octocode/8c46759acf45/skills/octocode-prompt-optimizer/SKILL.md | head -12
```

After install, run `npx -y octocode-mcp auth status` to confirm the GitHub account in use, then ask "Use Octocode to read the first line of README.md" in a project with a README.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| octocode-research | Pass | Pass | Warn |
| octocode-roast | Pass | Pass | Fail |
| octocode-brainstorming | Pass | Pass | Fail |
| octocode-rfc-generator | Pass | Pass | Warn |
| octocode-skills | Pass | Pass | Fail |
| octocode-documentation | Pass | Pass | Warn |
| octocode-scraping | Pass | Pass | Fail |
| octocode-prompt-optimizer | Pass | Pass | Pass |
| octocode-graph-eval | Pass | Pass | Warn |
| octocode-chrome-devtools | Pass | Fail | Warn |
| octocode-subagent | Pass | Pass | Warn |
| octocode-mannequin | Pass | Pass | Warn |
| octocode-pr-review | Pass | Pass | Warn |
| octocode-engineer | Pass | Pass | Pass |
| octocode-clean-agentic-code | Pass | Pass | Fail |
| octocode-agentic | Pass | Pass | Warn |
| octocode-workflows | Pass | Pass | Warn |
| octocode-test-plan | Pass | Pass | Warn |
| octocode-orchestrator | Pass | Pass | Warn |
| octocode-messages-proxy | Pass | Pass | Warn |

The sample covers 20 of 40 indexed listings. Every sampled skill passes the Gen Agent Trust Hub, one carries a Socket Fail (chrome-devtools) and five carry Snyk Fails. The package runs local and remote tooling, so review the scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 4,319 combined installs across 40 indexed listings; 987 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- The install index outruns the tree: prompt-optimizer, graph-eval, chrome-devtools, subagent and mannequin carry install counts and verdicts but have no matching directories on the current `main` branch; their SKILL.md files live at the prior commit (8c46759acf45).
- The server requires Node.js 24.15 or later, and the local tools only appear after `--enable-local true` or the `full` preset.
- Classification and fresh evaluations can incur provider charges; GitHub code search and private repos need an auth token.
- The skill names use the `octocode-` prefix, so collisions with other code-research skills are unlikely but possible in a crowded skills directory.

## Related

- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [Canva Skills - Design Workflows for Agents](/hermes/skills/catalog/canva-sdks-skills-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set `--preset full` once rather than toggling individual tools; it enables every tool set in one flag.
- Run `ghCloneRepo` once for repeated searches over a remote repo, then point local tools at the returned path.
- Use `npx -y octocode-mcp schema localFetch --view variants` to see a tool's inputs and examples before calling it.
- For paged results, follow the returned `next` continuation to reach the remaining evidence.
- Treat the five removed listings as historical: if you need them, pin the 20.0.0 parent commit rather than expecting them on `main`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
