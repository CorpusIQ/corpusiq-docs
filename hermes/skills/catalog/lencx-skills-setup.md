---
title: "lencx Skills - Coding Protocol and Keel Setup"
description: "lencx/skills: 0.4K combined installs across 2 listings; coding-protocol and keel skills for risk-scaled execution and load-bearing architecture."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lencx-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "coding protocol", "architecture", "code review"]
---

# lencx Skills - Setup Guide

**Source:** [lencx/skills](https://www.skills.sh/lencx/skills) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 314 stars, MIT license, `main` branch, last pushed 2026-08-21, skills under `skills/<name>/SKILL.md`, 19 files.
**Category:** Engineering workflow discipline (risk-scaled repo execution and load-bearing architecture governance)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

lencx/skills is a small, high-signal pair of skills from the developer behind popular open-source tools, framed as turning hard-won experience into repeatable execution. It ships exactly two skills: coding-protocol, a risk-scaled repository execution and code-evidence protocol, and keel, for designing, reviewing and governing load-bearing architecture.

What the suite lacks in breadth it makes up in depth. Each skill carries a references tree (rule rationale, verification, recovery guards, architecture records), and both are aimed at the discipline that separates a careful agent from a careless one: proving what changed, and only changing what the job warrants.

## Installation

Install with the skills installer (the README recommends this path):

```bash
npx skills@latest add lencx/skills
```

For a specific agent and global scope:

```bash
npx skills@latest add lencx/skills -a claude-code -g
npx skills@latest add lencx/skills -a codex -g
```

Plugin installs are also available (Codex: `codex plugin marketplace add lencx/skills` then `codex plugin add lencx-skills@lencx`; Claude Code: `claude plugin marketplace add lencx/skills` then `claude plugin install lencx-skills@lencx`). The README notes that using both the installer and the plugin makes each skill available twice.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| coding-protocol | 204 | Risk-scaled repo execution and code-evidence guardrails for contract changes, debugging, review and Git mutation. |
| keel | 194 | Design, review and govern load-bearing architecture and its boundaries. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Two skills can cover more failure modes than a hundred shallow ones. coding-protocol scales rigor to risk, so a trivial fix does not get a heavyweight process while a contract change demands evidence at every step, which is exactly the calibration agents lack when they treat every task the same.

keel names the long-lived concerns of a system: authority, interfaces, dependency and state boundaries, recovery, drift, migration and deletion. For a Hermes builder, that is a reusable checklist for the architecture decisions that are expensive to reverse.

Both skills are small enough to load fully and are written as rules with rationales, so an agent is not just told what to do but why, which makes the discipline transferable to tasks outside the two named triggers.

## Usage

| You say | What happens |
|---|---|
| "Implement this change and make sure the tests pass" | Loads coding-protocol and applies risk-scaled evidence guardrails to the change. |
| "Review this code change" | Loads coding-protocol and produces an evidence-backed review rather than a vibes check. |
| "Design the architecture for this new system" | Loads keel and works authority, interfaces and state boundaries. |
| "Should I introduce this module boundary?" | Loads keel and weighs the reversible boundary against the impact. |
| "Audit this repo before I trust it" | Loads coding-protocol and verifies the environment and evidence assumptions. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lencx/skills/main/skills/coding-protocol/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/lencx/skills/main/skills/keel/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| coding-protocol | Pass | Pass | Pass |
| keel | Pass | Pass | Pass |

Both indexed listings carry clean Pass verdicts across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-28: 398 combined installs across 2 indexed listings; 314 GitHub stars; MIT; last pushed 2026-08-21. Counts drift over time.
- Only two skills ship, so coverage is deliberately narrow and focused on engineering discipline.
- Both skills are opinionated process rules; they add overhead on small tasks unless the risk scaling is followed.
- The README warns that using both the installer and the plugin makes each skill available twice.

## Related

- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup)
- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup)
- [Bhagyamudgal Skills - Development Workflow Suite Setup](/hermes/skills/catalog/bhagyamudgal-skills-setup)
- [Petr Korobeinikov Skills - Claude Code Workflow Suite Setup](/hermes/skills/catalog/petr-korobeinikov-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Describe the goal, success criteria and constraints, then let the agent plan; both skills assume you state intent rather than steps.
- Pair the two skills with a coding workflow (the README names Matt Pocock's skills) and a design workflow for broader coverage.
- Pick one install path (installer or plugin) to avoid duplicate listings.
- Load keel only for genuinely load-bearing architecture, and let coding-protocol's risk scaling keep small fixes cheap.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
