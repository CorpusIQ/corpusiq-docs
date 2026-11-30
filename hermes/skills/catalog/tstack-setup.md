---
title: "TStack - Agentic Coding Workflow Skills"
description: "t3dotgg/tstack: 16.3K combined installs. Agentic coding workflow skills for planning, PR filing, PR babysitting and takeover."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tstack-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "developer workflows", "agentic coding", "pull request automation"]
---

# TStack - Setup Guide

**Source:** [t3dotgg/tstack](https://www.skills.sh/t3dotgg/tstack) via skills.sh - 16.3K combined installs across 9 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** [t3dotgg/tstack](https://github.com/t3dotgg/tstack), 4,465 stars, MIT license, branch main, last pushed 2026-11-11, not archived. Skills live in skills/<name>/SKILL.md at the repo root.

**Category:** Developer Workflows - agentic coding loop (planning, PR babysitting, PR filing, takeover)

**Quality Tier:** 🟡 all nine sampled listings pass Gen Agent Trust Hub and Socket, while six warn on Snyk.

tstack is a personal collection of agent skills published under t3dotgg on skills.sh, described by the author as the agent skills they use every day. The nine skills span a full agentic coding loop: multi-model review and planning, filing and babysitting pull requests, and taking over work someone else started.

The skills run in Claude Code and Codex. Some use T3 Code features when they are available and fall back to native tools otherwise. The suite is deliberately composable: full-send drives a change to a merged PR by calling sol-loop, file-pr and babysit-pr, and several skills share leaving-pr-comments for comment formatting.

## Installation

```bash
git clone https://github.com/t3dotgg/tstack
cp -R tstack/skills/* ~/.claude/skills/   # Claude Code
cp -R tstack/skills/* ~/.codex/skills/    # Codex
```

Requirements from the README: an authenticated GitHub CLI (gh), python3 for the babysit-pr pr-wait script, and a harness that can run other models for council and sol-loop (T3 Code uses delegate_task for this).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| council | 2,073 | Multi-model review that loops until models agree |
| babysit-pr | 1,885 | Watching a PR through CI and review bots |
| sol-loop | 1,873 | Reviewing a change with GPT Sol until both agents agree |
| leaving-pr-comments | 1,819 | Formatting comments an agent posts on your behalf |
| modernize | 1,782 | Rebasing an old PR and deciding if it should still exist |
| full-stop | 1,766 | Driving a change to a merge-ready PR, then stopping |
| file-pr | 1,753 | Filing a short PR that leads with the problem |
| full-send | 1,746 | Driving a change to a merged PR end to end |
| takeover | 1,611 | Finishing someone else's PR or branch and keeping their credit |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

tstack is a clean, composable model of an end-to-end agentic coding loop. Rather than one monolithic skill, it splits the loop into small pieces that call each other: full-send composes sol-loop, file-pr and babysit-pr to prove, file, watch and merge a change with no human in the loop. The council and sol-loop skills show a multi-model review pattern, where several models from different providers review the same change and keep looping until they agree. takeover models how to resume someone else's branch or agent thread while preserving their credit, and modernize handles stale PRs by rebasing them and deciding whether they still deserve to exist. For a Hermes agent builder, the suite is a reference for how to decompose a workflow into reusable skills, share helpers such as leaving-pr-comments across them, and keep personal configuration in CLAUDE.md or AGENTS.md instead of inside the skills themselves.

## Usage

| You say | What happens |
|---|---|
| "full send" | Proves, reviews, files, babysits and merges a change to a merged PR with nobody watching |
| "full stop" | Same as full send but stops when the PR is ready for you to merge |
| "council" | Gets review from three models from different providers and loops until they agree |
| "sol loop" | Reviews a change with GPT Sol in a loop until both agents agree |
| "file a PR" | Files a short PR that leads with the problem, not an inventory of changes |
| "take over" | Finishes someone else's PR, branch or agent thread and keeps their credit |
| "babysit" | Watches a PR through CI and review bots and fixes the real findings |

## Verification

After install, confirm the skill directories landed in place:

```bash
ls ~/.claude/skills/
ls ~/.codex/skills/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/t3dotgg/tstack/main/skills/council/SKILL.md
```

The repo is small and human-readable: each skill is a directory under skills/ with a SKILL.md and, for babysit-pr, a scripts/pr-wait helper.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| council | Pass | Pass | Warn |
| babysit-pr | Pass | Pass | Warn |
| sol-loop | Pass | Pass | Pass |
| leaving-pr-comments | Pass | Pass | Pass |
| modernize | Pass | Pass | Warn |
| full-stop | Pass | Pass | Pass |
| file-pr | Pass | Pass | Warn |
| full-send | Pass | Pass | Warn |
| takeover | Pass | Pass | Warn |

Across the nine sampled skills the three scanners returned 21 Pass, 6 Warn and 0 Fail.

## Limitations

- Snapshot data, verified 2026-11-30: 16,308 combined installs across 9 indexed listings; 4,465 GitHub stars; MIT license; last pushed 2026-11-11. Counts drift over time.
- council and sol-loop need subagents on other providers' models. T3 Code handles this with delegate_task; without it you need a harness that can run those models.
- Several skills call others: full-send uses sol-loop, file-pr and babysit-pr; takeover uses modernize, file-pr, babysit-pr and leaving-pr-comments. Install the full set rather than a single skill.
- Install counts are skills.sh metrics and may not reflect actual repository usage.
- Security verdicts are a point-in-time sample of nine skills; re-check before production use.

## Related

- [Agent Toolkit - 44 Skills for Coding Agents Setup](/hermes/skills/catalog/agent-toolkit-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Vercel Workflow SDK Skills - Durable Workflows Setup](/hermes/skills/catalog/vercel-workflow-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install every skill, not just the one you think you need: full-send and takeover pull in sol-loop, file-pr, babysit-pr, modernize and leaving-pr-comments.
- Keep personal settings such as which models sit on your council in CLAUDE.md or AGENTS.md, so you can update the skills without losing configuration.
- Use full-stop instead of full-send when you want to review the final PR yourself before it merges.
- leaving-pr-comments runs automatically and formats comments an agent posts on your behalf.
- These are starting points: edit the skills to fit your workflow rather than using them verbatim.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
