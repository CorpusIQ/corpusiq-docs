---
title: "fstack Skills - Simple Coding Workflow Setup"
description: "flaviocopes/fstack: 1.3K combined installs across 13 listings; a 13-skill stack of single-purpose coding workflow skills from idea to push."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/flaviocopes-fstack-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "coding workflow", "planning", "simplification"]
---

# fstack Skills - Setup Guide

**Source:** [flaviocopes/fstack](https://www.skills.sh/flaviocopes/fstack) via skills.sh - 1.3K combined installs across 13 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 39 stars, MIT license, `main` branch, last pushed 2026-07-17, 13 skills under `skills/<name>/SKILL.md`, 15 files.
**Category:** Coding workflow: task clarification, planning, building, review, simplification and commit
**Quality Tier:** 🟢 Green. 13 of 13 sampled skills, 3 scanners each: 39 Pass, 0 Warn, 0 Fail.

flaviocopes/fstack is 13 single-purpose skills that ask one question: can this be less. The stack runs in small steps and checks in with you, so the human approves and the agent executes, with no long autonomous runs. One skill, /fstack-simplify, exists only to remove things.

The core loop is nail (clarify), plan, build, check, push, with roast and interview before the loop and simplify, design, document, counselors and learn sprinkled in as needed. /fstack is the front door that routes a request to the right skill.

## Installation

```bash
npx skills@latest add flaviocopes/fstack
```

That's it; no dependencies, no build step, no config. Invoke a skill directly with a slash command such as /fstack-roast, or ask /fstack to pick one.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fstack-simplify | 102 | Audit for unnecessary complexity and propose deletions only, from one file to the whole codebase. |
| fstack | 101 | The front door: invoke /fstack alone to list every skill, or with a task to route it to the right one. |
| fstack-roast | 101 | Stress-test a product idea before any code, ending with a verdict and the smallest version worth building. |
| fstack-document | 99 | Write project documentation into docs/, from an ELI5 overview to deeper explanations, and refresh stale docs. |
| fstack-counselors | 99 | Ask the three most capable models the same question independently and synthesize one verdict plus each opinion. |
| fstack-plan | 98 | Write a short one-page plan the user approves before building, with a mandatory what-we-are-not-doing section. |
| fstack-nail | 97 | Nail down an unclear task before work starts: ask questions, confirm a 3-line summary, then stop. |
| fstack-learn | 97 | Capture one lesson from recent work into LEARNED.md in three lines so future sessions start smarter. |
| fstack-interview | 97 | Interview the user about the product and record the answers in AGENTS.md. |
| fstack-design | 97 | Fix AI-generated design so it matches the project's existing styles instead of generic slop. |
| fstack-check | 97 | Review finished work with three questions: does it work, does it match the plan, is it simple. |
| fstack-push | 96 | Commit the current task's changes and push to the remote; nothing else, no tests, no deploy. |
| fstack-build | 96 | Execute the approved plan one small step at a time, pausing at real choices. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Skill collections keep growing until they are too big to hold in your head, so nobody uses them. fstack counters that with plain names and one job per skill, which keeps an agent's routing predictable and its output simple. The human-drives rule matters for builders: skills pause at decision points and ask instead of running long autonomous tasks. A dedicated simplify skill is rare and valuable, since it proposes deletions only, the one move most stacks never make. Because every skill is plain markdown with no hardcoded tool names, the suite is agent-agnostic.

## Usage

| You say | What happens |
|---|---|
| "Can this codebase be smaller?" | Loads fstack-simplify and proposes deletions only, ranked, nothing applied without approval. |
| "Write a plan for my feature" | Loads fstack-plan and writes a one-page plan with a what-we-are-not-doing section. |
| "Nail down what I actually want" | Loads fstack-nail, asks questions, and confirms a 3-line summary before any work. |
| "Build the approved plan" | Loads fstack-build and implements it one small step at a time, pausing at real choices. |
| "Give me a second opinion on this architecture" | Loads fstack-counselors and runs three independent model answers into one verdict. |
| "This new screen looks like AI slop" | Loads fstack-design and aligns the UI with the project's existing styles. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/flaviocopes/fstack/main/skills/fstack/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/flaviocopes/fstack/main/skills/fstack-simplify/SKILL.md | head -12
```

Both return the frontmatter and the skill's trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fstack-simplify | Pass | Pass | Pass |
| fstack | Pass | Pass | Pass |
| fstack-roast | Pass | Pass | Pass |
| fstack-document | Pass | Pass | Pass |
| fstack-counselors | Pass | Pass | Pass |
| fstack-plan | Pass | Pass | Pass |
| fstack-nail | Pass | Pass | Pass |
| fstack-learn | Pass | Pass | Pass |
| fstack-interview | Pass | Pass | Pass |
| fstack-design | Pass | Pass | Pass |
| fstack-check | Pass | Pass | Pass |
| fstack-push | Pass | Pass | Pass |
| fstack-build | Pass | Pass | Pass |

The sample covers all 13 indexed listings, with 39 Pass, 0 Warn and 0 Fail across the three scanners. Every skill cleared all three scanners; the suite is plain markdown with no dependencies and no install script.

## Limitations

- Snapshot data, verified 2026-12-28: 1,277 combined installs across 13 indexed listings; 39 GitHub stars; MIT; last pushed 2026-07-17. Counts drift over time.
- fstack is a coding workflow stack, not a feature library; it assumes a repo and a human approving each step.
- The skills pause at decision points, so they are not built for long unattended runs.
- fstack-counselors needs an environment that can run three independent model sessions; it will say so and answer directly if it cannot.

## Related

- [Simplify Code - Skill Setup Guide](/hermes/skills/catalog/simplify-code-setup)
- [cc-foundry - Claude Code Discipline Skills Setup](/hermes/skills/catalog/xobotyi-cc-foundry-setup)
- [Code Virtuoso - Skills, Agents and Playbooks for Coding](/hermes/skills/catalog/krzysztofsurdy-code-virtuoso-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the result, not the skill name; /fstack routes the request to the right skill.
- Turn on plan mode first for non-trivial tasks; the stack's whole design is approve-then-execute.
- Use fstack-simplify before adding anything; the stack prefers deletion.
- Keep skills short: every fstack skill fits in roughly 150 lines by design.
- Run fstack-learn after surprising work so the next session starts smarter.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
