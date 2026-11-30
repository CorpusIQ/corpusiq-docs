---
title: "Kamui Skills - Review and Publish Loop Suite"
description: "kamui/skills: 3.2K combined installs. Code review and publish-loop skills for coding agents, plus medical specialist research and UI design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kamui-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "developer workflows"]
---

# Kamui Skills - Setup Guide

**Source:** [kamui/skills](https://www.skills.sh/kamui/skills) via skills.sh - 3.2K combined installs across 10 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** [kamui/skills](https://github.com/kamui/skills) - 0 stars, no license, branch main, last pushed 2026-11-14, not archived. Skills live under skills/ in the repository root, one subdirectory per skill, each holding a SKILL.md.

**Category:** Developer Workflows - autonomous code review, resolve-review, and the implement-and-publish loop.

**Quality Tier:** 🟠 Orange - finish-it and review-code-publish fail Gen Agent Trust Hub and design-loop fails Snyk, while several other listings warn on Snyk or Socket.

kamui/skills is a set of custom agent skills for coding projects and medical-provider research, published under the open SKILL.md format. The center of the suite is a review and publish loop: implement-publish opens a pull request, review-code-publish posts a forge-native review, resolve-review works the feedback, and review-code supplies the shared review core. finish-it orchestrates that loop unattended, one fresh subagent per step, resuming from wherever the pull request already stands.

The naming is systematic: skill names start with the verb for what they do and end in -publish when they write to the forge, which leaves /code-review to the harness. Around the loop sit review-bot for publishing reviews as a GitHub App, find-medical-specialist for Zocdoc-based provider research, unslop-revise for cleaning AI-slop out of text, and design-loop for iterating a site's UI until a council of blind judge agents scores it at or above 8.0. Install counts concentrate on the review loop: find-medical-specialist leads at 456, the review-loop skills hold between 447 and 451, and audit-code-publish, unslop-revise, and design-loop trail at 20 and below.

## Installation

Install all skills with the skills CLI:

```bash
npx skills@latest add kamui/skills
```

To install selected skills:

```bash
npx skills@latest add kamui/skills --skill review-code-publish --skill review-code
npx skills@latest add kamui/skills --skill resolve-review
npx skills@latest add kamui/skills --skill implement-publish --skill review-code
npx skills@latest add kamui/skills --skill finish-it --skill implement-publish --skill review-code-publish --skill resolve-review --skill review-code
npx skills@latest add kamui/skills --skill review-bot
npx skills@latest add kamui/skills --skill find-medical-specialist
npx skills@latest add kamui/skills --skill unslop-revise && npx skills@latest add michael-denyer/pstack-claude --skill unslop
npx skills@latest add kamui/skills --skill design-loop
```

The installer asks which supported agents and installation scope to use; to target Codex, Claude Code, Pi, and OpenCode explicitly:

```bash
npx skills@latest add kamui/skills -a codex -a claude-code -a pi -a opencode
```

To keep global skills in sync across machines, install the per-user timer once, then sync on demand:

```bash
scripts/install-sync-timer
scripts/sync-global-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| find-medical-specialist | 456 | Find and compare medical specialists via Zocdoc and local hospital reviews |
| review-bot | 451 | Mint GitHub App tokens and resolve the reviewing identity for publishing |
| review-code | 449 | Review a working tree, branch, range, or pull request without writing to the forge |
| finish-it | 449 | Drive a spec or issue through implement, review, and resolve rounds to a reviewed PR |
| resolve-review | 448 | Address pull-request review feedback and reply to every item |
| implement-publish | 448 | Implement work from a spec or issue and open a pull request |
| review-code-publish | 447 | Post one forge-native review of an existing pull request |
| audit-code-publish | 20 | Audit code and publish the result to the forge |
| unslop-revise | 17 | Run unslop on text and fix wrong, ambiguous, or unsupported statements |
| design-loop | 15 | Improve a site's UI/UX until a council of blind judge agents each score it at 8.0 or above |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The review loop is the real lesson here. implement-publish opens a pull request only after a fresh-context subagent reviews the local base-to-head range and returns Approved; review-code-publish posts one forge-native review with every verified finding; resolve-review works each comment to a visible disposition and a summary re-review ask; and finish-it drives the whole sequence in fresh subagents, resuming from wherever the pull request already stands. The hand-off contract - findings, questions, and observations on separate channels, a hidden workflow= trailer, and a duplicate-review shortcut keyed to the reviewed head - keeps repeated rounds cheap and readable. For builders, the cleanest takeaway is the naming discipline: every -publish skill writes to the forge, and read-only review stays in review-code, so an agent can reason about side effects from the skill name alone. finish-it's model-invocation guard, active only on the explicit phrase "Finish it", is a practical pattern for skills that chain many writes. The smaller skills round the suite out: find-medical-specialist shows a structured, schema-driven research workflow, and design-loop shows a graded, blind-judge evaluation loop for UI work.

## Usage

| You say | What happens |
|---|---|
| "Finish it" | finish-it runs implement-publish, one review, and resolve rounds in fresh subagents until the pull request is reviewed and clean. |
| "Review this pull request and post it" | review-code-publish runs review-code in one-shot mode and posts a forge-native review with every verified finding. |
| "Review this branch but don't post anything" | review-code reviews the range and reports findings, questions, and observations without writing to the forge. |
| "Implement this issue and open a PR" | implement-publish implements the work, has a fresh subagent review it, and opens the pull request only on Approved. |
| "Work through the review comments on my PR" | resolve-review addresses every thread, replies with a disposition, and closes with a re-review ask. |
| "Find me a cardiologist who takes my insurance" | find-medical-specialist searches Zocdoc and local hospital systems and maintains a ranked CSV. |
| "Clean the AI-slop out of this text" | unslop-revise runs unslop, then fixes wrong, ambiguous, or unsupported statements and returns the revised text. |

## Verification

Skills live under skills/<name>/ in the repository root on branch main. Fetch a skill body directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/kamui/skills/main/skills/review-code/SKILL.md | head -40
```

The review core keeps its admission rubric and output contract alongside the skill:

```bash
curl -sL https://raw.githubusercontent.com/kamui/skills/main/skills/review-code/references/rubric.md | head -40
```

find-medical-specialist documents its 42-column ranked-CSV schema in references/csv-schema.md, and review-bot walks GitHub App setup through references/setup.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| find-medical-specialist | Pass | Pass | Warn |
| review-bot | Pass | Pass | Pass |
| review-code | Pass | Pass | Warn |
| finish-it | Fail | Warn | Warn |
| resolve-review | Pass | Pass | Warn |
| implement-publish | Warn | Pass | Warn |
| review-code-publish | Fail | Pass | Warn |
| audit-code-publish | Pass | Pass | Warn |
| unslop-revise | Pass | Pass | Pass |
| design-loop | Pass | Pass | Fail |

Three of the ten sampled listings fail a scanner: finish-it and review-code-publish fail Gen Agent Trust Hub and design-loop fails Snyk. review-bot and unslop-revise pass all three, and the remaining five warn on Snyk or Socket.

## Limitations

- Snapshot data, verified 2026-11-30: 3,200 combined installs across 10 indexed listings; 0 GitHub stars; no license; last pushed 2026-11-14. Counts drift over time.
- Three listings fail a scanner in the sampled verdicts; re-check each skill's security pages on skills.sh before production use.
- audit-code-publish carries no skill description in the repository README, so its forge behavior follows the documented -publish naming convention rather than a stated workflow.
- The review loop needs python3 3.9+ (standard library only) and git; review-bot needs openssl instead, and native Windows is unsupported.
- finish-it activates only on the explicit phrase "Finish it", and unslop-revise requires the separate unslop skill, stopping with missing-dependency when it is absent.
- Install counts concentrate on the review loop; audit-code-publish, unslop-revise, and design-loop sit at 20 installs or fewer.

## Related

- [Agent Toolkit - 44 Skills for Coding Agents Setup](/hermes/skills/catalog/agent-toolkit-setup)
- [Unslop UI - De-AI Text Revision Setup](/hermes/skills/catalog/unslop-ui-setup)
- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the review-loop skills you need with --skill flags; pulling all ten includes the three long-tail skills you may never invoke.
- Use review-code for read-only checks and reach for review-code-publish only when you want the review posted to the pull request.
- Run scripts/install-sync-timer once per machine so global skills track the repository main branch every 15 minutes.
- Install unslop from michael-denyer/pstack-claude before relying on unslop-revise; it stops with missing-dependency without it.
- To publish reviews as a GitHub App, walk through skills/review-bot/references/setup.md and keep the app key only at ~/.config/review-bot/<client id>.pem.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
