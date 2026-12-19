---
title: "Vercel Open Agents - Cloud Agent Skills Setup Guide"
description: "vercel-labs/open-agents: 6.2K combined installs across 13 listings; cloud agent skills for frontend design, code review and web animation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vercel-labs-open-agents-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "frontend design", "code review", "web animation", "cloud agents"]
---

# Vercel Open Agents - Setup Guide

**Source:** [vercel-labs/open-agents](https://www.skills.sh/vercel-labs/open-agents) via skills.sh - 6.2K combined installs across 13 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 5,940 stars, MIT license, `main` branch, last pushed 2026-12-02, 11 skill directories under `.agents/skills/<name>/SKILL.md` plus references, rules and templates (131 files).
**Category:** Cloud agents / frontend design and code review
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 35 Pass, 4 Warn, 0 Fail.

Open Agents is Vercel's open source template for running background coding agents in the cloud. The repository now points new builders to eve, Vercel's framework for durable long-running agents, while its skill layer under `.agents/skills/` remains indexed on skills.sh.

The suite centers on frontend craft: web-animation-design, frontend-design, emil-design-eng, plan-mode and baseline-ui cover design, motion and planning; code-review handles PR review. Vercel-specific skills cover the AI SDK, Chat SDK, Workflow DevKit and React performance rules, and agent-browser automates browser work. Two indexed listings, deploy-open-harness and remove-demo-limits, live only in the legacy tree at commit cf865e94.

## Installation

The repo README carries no `npx skills` line; it now points new builders to eve (`npx eve@latest init my-agent`). The skills.sh listing command is:

```bash
npx skills add vercel-labs/open-agents
```

The skill layer also drops into an agent skills directory (`.agents/skills/<name>/SKILL.md`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web-animation-design | 1,428 | Design and implement web animations that feel natural and purposeful, from easing and springs to transitions and accessibility for motion. |
| frontend-design | 1,094 | Create distinctive, production-grade frontend interfaces with high design quality that avoid generic AI aesthetics. |
| code-review | 962 | Review PRs, diffs, commits and code changes with actionable feedback. |
| emil-design-eng | 440 | Emil Kowalski's philosophy on UI polish, component design, animation decisions and the invisible details that make software feel great. |
| plan-mode | 421 | Holistic, system-aware planning before implementing non-trivial tasks. |
| agent-browser | 347 | Automate browser interactions for web testing, form filling, screenshots and data extraction. |
| baseline-ui | 281 | Validate animation durations, typography scale, component accessibility and Tailwind layout anti-patterns. |
| ai-sdk | 224 | Answer questions about the AI SDK and help build AI-powered features, agents and chatbots. |
| workflow | 222 | Create durable, resumable workflows with Vercel's Workflow DevKit. |
| vercel-react-best-practices | 222 | React and Next.js performance optimization guidelines from Vercel Engineering. |
| deploy-open-harness | 183 | Guide a self-hosted deploy of Open Harness on Vercel, including credentials and first-run setup (legacy tree only). |
| chat-sdk | 174 | Build multi-platform chat bots with Chat SDK across Slack, Teams, Discord, Telegram and more. |
| remove-demo-limits | 173 | Remove Open Harness hosted demo restrictions from a fork (legacy tree only). |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Frontend quality is where most generated code fails first, and two of the three most-installed skills here exist specifically to fix that: frontend-design pushes past generic AI aesthetics and emil-design-eng encodes a concrete philosophy of UI polish. web-animation-design carries the motion side, with triggers for easing, springs, will-change and prefers-reduced-motion that map directly onto animation review.

plan-mode is worth copying for any builder whose agent rushes into edits: it forces holistic, system-aware planning before non-trivial work, exactly the gate that prevents multi-file changes from going sideways. code-review gives a repeatable review loop for PRs and diffs. For Vercel users, ai-sdk, chat-sdk, workflow and vercel-react-best-practices encode platform-specific guidance that is otherwise spread across docs.

The two legacy skills are a caution about drift: an install index can outrun the repo tree when a project pivots, so treat deploy-open-harness and remove-demo-limits as historical rather than current.

## Usage

| You say | What happens |
|---|---|
| "Review this PR" | Loads code-review and returns actionable feedback on the diff. |
| "Build a landing page that doesn't look AI-generated" | Loads frontend-design and produces a distinctive, polished interface. |
| "Make this dropdown animation feel smooth" | Loads web-animation-design and picks easing, duration and motion-accessibility guidance. |
| "Plan the architecture before we write code" | Loads plan-mode and proposes an approach before editing. |
| "Fill this form and screenshot the result" | Loads agent-browser and automates the navigation, fill and capture. |
| "Add a Slack bot to our app" | Loads chat-sdk and scaffolds mentions, commands and webhooks. |
| "Optimize this React component" | Loads vercel-react-best-practices and applies the performance rules. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vercel-labs/open-agents/main/.agents/skills/web-animation-design/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/vercel-labs/open-agents/main/.agents/skills/frontend-design/SKILL.md | head -12
```

deploy-open-harness and remove-demo-limits are not on `main`; they live only at the legacy commit cf865e94 in the same `.agents/skills/` path.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web-animation-design | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| emil-design-eng | Pass | Pass | Pass |
| plan-mode | Pass | Pass | Pass |
| agent-browser | Pass | Pass | Warn |
| baseline-ui | Pass | Pass | Pass |
| ai-sdk | Pass | Pass | Warn |
| workflow | Pass | Pass | Pass |
| vercel-react-best-practices | Pass | Pass | Pass |
| deploy-open-harness | Pass | Pass | Pass |
| chat-sdk | Pass | Pass | Warn |
| remove-demo-limits | Pass | Pass | Pass |

The sample covers 13 of 13 indexed listings. Every listing carries a Pass on the Gen Agent Trust Hub and Socket; code-review, agent-browser, ai-sdk and chat-sdk carry a Warn on Snyk and the rest Pass. No listing carries a Fail.

## Limitations

- Snapshot data, verified 2026-12-18: 6,171 combined installs across 13 indexed listings; 5,940 GitHub stars; MIT license; last pushed 2026-12-02. Counts drift over time.
- The repo has migrated to eve, so the README no longer documents the skill layer, and two listings (deploy-open-harness, remove-demo-limits) exist only in the legacy tree at commit cf865e94.
- The install index outruns the tree: 13 indexed listings versus 11 in-tree skill directories on `main`.
- Some skills assume a Vercel or Open Harness context (ai-sdk, chat-sdk, workflow, deploy-open-harness) and read naturally only inside that stack.
- The skill frontmatter uses Claude Code conventions such as `allowed-tools`, which other SKILL.md-capable agents may not honor.

## Related

- [Vercel Agent Eval - Frontend Design and React Skills](/hermes/skills/catalog/vercel-agent-eval-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Agents Best Practices - Harness Design Skill Setup](/hermes/skills/catalog/denissergeevitch-agents-best-practices-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load frontend-design or emil-design-eng before styling anything user-facing so the output does not fall into generic AI aesthetics.
- Prefer plan-mode for any multi-file or architectural change so the agent proposes an approach before editing.
- Treat deploy-open-harness and remove-demo-limits as historical; the repo now points to eve for new work.
- Keep the four Snyk-Warn skills (code-review, agent-browser, ai-sdk, chat-sdk) under review before trusting them in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
