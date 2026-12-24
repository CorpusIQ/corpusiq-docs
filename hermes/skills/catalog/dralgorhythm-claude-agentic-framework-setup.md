---
title: "Claude Agentic Framework - Quality Gate Skills Setup"
description: "dralgorhythm/claude-agentic-framework: 5.3K combined installs across 83 listings; a Claude Code harness with quality gates, hooks and worker agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dralgorhythm-claude-agentic-framework-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "quality gates", "code review"]
---

# Claude Agentic Framework - Setup Guide

**Source:** [dralgorhythm/claude-agentic-framework](https://www.skills.sh/dralgorhythm/claude-agentic-framework) via skills.sh - 5.3K combined installs across 83 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 137 stars, no LICENSE file, `main` branch, last pushed 2026-12-22, skills under `.claude/skills/<category>/<name>/SKILL.md` with worker agents in `.claude/agents/`, hooks in `.claude/hooks/` and rules in `.claude/rules/`, 140 files.
**Category:** Claude Code engineering framework (quality gates, safety hooks, worker agents, library skills)
**Quality Tier:** 🟡 Yellow. 20 of 83 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

dralgorhythm/claude-agentic-framework is a drop-in template for Claude Code projects that adds quality gates blocking bad commits, safety hooks and permission rules, tuned worker agents, and a small set of library skills that each had to beat plain Claude or encode a house rule.

The skills.sh index lists 83 installs for this repo, but the current tree ships only a lean catalog: 8 ungated library skills plus two gated workflow skills (land-the-plane and tailor). The long tail of the index reflects earlier versions; v3 cut the catalog from 67 skills to 14, and v6 removed eleven more. Retired skills remain recoverable from git history.

## Installation

The README offers two adoption paths. The raw drop-in clones the repo and runs an init script:

```bash
git clone https://github.com/dralgorhythm/claude-agentic-framework.git
cd your-project
../claude-agentic-framework/scripts/init-framework.sh .
```

Or install as a Claude Code plugin inside a session:

```
/plugin marketplace add dralgorhythm/claude-agentic-framework
/plugin install agentic-framework@agentic-framework
```

The plugin path ships skills, the four worker agents and the guardrail hooks, but not the permission rules or rules directory; those come only with the raw drop-in. `npx skills add dralgorhythm/claude-agentic-framework` is the skills.sh listing command, which the README does not carry.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| requirements-analysis | 200 | Analyze and refine product requirements; clarify scope, find gaps and validate requirements. |
| react-native-reanimated | 199 | React Native Reanimated 4.x animation patterns for transitions and gesture-driven animations. |
| testing | 112 | Write effective tests with red-green discipline, regression per bugfix and deterministic suites. |
| threat-modeling | 109 | Identify and analyze security threats with STRIDE before auth or input-handling code. |
| designing-systems | 104 | Produce ADR and system-design artifacts from bundled templates with trade-off analysis. |
| security-review | 98 | Conduct security code reviews with a review checklist. |
| writing-adrs | 95 | Document architectural decisions in ADR format. |
| debugging | 94 | Troubleshoot and fix bugs systematically with root-cause analysis. |
| swarm-coordination | 91 | Coordinate multi-agent swarm workflows with conflict prevention and handoffs. |
| accessibility | 91 | Ensure digital accessibility and audit WCAG compliance. |
| brainstorming | 87 | Generate and explore ideas with ideation techniques. |
| interface-design | 83 | Design user interfaces with design principles and UI patterns. |
| compliance | 80 | Ensure regulatory compliance across GDPR, HIPAA, PCI-DSS and SOC2 controls. |
| defense-in-depth | 75 | Apply layered security architecture across multiple security layers. |
| context-management | 72 | Manage project context across onboarding and context switches. |
| application-security | 72 | Secure applications against common vulnerabilities using OWASP Top 10. |

The remaining 67 indexed listings range from 28 to 70 installs.

## Why This Matters for Hermes Agents

The framework's core idea travels: quality gates that block bad commits are throughput enablers, not a tax. A Hermes agent that inherits a commit gate, secret detection and a dangerous-command guard produces fewer large unreviewed diffs, which is where speed and stability actually trade off.

The catalog philosophy is also portable. Every skill's name and description loads into each session's context, so the author defends a small catalog of single-responsibility skills over a long list that duplicates model knowledge. That maps directly onto how a Hermes agent should budget context when choosing which skills to load.

The four worker agents (explorer, builder, reviewer, architect) and the swarm-coordination skill give a ready pattern for splitting large changes across parallel workers with one owner per file, which is reusable outside Claude Code.

## Usage

| You say | What happens |
|---|---|
| "Record the decision about our database choice" | writing-adrs drafts an ADR with an implementation plan. |
| "Threat-model this auth change" | threat-modeling walks STRIDE and traces data flow. |
| "Add tests for this bugfix" | testing applies red-green discipline with a regression test. |
| "Design this new service" | designing-systems produces ADR and system-design artifacts with trade-offs. |
| "Split this change across workers" | swarm-coordination coordinates parallel agents with handoffs and conflict prevention. |
| "Review this PR for security" | security-review runs its security review checklist. |
| "Land and commit this branch" | land-the-plane gates, commits, pushes and hands off. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/dralgorhythm/claude-agentic-framework/main/.claude/skills/architecture/designing-systems/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/dralgorhythm/claude-agentic-framework/main/.claude/skills/security/threat-modeling/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| requirements-analysis | Pass | Pass | Pass |
| react-native-reanimated | Pass | Pass | Pass |
| testing | Pass | Pass | Pass |
| threat-modeling | Pass | Pass | Pass |
| designing-systems | Pass | Pass | Pass |
| security-review | Pass | Pass | Pass |
| writing-adrs | Pass | Pass | Pass |
| debugging | Pass | Pass | Pass |
| swarm-coordination | Pass | Pass | Warn |
| accessibility | Pass | Pass | Pass |
| brainstorming | Pass | Pass | Pass |
| interface-design | Pass | Pass | Pass |
| compliance | Pass | Pass | Pass |
| defense-in-depth | Pass | Pass | Pass |
| context-management | Pass | Pass | Pass |
| application-security | Pass | Pass | Pass |
| writing-prds | Pass | Pass | Pass |
| optimizing-code | Pass | Pass | Pass |
| refactoring-code | Pass | Pass | Pass |
| observability | Pass | Pass | Pass |

The sample covers 20 of 83 listings: 59 Pass, 1 Warn, 0 Fail. The single Warn is swarm-coordination on Socket. The remaining 63 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-24: 5,273 combined installs across 83 indexed listings; 137 GitHub stars; no LICENSE file; last pushed 2026-12-22. Counts drift over time.
- The install index far outruns the current tree: 83 indexed listings versus 10 shipped skills (8 library skills plus land-the-plane and tailor). Most of the index reflects retired skills, recoverable from git history via a v2.0.2 checkout of the skill's category path.
- The react-native-reanimated listing maps to a directory named `reanimated` in the historical tree.
- The repo ships no LICENSE file; the README states nothing here should be read as a license grant.
- The plugin install path omits permission rules and the rules directory, so the full guardrail set requires the raw drop-in.

## Related

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [Claude Skills Marketplace - Engineering Workflow Setup](/hermes/skills/catalog/claude-skills-marketplace-setup)
- [Designlang Skill - Extract Any Site's Design System](/hermes/skills/catalog/design-extract-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Take the raw drop-in over the plugin if you want the permission deny rules for secrets and .env files.
- Edit tech-strategy.md after install; the framework enforces whatever stack you declare there.
- Run /doctor and /context to confirm no skill description is dropped from the listing budget.
- Treat the long install index as historical; check the current tree before assuming a listed skill still ships.
- Pin to a known-good release tag before running the init script.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
