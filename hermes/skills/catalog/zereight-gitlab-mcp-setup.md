---
title: "GitLab MCP Skill - GitLab API Access for Agents"
description: "zereight/gitlab-mcp: 3.8K combined installs across 24 indexed listings; GitLab MCP server (288 tools) plus a bundled workflow-skill suite for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zereight-gitlab-mcp-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "gitlab", "mcp server", "developer workflow"]
---

# GitLab MCP Skill - Setup Guide

**Source:** [zereight/gitlab-mcp](https://www.skills.sh/zereight/gitlab-mcp) via skills.sh - 3.8K combined installs across 24 indexed listings; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [zereight/gitlab-mcp](https://github.com/zereight/gitlab-mcp), 2,141 stars, MIT license, branch main, last pushed 2026-12-08, not archived. The GitLab MCP server is the repo's main artifact; the indexed gitlab-mcp-skill listing is its thin client skill at skills/gitlab-mcp/SKILL.md (with a reference/ subdirectory), and gl-cli is a CLI-only skill at skills/gl-cli/SKILL.md. The repo also ships 22 unrelated workflow skills under .github/skills/<name>/SKILL.md and 28 .github/agents/*.agent.md subagent definitions.

**Category:** GitLab MCP server plus agent workflow skills for GitLab REST/GraphQL API access.

**Quality Tier:** 🟠 Orange. 34 Pass, 0 Warn, 2 Fail across 12 sampled skills; gitlab-mcp-skill carries a Snyk Fail and ccg carries a Gen Agent Trust Hub Fail.

zereight/gitlab-mcp is first and foremost the GitLab MCP server: 291 tools total (288 across toolsets plus execute_graphql, discover_tools, and help) over the GitLab REST/GraphQL API, covering projects, merge requests, issues, pipelines, wikis, releases, tags, and more. It ships as the @zereight/mcp-gitlab npm package and a Homebrew formula, with a lean default of 40 tools (38 core plus discover_tools and help) and on-demand toolset activation to keep schema token budgets low.

The indexed gitlab-mcp-skill listing is the thin client skill for that server: toolset overview, key workflows, and parameter hints. gl-cli covers the same binary used as a standalone GitLab CLI with no MCP registration. The remaining 22 indexed listings are a bundle of unrelated workflow skills shipped under .github/skills/ (skill-stocktake, omg-autopilot, coding-standards, trace, ralph, deep-dive, ccg, ralplan, cancel, ai-slop-cleaner, tdd, status, self-improve, security-scan, deep-interview, plan, review, remember, verify, ultrawork, ultraqa, team), plus 28 .github/agents subagent definitions. Treat the MCP server and the bundled skills as separate concerns.

## Installation

The README documents a Skill + CLI path that is an equal alternative to MCP registration (same workflows, full payloads in a terminal, no MCP schemas):

```bash
npx skills add zereight/gitlab-mcp --skill gitlab-mcp-skill
zereight-mcp-gitlab user whoami
zereight-mcp-gitlab mr list
```

Install the binary first, either with npm:

```bash
npm install -g @zereight/mcp-gitlab
```

or with Homebrew:

```bash
brew tap zereight/gitlab-mcp https://github.com/zereight/gitlab-mcp
brew install zereight/gitlab-mcp/zereight-mcp-gitlab
```

The same binary is also the MCP server; the README provides per-client setup guides (Claude Code, Codex, VS Code, Copilot, Cursor, and JSON clients) and a one-liner for a pinned or latest release via `npx -y @zereight/mcp-gitlab@latest`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gitlab-mcp-skill | 1,511 | GitLab MCP workflow guidance: toolset overview, key workflows, and parameter hints for the 288 REST/GraphQL tools. |
| skill-stocktake | 103 | Audit the skill inventory for quality, coverage, and staleness; produce a health report. |
| omg-autopilot | 103 | Full autonomous execution from idea to working code. |
| coding-standards | 103 | Canonical cross-language coding standards reference shared by reviewer agents. |
| trace | 102 | Evidence-driven tracing with competing hypotheses in parallel (root cause analysis). |
| ralph | 102 | PRD-driven persistence loop until task completion with verification. |
| deep-dive | 102 | Two-stage pipeline: trace (causal investigation) then deep-interview (requirements). |
| ccg | 102 | Claude-Codex-Gemini tri-model orchestration for multi-perspective analysis. |
| ralplan | 102 | Consensus planning with a Planner/Architect/Critic iterative loop. |
| cancel | 102 | Cancel any active OMG mode and clean up state. |
| ai-slop-cleaner | 102 | Clean AI-generated code slop with a regression-safe workflow. |
| tdd | 101 | Test-driven development enforcement (red-green-refactor). |
| status | 101 | Show current OMG mode status, active agents, and progress. |
| self-improve | 101 | Autonomous evolutionary code improvement loop with tournament selection. |
| security-scan | 101 | Rapid security scanning sweep for code changes and dependencies. |
| deep-interview | 101 | Socratic deep interview with mathematical ambiguity gating. |
| plan | 101 | Strategic planning with an optional interview workflow. |
| review | 100 | Code review with spec compliance and quality checks. |
| remember | 100 | Promote reusable project knowledge to the right memory surface. |
| verify | 100 | Verify that a change really works before claiming completion. |
| ultrawork | 100 | Parallel execution engine for high-throughput task completion. |
| ultraqa | 100 | QA cycling workflow: test, verify, fix, repeat until the goal is met. |
| team | 100 | N coordinated agents on a shared task list with a staged pipeline. |

The remaining 1 indexed listing is gl-cli (98 installs), the CLI-only skill for using GitLab from the terminal without registering an MCP server.

## Why This Matters for Hermes Agents

The GitLab MCP server is a complete GitLab surface for an agent: instead of pasting MR URLs and diffs into chat or hunting job logs in the UI, an agent can list changed files, batch diff fetches, pull pipeline job output, and drive issues, wikis, releases, and CI variables through structured tools. Its token discipline is the notable design choice: a lean 40-tool default with session-scoped discover_tools activation avoids the 73k schema-token cost of loading every toolset, which is a lesson any MCP-heavy agent build should copy. The thin client skill (gitlab-mcp-skill) is a worked example of pairing a skill with a server so the agent gets workflow guidance without relying on the full tools list. The bundled workflow skills under .github/skills/ are a separate, generic OMG-style suite (autopilot, TDD, review, multi-agent coordination) that happens to ship in the same repo; they are useful on their own but are not GitLab-specific. For builders, the repo is also a reference for shipping one binary as both an MCP server and a gh-style CLI with permission modes, masking, and an opt-in audit log.

## Usage

| You say | What happens |
|---|---|
| Add the GitLab MCP server to this workspace | You register @zereight/mcp-gitlab with a Personal Access Token and GITLAB_API_URL for your instance. |
| Review merge request 123 | gitlab-mcp-skill guides list_merge_request_changed_files followed by batched get_merge_request_file_diff. |
| Pull the job output for a failing pipeline | The pipelines toolset fetches get_pipeline_job_output with pagination instead of reading logs in the UI. |
| Use GitLab without registering an MCP server | gl-cli walks the zereight-mcp-gitlab CLI: whoami, mr list, and reading MRs, issues, and pipelines in a terminal. |
| Run full autonomous build from idea to code | omg-autopilot (bundled skill) drives autonomous execution to working code. |
| Scan this change for secrets and vulnerabilities | security-scan (bundled skill) runs a focused security sweep before commit. |
| Spawn coordinated agents for a large migration | team (bundled skill) runs N agents on a shared task list with a staged pipeline. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/zereight/gitlab-mcp/main/skills/gitlab-mcp/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/zereight/gitlab-mcp/main/skills/gl-cli/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/zereight/gitlab-mcp
```

The gitlab-mcp SKILL.md, the gl-cli SKILL.md, and the skills.sh source page all resolve (all three paths return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gitlab-mcp-skill | Pass | Pass | Fail |
| skill-stocktake | Pass | Pass | Pass |
| omg-autopilot | Pass | Pass | Pass |
| coding-standards | Pass | Pass | Pass |
| trace | Pass | Pass | Pass |
| ralph | Pass | Pass | Pass |
| deep-dive | Pass | Pass | Pass |
| ccg | Fail | Pass | Pass |
| ralplan | Pass | Pass | Pass |
| cancel | Pass | Pass | Pass |
| ai-slop-cleaner | Pass | Pass | Pass |
| tdd | Pass | Pass | Pass |

2 of the 12 sampled skills carry a Fail: gitlab-mcp-skill (Snyk) and ccg (Gen Agent Trust Hub). Only 12 of 24 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 3,838 combined installs across 24 indexed listings; 2,141 GitHub stars; MIT license; last pushed 2026-12-08. Counts drift over time.
- The MCP server and the bundled workflow skills are unrelated concerns: skill-stocktake through team form a generic OMG/agent-workflow suite, not GitLab-specific tooling.
- Only 12 of 24 listings carry a skills.sh security verdict; the other 12 are unscanned.
- The index names gitlab-mcp-skill and gl-cli, whose directories are skills/gitlab-mcp/ and skills/gl-cli/; both are thin client skills for the same binary, not the server itself.
- The default toolset is 40 tools; do not set GITLAB_TOOLSETS=all (about 73k schema tokens). Activate toolsets per session with discover_tools instead.

## Related

- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)
- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup)
- [Skills for OpenCode - Engineering Workflow Suite Setup](/hermes/skills/catalog/skills-for-open-code-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the Skill + CLI path (`npx skills add zereight/gitlab-mcp --skill gitlab-mcp-skill`) when you only need full payloads in a terminal and want to skip MCP schema overhead.
- Keep the default core toolset and call discover_tools to activate a category for the session; never set GITLAB_TOOLSETS=all.
- Use list_merge_request_changed_files followed by batched get_merge_request_file_diff for the two-step MR review.
- Pass jmespath on any tool call, or set GITLAB_MCP_COMPACT_RESULTS=true, to shrink oversized replies and get a CLI command for the full payload.
- Review the bundled workflow skills separately before adopting them; they are unrelated to the GitLab MCP server.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
