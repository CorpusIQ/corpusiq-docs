---
title: "UX/UI Principles Skills - Interface and Flow Audit Setup"
description: "uxuiprinciples/agent-skills: 1.2K combined installs across 5 listings; five UX/UI skills for interface evaluation, audits, and flow checks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uxuiprinciples-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "ux", "design review", "interface audit"]
---

# UX/UI Principles Skills - Setup Guide

**Source:** [uxuiprinciples/agent-skills](https://www.skills.sh/uxuiprinciples/agent-skills) via skills.sh - 1.2K combined installs across 5 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 38 stars, no LICENSE file, `main` branch, last pushed 2026-12-08, each skill as `<name>/SKILL.md` at the repo root.
**Category:** UX/UI evaluation and interface audit skills
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 11 Pass, 2 Warn, 2 Fail.

`uxuiprinciples/agent-skills` ships five SKILL.md files that inject UX expertise into an agent. Each evaluates interfaces against the uxuiprinciples taxonomy: 195 research-backed UX/UI principles, a UX-smell taxonomy for antipatterns, a Part V taxonomy for AI-native interfaces, and 12 named flows. The skills target Cursor, Windsurf, Claude Code and kx, plus any framework that reads SKILL.md.

Every skill runs on LLM inference alone. An optional `UXUI_API_KEY` unlocks enriched output: principle codes, 2,400+ academic citations, severity from the taxonomy and step-by-step remediation recipes. The key ships with the Principles Library at $59/year; without it the skills return generic findings.

## Installation

The README documents a curl download of each skill into the project root:

```bash
curl -O https://raw.githubusercontent.com/uxuiprinciples/agent-skills/main/uxui-evaluator/SKILL.md
```

Repeat for the skill you want, placing the SKILL.md wherever your agent framework reads skills from. For enriched output, set the API key in your environment:

```bash
export UXUI_API_KEY=uxui_live_...
```

Or in your agent config:

```toml
[env]
UXUI_API_KEY = "uxui_live_..."
```

Without a key each skill evaluates on LLM inference and returns generic findings.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| uxui-evaluator | 266 | Evaluate interface descriptions against 195 research-backed UX/UI principles, returning severity, remediation and business impact. |
| interface-auditor | 259 | Detect UX antipatterns in interface descriptions using the smell taxonomy, with matched symptoms and remediation recipes. |
| vibe-coding-advisor | 234 | Inject UX principle context into an AI coding session before generating components, mapped to component types. |
| ai-interface-reviewer | 232 | Audit AI-powered interfaces against the Part V taxonomy covering transparency, trust calibration and human override. |
| flow-checker | 204 | Run preflight and postflight checklists against 12 UX flows such as onboarding, forms, pricing and checkout. |

All 5 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The UX/UI principles suite turns a subjective review into a checkable process. An agent can evaluate an interface against 195 named principles, flag UX smells with matched symptoms and remediation, or audit an AI interface against a dedicated transparency and trust taxonomy, then return severity-ranked findings instead of a vague opinion.

The vibe-coding-advisor is the most interesting skill for agent builders: it maps a component type (forms, tables, dashboards, checkout) to the relevant principles and assembles a context block to paste into Cursor, Claude Code or Windsurf before code generation. That front-loads design constraints instead of fixing them after the fact.

The free tier matters for adoption: all five skills work on LLM inference alone, with the API key only upgrading the depth of citations and remediation. That makes the suite a low-friction way to get structured UX review into any agent that reads SKILL.md.

## Usage

| You say | What happens |
|---|---|
| "Evaluate this interface design" | uxui-evaluator checks it against 195 UX/UI principles and returns severity-ranked findings. |
| "Find the UX smells in this screen" | interface-auditor flags antipatterns with symptoms and remediation recipes. |
| "Review this AI chatbot UI" | ai-interface-reviewer audits it against the Part V AI-interface taxonomy. |
| "Check my onboarding flow before ship" | flow-checker runs preflight and postflight checklists for the onboarding flow. |
| "Add UX context before I build this form" | vibe-coding-advisor assembles a principle context block for the form component type. |

## Verification

Probe the skills before installing. Each SKILL.md sits at the repo root and returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/uxuiprinciples/agent-skills/main/uxui-evaluator/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/uxuiprinciples/agent-skills/main/interface-auditor/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/uxuiprinciples/agent-skills/main/README.md | head -30
```

Skills live at the repo root as `<name>/SKILL.md`. Review the frontmatter description and the taxonomy it references before wiring the skill into your agent.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| uxui-evaluator | Pass | Pass | Fail |
| interface-auditor | Pass | Pass | Fail |
| vibe-coding-advisor | Pass | Pass | Warn |
| ai-interface-reviewer | Pass | Pass | Pass |
| flow-checker | Pass | Pass | Warn |

The sample covers 5 of 5 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,195 combined installs across 5 indexed listings; 38 GitHub stars; no LICENSE file; last pushed 2026-12-08. Counts drift over time.
- The repo has no LICENSE file, so treat licensing as unspecified before reuse even though the README states the skills are free to use and distribute.
- Two skills carry a Snyk Fail and two a Warn, so review the findings before relying on the suite in a security-sensitive pipeline.
- Without an API key the skills return generic LLM-inference findings; enriched output (citations, remediation recipes) requires the paid Principles Library.
- The skills are description-based reviewers, not runtime analyzers: they judge interface descriptions rather than executing a live product.

## Related

- [UI/UX Agent Skill System - Vendor-Neutral Skill Suite Setup](/hermes/skills/catalog/ui-ux-agent-skill-system-setup)
- [User Interface Wiki - UI/UX Review Skills Setup](/hermes/skills/catalog/userinterface-wiki-setup)
- [Super UX Skills - Product Behavior and UX Setup](/hermes/skills/catalog/super-ux-setup)
- [UI Designer Skill - Ship-Ready Frontend Interfaces Setup](/hermes/skills/catalog/ui-designer-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Try the free tier first: all five skills work on LLM inference alone, and the key only deepens citations and remediation.
- Set UXUI_API_KEY in the agent config rather than your shell so it follows the agent across sessions.
- Pair vibe-coding-advisor with your component generation step so constraints land before code, not after review.
- Read the Part V taxonomy behind ai-interface-reviewer before auditing an AI feature, so findings map to a documented principle.
- Treat the two Snyk Fail findings as a prompt to inspect the skills' own dependencies before installing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
