---
title: "Claude Product Management Skills - Setup Guide"
description: "pratikshadake/claude-product-management-skills: 1.2K combined installs across 15 indexed listings; Claude Code product management skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pratikshadake-claude-product-management-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "product management", "claude code"]
---

# Claude Product Management Skills - Setup Guide

**Source:** [pratikshadake/claude-product-management-skills](https://www.skills.sh/pratikshadake/claude-product-management-skills) via skills.sh - 1.2K combined installs across 15 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 37 stars, MIT license, `main` branch, last pushed 2026-02-19. Skills live under `skills/<name>/SKILL.md` with a worked example in `references/example.md`, following the agent skills open standard.

**Category:** Product management skills (discovery, prioritization, validation, launch)

**Quality Tier:** 🟢 Green. 15 of 15 sampled skills, 3 scanners each: 45 Pass, 0 Warn, 0 Fail.

pratikshadake/claude-product-management-skills is a collection of production-grade Claude Code skills for real product management work, built for solo founders, startup product managers, and builders who want better decisions rather than just better docs. The README frames the difference directly: most AI PM tooling helps you write PRDs faster, while this project helps you decide what is worth building at all. Install once with npx add-skill, then ask normal product questions and let Claude apply the right skill.

The skills.sh index lists 15 skills spanning four areas: problem discovery, prioritization and strategy, validation and learning, and delivery and launch. The most-installed skill is prd-critic (97 installs), followed by problem-clarity (82) and launch-readiness (81); the tail reaches down to post-launch-learning at 73. Each skill is a SKILL.md with YAML frontmatter in its own skills/ directory with worked examples in references/, compatible with Claude Code, Cursor, Cline, and 35+ other AI agents.

## Installation

```bash
npx add-skill pratikshadake/claude-product-management-skills
```

The add-skill tool installs every skill in the repo into your agent's skills directory, following the agent skills open standard. You can also invoke a skill explicitly by name, for example "Use the Problem Clarity Engine on this idea".

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prd-critic | 97 | Evaluates PRD quality for clarity, testability, and build-readiness across problem clarity, scope, acceptance criteria, edge cases, and metrics. |
| problem-clarity | 82 | Evaluates whether a proposed idea addresses a genuine user problem worth solving. |
| launch-readiness | 81 | Audits whether a feature or product is truly ready to launch with a structured checklist and Ready / At Risk / Not Ready status. |
| assumption-mapper | 81 | Ranks hidden assumptions across desirability, feasibility, and viability to surface the highest-risk assumption to test first. |
| experiment-design | 79 | Designs fast validation experiments with hypothesis, method, success metric, and Ship / Iterate / Kill decision rules. |
| roadmap-reality-checker | 79 | Detects unrealistic planning and hidden delivery risks like overcommitment, missing dependencies, and resource mismatches. |
| tradeoff-articulator | 79 | Explains gains, losses, and reasoning behind a product decision. |
| value-vs-effort | 78 | Prioritizes features with structured scoring across user impact, revenue potential, alignment, confidence, and effort. |
| jtbd-extractor | 78 | Translates feature ideas into Jobs-to-Be-Done format with functional and emotional jobs, success criteria, and switching triggers. |
| retention-drop-diagnoser | 77 | Identifies root causes behind declining user retention with likely causes, supporting evidence, and fix experiments. |
| outcome-definition | 76 | Shifts thinking from feature delivery to measurable user or business outcomes. |
| feature-adoption-analyzer | 76 | Analyzes why a shipped feature is or is not being used across adoption metrics, barriers, and feedback signals. |

The remaining 3 indexed listings range from 73 to 75 installs.

## Why This Matters for Hermes Agents

The value here is the decision framing, not document generation. Most AI PM tooling optimizes for writing PRDs faster; this suite is built around deciding what is worth building at all, which is the harder problem for a solo founder or a small product team. A Hermes agent can use these skills to pressure-test an idea before any code is written: problem-clarity checks whether the problem is real, assumption-mapper ranks the assumptions behind it, and experiment-design turns the riskiest one into a cheap test.

The skills are also opinionated in a useful way. launch-readiness produces a Ready / At Risk / Not Ready verdict rather than a vague summary, value-vs-effort scores features across explicit dimensions, and prd-critic returns Strengths, Gaps, Clarifying Questions, and a Build Readiness call of Ready or Needs Revision. Each skill ships a worked example under references/, so an agent can mimic the expected output shape. Because the repo follows the agent skills open standard, the same SKILL.md files work across Claude Code, Cursor, Cline, and other agents, which makes them easy to port into a Hermes workflow as reference material.

## Usage

| You say | What happens |
|---|---|
| "Is this problem worth solving?" | problem-clarity evaluates whether the idea addresses a genuine user problem worth solving. |
| "Which feature should we build first?" | value-vs-effort scores each option across impact, revenue, alignment, confidence, and effort. |
| "Why is retention dropping after week one?" | retention-drop-diagnoser identifies likely causes, supporting evidence, and fix experiments. |
| "Critique this PRD before I share it" | prd-critic returns Strengths, Gaps, Clarifying Questions, and a Ready / Needs Revision call. |
| "Are we ready to launch?" | launch-readiness runs a structured checklist and returns Ready, At Risk, or Not Ready. |
| "Design an experiment for this assumption" | experiment-design produces a hypothesis, method, success metric, and Ship / Iterate / Kill rules. |
| "What is the hidden risk in this plan?" | assumption-mapper ranks assumptions across desirability, feasibility, and viability. |

## Verification

Review a skill before installing it by fetching its raw SKILL.md on the main branch (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/pratikshadake/claude-product-management-skills/main/skills/prd-critic/SKILL.md
```

After npx add-skill, confirm the installed skills appear in your agent's skills directory. Every skill lives at skills/<name>/SKILL.md, so probe any of the 15 by swapping the name in the URL.

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prd-critic | Pass | Pass | Pass |
| problem-clarity | Pass | Pass | Pass |
| launch-readiness | Pass | Pass | Pass |
| assumption-mapper | Pass | Pass | Pass |
| experiment-design | Pass | Pass | Pass |
| roadmap-reality-checker | Pass | Pass | Pass |
| tradeoff-articulator | Pass | Pass | Pass |
| value-vs-effort | Pass | Pass | Pass |
| jtbd-extractor | Pass | Pass | Pass |
| retention-drop-diagnoser | Pass | Pass | Pass |
| outcome-definition | Pass | Pass | Pass |
| feature-adoption-analyzer | Pass | Pass | Pass |
| stakeholder-alignment-checker | Pass | Pass | Pass |
| user-segment-prioritizer | Pass | Pass | Pass |
| post-launch-learning | Pass | Pass | Pass |

The sample covers all 15 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 1,186 combined installs across 15 indexed listings; 37 GitHub stars; MIT; last pushed 2026-02-19. Counts drift over time.
- The repo was last pushed 2026-02-19, about ten months before this Dec 13, 2026 snapshot, so the skills have not changed recently and may lag newer product practices.
- These are Claude Code skills installed via npx add-skill, not native Hermes skills; a Hermes agent would read or port the SKILL.md files rather than run them directly.
- The skills are plain SKILL.md files plus worked examples with no executable code, and the security verdicts cover all 15 indexed listings.
- The index and the repo tree agree: all 15 indexed listings map to a skills/<name>/ directory.

## Related

- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)
- [Deep Research Skill - Citation-Tracked Research Setup](/hermes/skills/catalog/claude-deep-research-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with problem-clarity before any build: it is the cheapest gate on whether an idea is worth pursuing.
- Pair assumption-mapper with experiment-design to turn the riskiest assumption into a cheap Ship / Iterate / Kill test.
- Run prd-critic before sharing a PRD with engineering; it returns a Build Readiness call, not just prose.
- Read one worked example in references/example.md to match the expected output shape.
- Invoke a skill explicitly by name when you want a specific frame, for example "Use the Problem Clarity Engine on this idea".

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
