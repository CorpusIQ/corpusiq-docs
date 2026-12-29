---
title: "SureForge - Quality Control Workflow Skill Setup"
description: "da7-tech/sureforge: 0.1K combined installs across 1 listing; an instruction-only quality control workflow for complex agent work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/da7-tech-sureforge-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "quality control", "verification", "review"]
---

# SureForge - Setup Guide

**Source:** [da7-tech/sureforge](https://www.skills.sh/da7-tech/sureforge) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 138 stars, MIT license, `main` branch, last pushed 2026-09-09, one skill at skills/sureforge/SKILL.md with seven reference files and templates, plus an evals and review kit, 52 files.
**Category:** Quality control workflow for complex agent work (research, planning, verification, independent review)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

da7-tech/sureforge is an instruction-only Agent Skill for complex work: it tells an agent to research before it asks, ask before it plans, plan before it builds, verify before it delivers, and get an independent review before calling anything done. It is plain text with no runtime, hook or dependency.

The skill is a short entry point plus seven reference files (the four phases, the review protocol, a verification catalog and platform notes) and templates for reviewer and critic briefs and task and coverage ledgers. It ships with an evals kit of failure scenarios and a review contract.

## Installation

Install with the skills CLI, naming the agents to skip the prompt:

```bash
npx skills add Da7-Tech/SureForge
npx skills add Da7-Tech/SureForge --agent claude-code --agent codex --agent cursor --agent devin --agent hermes-agent -y
```

Add `-g` to install at user level. Manual install means copying the whole skills/sureforge/ folder, including LICENSE, references/ and assets/; copying only SKILL.md is not enough because it links to the other files.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sureforge | 105 | A quality-control workflow for complex multi-step tasks: research, clarify, plan, verify and independent review before delivery. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents fail predictably on big tasks: they build before understanding, treat a skipped question as a yes, check a sample and call it complete, or re-read their own work and call it a review. SureForge is the working procedure for exactly those failures, written so an agent follows it.

For a Hermes agent the payoff is fewer do-overs: understanding, planning and checking up front costs far less than redoing and re-checking work afterwards. Three tiers (Light, Standard, Full) scale the ceremony to the task, and independent review means a reviewer that has not seen the author's reasoning.

## Usage

| You say | What happens |
|---|---|
| "Use SureForge for this task" | Researches the unknowns, then gives a plan to check before building. |
| "Use SureForge in full mode" | Requires three verification methods from the agent and three from an independent reviewer per gate. |
| "Fix this typo" | Stays light: makes the change and checks the diff, no research project. |
| "Review this before we ship" | Runs independent review and investigates each finding before changing anything. |
| "Verify your work" | Runs the verification catalog and reports what was checked and what was not. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/da7-tech/sureforge/main/skills/sureforge/SKILL.md | head -8
```

The repository also ships its own package checks: `python3 -B -m scripts.check_package` and `python3 -B -m unittest discover -s tests -v`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sureforge | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners. The skill is plain text with no runtime, so the attack surface is the text itself rather than dependencies.

## Limitations

- Snapshot data, verified 2026-12-28: 105 combined installs across 1 indexed listing; 138 GitHub stars; MIT; last pushed 2026-09-09. Counts drift over time.
- It is instruction-only: no runtime, no hook and no dependency, so it cannot enforce anything on its own.
- Manual install requires copying the whole skills/sureforge folder; SKILL.md alone is not enough because it links to the other files.
- The behavior evidence comes from small synthetic pilots; gains on real underspecified work are not yet measured.
- A missing reviewer or tool means the skill reports it and uses a named fallback rather than pretending.

## Related

- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [GodMode - Engineering Discipline for Coding Agents Setup](/hermes/skills/catalog/noobygains-godmode-setup)
- [5dive Skills - Knowledge Compile and Dev Loop Setup](/hermes/skills/catalog/5dive-skills-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for a tier explicitly; Light keeps small tasks small and Full reserves rigor for high-stakes work.
- Let the independent reviewer pick its own methods and give it only the artifact, request and contract.
- Treat running out of review rounds as BLOCKED, not as a delivery.
- Read the platform notes before installing to a new host, since host paths change.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
