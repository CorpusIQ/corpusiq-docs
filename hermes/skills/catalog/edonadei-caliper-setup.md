---
title: "Caliper - Skill Evaluation and Ablation Testing Setup"
description: "edonadei/caliper: 0.4K combined installs across 4 listings; measure what each skill, MCP and rule adds by running your agent with and without them."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/edonadei-caliper-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "skill evaluation", "ablation testing", "evals"]
---

# Caliper - Setup Guide

**Source:** [edonadei/caliper](https://www.skills.sh/edonadei/caliper) via skills.sh - 0.4K combined installs across 4 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 249 stars, MIT license, `main` branch, last pushed 2026-12-14, skills under `skills/<name>/SKILL.md` beside a Rust CLI, 244 files.
**Category:** Skill evaluation / ablation testing
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 8 Pass, 2 Warn, 2 Fail.

edonadei/caliper answers one question: would your agent get it right without the skill? It runs the same tasks with and without a SKILL.md (or MCP server, or rule) and compares success rate, skill activation, tokens and time. The core is a Rust CLI with backends for Claude Code, Codex, Pi, Hermes, Antigravity and OpenCode, and a small set of skills that help you write and improve evals.

The three documented skills are a loop: grill-skill interviews you to decide what a skill's eval should test, evaluate-skill runs and diagnoses that eval, and hillclimb-skill improves the skill against the eval one change at a time. A fourth indexed listing (smoke-harness) has no matching SKILL.md in the current tree.

## Installation

Install the CLI with Homebrew on macOS or Linux:

```bash
brew install edonadei/tap/caliper
```

Other installers (npm, uv, pipx, shell, PowerShell) are listed in the README. To have your agent write and run the evals, install the skills:

```bash
npx skills@latest add edonadei/caliper
```

In Claude Code, give grill-skill the path to your SKILL.md:

```text
/grill-skill ./inbox-triage/SKILL.md
```

Runs use your plan or API credits and can access your configured tools; only run specs and skills you trust.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| evaluate-skill | 202 | Run, read and diagnose a skill's Caliper eval: success rate, whether it fires, and whether it beats the agent without it. |
| grill-skill | 199 | Interview the user to decide what a skill's eval should test, then build and iterate the spec. |
| smoke-harness | 16 | Indexed listing with no matching SKILL.md in the current tree. |
| hillclimb-skill | 12 | Improve a skill against its existing eval without supervision, one change at a time. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

For anyone who maintains skills, this closes the "does the skill actually help?" gap. A spec pins the skill, gives the agent real tasks, and checks both the result (assert) and whether the skill fired (activates); Caliper then reports the delta against the no-skill run. That turns skill authorship from vibes into a measured, reproducible loop, which is exactly what a Hermes agent maintaining its own skill library needs.

The ablation mechanism is the differentiator: pass the skill's name to --ablate to leave it out for one run, and Caliper records activation and token/time cost separately. hillclimb-skill then automates the improvement cycle, keeping a change only when held-out tasks improve too.

## Usage

| You say | What happens |
|---|---|
| "Design an eval for this skill" | grill-skill interviews you, writes the .eval.yaml, and iterates until it ships. |
| "Run my skill's eval" | evaluate-skill runs it and explains success, activation and failures. |
| "Improve my skill against its eval" | hillclimb-skill edits one change a round and keeps only what helps held-out tasks. |
| "Compare with and without this skill" | Caliper runs both and reports the success, token and time delta. |
| "Validate this spec before spending tokens" | caliper validate checks the spec offline without calling a model. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/edonadei/caliper/main/skills/evaluate-skill/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/edonadei/caliper/main/skills/grill-skill/SKILL.md | head -12
```

After installing, confirm the skill directories exist under `skills/` and read each SKILL.md frontmatter `description` to confirm the trigger scenario. Note the smoke-harness listing has no matching SKILL.md in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| evaluate-skill | Fail | Pass | Fail |
| grill-skill | Pass | Pass | Warn |
| smoke-harness | Pass | Pass | Pass |
| hillclimb-skill | Pass | Pass | Warn |

The sample covers all 4 indexed listings. evaluate-skill carries a Gen Agent Trust Hub Fail and a Snyk Fail, and grill-skill and hillclimb-skill each carry a Snyk Warn. The README warns that the agent and scripts run with your permissions and that an attempt is not a security boundary, so review a spec before running it.

## Limitations

- Snapshot data, verified 2026-12-23: 429 combined installs across 4 indexed listings; 249 GitHub stars; MIT license; last pushed 2026-12-14. Counts drift over time.
- The smoke-harness listing carries install counts and a security verdict but has no matching SKILL.md in the current tree; treat it as an index-level entry pending review.
- An attempt is not a security boundary: the agent and any setup/assert scripts run with your permissions, and only specs and skills you trust should be run.
- Runs consume your plan or API credits and can access your configured tools; the default is k=3 attempts per task unless you pass --k 1.
- Caliper sends anonymous command counts to PostHog by default (prompts, outputs, paths and skill names are excluded); opt out with caliper telemetry disable.

## Related

- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [Build Sprint Skills - Full-Stack Agent Suite Setup](/hermes/skills/catalog/growthx-club-build-sprint-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use --k 1 while writing tasks, then re-run with --k 5 or more before trusting a small difference.
- Validate the spec offline with caliper validate before spending any model tokens.
- Pass --no-user-customizations on both runs when comparing agents, so your own skills do not skew activation.
- Keep the judge fixed across runs with the same --judge-model when the eval uses expect:.
- Disable telemetry (caliper telemetry disable) if you do not want anonymous command counts reported.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
