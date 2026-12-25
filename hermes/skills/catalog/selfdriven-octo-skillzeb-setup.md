---
title: "Skillzeb - Universal Skill Set and Templates Setup"
description: "selfdriven-octo/skillzeb: 0.4K combined installs across 6 listings; universal skill set and templates for human capacity skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/selfdriven-octo-skillzeb-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "skill templates", "human capacity", "self-driven learning"]
---

# Skillzeb - Setup Guide

**Source:** [selfdriven-octo/skillzeb](https://www.skills.sh/selfdriven-octo/skillzeb) via skills.sh - 0.4K combined installs across 6 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 1 star, CC0-1.0 license, `main` branch, last pushed 2026-12-03, skills under `skills/intelligence/` (organic-human and inorganic/selfdriven paths) plus a large docs site and JSON schemas, 498 files.
**Category:** Self-driven skill framework and templates (human capacity skills and the selfdriven ecosystem)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 17 Pass, 1 Warn, 0 Fail.

skillzeb is an open universal skill set and template system, facilitated by the selfdriven Foundation, meant as a foundation for a community of learning. The repository pairs a handful of SKILL.md skills with a large docs site and a JSON schema set that describes domains, capacities, levels and templates for self-driven skills.

The six indexed listings split into two groups: five organic-human capacity skills (mechanical engineer, industrial engineer, project management specialist, software developer, and computer and information systems manager) and one inorganic skill, selfdriven-ecosystem, which builds branded web properties for the selfdriven Foundation.

## Installation

The README carries no install commands; it points at the SKILL.md layout and external docs. The skills.sh listing command is:

```bash
npx skills add selfdriven-octo/skillzeb
```

The six skills are SKILL.md files under `skills/intelligence/`. Copy a skill folder into your agent's skills directory (for example `~/.claude/skills/`) to load it, following your agent's own path conventions. The repo's docs site (skillzeb.io) and `docs/api/v1/` JSON files describe the broader template and domain system for authoring your own skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mechanical-engineer | 322 | Design, analyse and maintain mechanical systems and components: materials, structures, thermodynamics, fluid mechanics and motion systems. |
| industrial-engineer | 97 | Analyse and improve systems that integrate people, processes, technology and resources: workflows, supply chains and operations. |
| project-management-specialist | 12 | Plan, coordinate and control projects within scope, time, cost, quality and risk, and manage stakeholders and change. |
| software-developer | 10 | Design, implement, test, deploy and maintain software systems across web, mobile, backend and infrastructure. |
| computer-and-information-systems-manager | 7 | Plan, direct and oversee information systems: technology strategy, teams, budgets, security, risk and compliance. |
| selfdriven-ecosystem | 1 | Build selfdriven Foundation ecosystem properties: branded webapps, documents, APIs and organisational frameworks with KERI/ACDC identity. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Most agent skills encode how to do a technical task. skillzeb encodes what a human does: it treats an occupational role (engineer, developer, manager) as a skill, each with a scope of practice, core capabilities and a human-accountability clause. For builders, that is a useful shape for agent skills that must operate alongside, and under, a human.

The selfdriven-ecosystem skill is the concrete builder tool: it packs a full brand and technical system for standing up selfdriven Foundation web properties, with KERI/ACDC identity and compliance patterns. The wider repo is a schema-and-template system, so the same structure that defines the six indexed skills can author new ones.

## Usage

| You say | What happens |
|---|---|
| "Review this mechanical design" | Loads mechanical-engineer and applies engineering principles to materials, structures and motion systems. |
| "Optimise our production line" | Loads industrial-engineer and models workflows to find inefficiencies and trade-offs. |
| "Plan this project's delivery" | Loads project-management-specialist and builds a plan with scope, time, cost and risk constraints. |
| "Build a web property for the selfdriven Foundation" | Loads selfdriven-ecosystem and applies the brand palette, KERI/ACDC identity and compliance patterns. |
| "Oversee our information systems" | Loads computer-and-information-systems-manager for technology strategy, budgets, security and risk. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/selfdriven-octo/skillzeb/main/skills/intelligence/organic-human/human/mechanical-engineer/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/selfdriven-octo/skillzeb/main/skills/intelligence/organic-human/human/software-developer/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mechanical-engineer | Pass | Pass | Pass |
| industrial-engineer | Pass | Pass | Pass |
| project-management-specialist | Pass | Pass | Pass |
| software-developer | Pass | Pass | Pass |
| computer-and-information-systems-manager | Pass | Pass | Pass |
| selfdriven-ecosystem | Pass | Pass | Warn |

All six listings were sampled, with 17 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell is a Socket flag on selfdriven-ecosystem; the other five skills are clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-25: 449 combined installs across 6 indexed listings; 1 GitHub star; CC0-1.0; last pushed 2026-12-03. Counts drift over time.
- The README is a short pointer page with no install or usage commands; everything operational comes from the SKILL.md files and the docs site.
- Five of the six skills are human-role capacity skills with no tooling; they provide guidance, not executable steps.
- The selfdriven-ecosystem skill embeds a specific brand and identity system (selfdriven Foundation, KERI/ACDC), so it only applies to that ecosystem.
- This is a young repo (1 star, single-digit installs across most listings); treat the skills as community code pending your own review.

## Related

- [AI Agent Skills - Skill Package Manager and Library](/hermes/skills/catalog/ai-agent-skills-setup)
- [Apifox CLI Skills - API Design and Test Automation Setup](/hermes/skills/catalog/apifox-cli-skills-setup)
- [Claude Workflow v2 - Universal Agent Skills Setup](/hermes/skills/catalog/cloudai-x-claude-workflow-v2-setup)
- [Embedded Engineering Skills - Arduino Maker Setup](/hermes/skills/catalog/embedded-engineering-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat the five human-role skills as reference models for writing your own role-shaped agent skills, not as runnable tools.
- Read the skill's Scope of Practice before using it; each one bounds what the role may and may not do.
- Use selfdriven-ecosystem only for selfdriven Foundation work; it bakes in a brand palette and identity system.
- The docs/api/v1/ JSON files are a schema reference for authoring new skills and templates.
- Keep the human-accountability clause in mind: these skills are written to support a human, not replace one.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
