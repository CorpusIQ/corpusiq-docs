---
title: "lwlee2608 Agent Skills - Coding Workflow Suite Setup"
description: "lwlee2608/agent-skills: 4.3K combined installs across 29 listings; reusable agent skills for PRs, review, planning, Linear, handoffs and codebase design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lwlee2608-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "github", "code review", "workflow"]
---

# lwlee2608 Agent Skills - Setup Guide

**Source:** [lwlee2608/agent-skills](https://www.skills.sh/lwlee2608/agent-skills) via skills.sh - 4.3K combined installs across 29 indexed listings; first seen Dec 14, 2026 (evening sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-14, a flat `skills/<name>/SKILL.md` layout plus a few supporting files
**Category:** Coding-agent workflow skills
**Quality Tier:** 🟠 Orange - Snyk flags one sampled skill with Fail and several with Warn, on a low-star repo.

`lwlee2608/agent-skills` is a compact set of reusable skills for skills-compatible agents (Claude Code, OpenCode, and others). It covers the whole coding loop: writing system prompts, planning features, building them, opening and merging PRs, reviewing code, second opinions, Linear issue work, and handoffs between sessions.

The suite is opinionated and process-shaped. plan-feature settles every open decision before building, build-feature drives a worker subagent to open and merge a PR, and review-code reports rated findings without ever editing code. A matching retro skill times each phase of a session and flags slow suites, so the workflow both produces work and audits how it was produced.

## Installation

Install the whole suite with the skills CLI:

```bash
npx skills add lwlee2608/agent-skills
```

Skills live under `skills/<name>/SKILL.md`. The README lists the supported agents as Claude Code, OpenCode, and other agents that follow the skills ecosystem. A few skills are cross-harness: whoami reads the session ID from Claude Code or pi, and second-opinion shells out to a fresh pi or Claude Code session.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ascii-diagram | 277 | Validate and fix the alignment of ASCII or box diagrams written to files. |
| writing-system-prompts | 257 | Apply prompt-engineering and prompt-caching best practices when authoring system prompts. |
| gh-create-pr | 253 | Open a GitHub PR with a short, feature-focused description and no test plan. |
| prefer-make | 252 | Substitute make targets for raw Go commands when a Makefile is present. |
| create-skill | 247 | Guide the creation of a new SKILL.md that meets quality standards. |
| whiteboard-explain | 232 | Explain a technical concept in ASD-STE100 Simplified Technical English with a diagram. |
| trim-comments | 226 | Shorten or remove noisy code comments at normal or aggressive levels. |
| handoff | 216 | Condense the current conversation into a handoff document for another agent. |
| review-code | 214 | Review a diff, PR, or codebase and report rated findings without editing. |
| plan-feature | 200 | Settle decisions and write a sliced markdown plan before building. |
| linear-issues | 196 | Read, create, update, and comment on Linear issues through the Linear MCP server. |
| gh-update-pr | 194 | Update an existing GitHub PR. |
| generate-media | 193 | Generate or edit an image or video through a provider API and report the real cost. |
| codebase-design | 190 | Load shared vocabulary for designing deep modules with a small interface. |
| build-feature | 186 | Build a feature end to end through a worker subagent, PR, review, and merge. |
| explain-outcome | 143 | Explain the outcome of a build or change to the user. |
| review-loop | 141 | Review, fix, and re-review in a loop until nothing worth fixing is left. |
| second-opinion | 120 | Get a read-only second-opinion review from another agent session. |
| merge-pr | 118 | Merge a PR, close linked issues, and delete the branch. |
| whoami | 94 | Show the current session ID so another agent can find or message this one. |
| retro | 93 | Review a session transcript and report how well it ran, phase by phase. |

The remaining 8 indexed listings range from 2 to 76 installs (opencode-review 76, implement-plan-feature 74, polish-ui 51, drafting-messages 51, linear 40, afk 9, writing-markdown-documents 5, msg-cc-session 2).

## Why This Matters for Hermes Agents

This suite is a working example of process-shaped agent skills. Rather than a bag of one-off prompts, it encodes a coherent loop: write the prompt well, plan with decisions settled, build through a subagent with a PR, review with rated findings, and retro the session afterward.

The review-code and second-opinion pair is the notable pattern. review-code delegates to a fresh subagent and can run a parallel second opinion, while second-opinion shells out to a different harness (pi or Claude Code) and relays the review verbatim with edit tools excluded. That is cheap adversarial review, which is exactly what a careful operator wants before merging.

For Hermes builders, prefer-make and writing-system-prompts are directly reusable: the former enforces consistent local and CI behavior for Go repos, and the latter shows how to structure a system prompt for cache reuse by keeping static content first and churning content last.

## Usage

| You say | What happens |
|---|---|
| "Open a PR for this change" | gh-create-pr writes a short feature-focused description and opens the PR. |
| "Review this PR" | review-code reports rated findings with severity and likelihood, without editing. |
| "Get a second opinion on this code" | second-opinion runs a fresh agent session and relays its review. |
| "Plan this feature before we build" | plan-feature settles the open decisions and writes a sliced plan. |
| "Build this feature and open a PR" | build-feature drives a worker subagent through build, review, and merge. |
| "Create a Linear ticket for this" | linear-issues resolves names to IDs and writes the issue through the MCP server. |
| "Hand off this conversation" | handoff writes a redacted summary with suggested skills to /tmp. |

## Verification

Probe the skills before installing. The ascii-diagram skill and the README both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/lwlee2608/agent-skills/main/skills/ascii-diagram/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lwlee2608/agent-skills/main/README.md | head -20
```

Each skill is a self-contained directory under `skills/<name>/` with a SKILL.md, and a few carry extra files such as codebase-design's DEEPENING.md and DESIGN-IT-TWICE.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-14) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ascii-diagram | Pass | Pass | Pass |
| writing-system-prompts | Pass | Pass | Pass |
| gh-create-pr | Pass | Pass | Pass |
| prefer-make | Pass | Pass | Pass |
| create-skill | Pass | Pass | Pass |
| whiteboard-explain | Pass | Pass | Pass |
| trim-comments | Pass | Pass | Pass |
| handoff | Pass | Pass | Pass |
| review-code | Pass | Pass | Warn |
| plan-feature | Pass | Pass | Warn |
| linear-issues | Pass | Pass | Pass |
| gh-update-pr | Pass | Pass | Warn |
| generate-media | Pass | Pass | Warn |
| codebase-design | Pass | Pass | Pass |
| build-feature | Pass | Pass | Warn |
| explain-outcome | Pass | Pass | Pass |
| review-loop | Pass | Pass | Fail |
| second-opinion | Warn | Pass | Pass |
| merge-pr | Pass | Pass | Warn |
| whoami | Pass | Pass | Pass |

The sample covers 20 of 29 indexed listings. review-loop carries the only Snyk Fail, second-opinion the only Gen Agent Trust Hub Warn, and the PR and media skills carry Snyk Warns; the bulk of the suite is all-Pass.

## Limitations

- Snapshot data, verified 2026-12-14: 4,350 combined installs across 29 indexed listings; 2 GitHub stars; MIT; last pushed 2026-12-14. Counts drift over time.
- The repository is low-star and single-author, so the suite has not seen broad independent testing.
- A handful of skills depend on external services: linear-issues on the Linear MCP server, generate-media on OPENROUTER_API_KEY, second-opinion on a pi or Claude Code install.
- review-code, review-loop and second-opinion shell out to subagents or other harnesses, so run them where those binaries are available.
- The indexed install counts are small in absolute terms; every listing sits under 300 installs.

## Related

- [Wkentaro Agent Skills - GitHub and Review Workflow Setup](/hermes/skills/catalog/wkentaro-agent-skills-setup)
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)
- [uinaf Agent Skills - Per-Repository Setup](/hermes/skills/catalog/uinaf-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use review-code first and reserve review-loop for when the user explicitly asks to review and fix in a loop.
- Keep plan-feature and build-feature distinct: plan-feature never implements, and build-feature assumes the plan is already settled.
- prefer-make is Go-specific; skip it in repos that have no Makefile.
- Redact secrets before handing off: handoff removes API keys and passwords by design.
- For a second opinion inside a review, pass `-2o` to review-code rather than invoking second-opinion by hand.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
