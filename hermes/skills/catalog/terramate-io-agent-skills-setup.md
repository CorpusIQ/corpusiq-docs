---
title: "Terramate Agent Skills - Terraform and IaC Setup"
description: "terramate-io/agent-skills: 0.8K combined installs across 2 listings; Terraform and Terramate best-practice skills for IaC work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/terramate-io-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "terraform", "terramate", "infrastructure as code"]
---

# Terramate Agent Skills - Setup Guide

**Source:** [terramate-io/agent-skills](https://www.skills.sh/terramate-io/agent-skills) via skills.sh - 0.8K combined installs across 2 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 35 stars, MIT license, `main` branch, last pushed 2026-11-29, skill directories under `skills/<name>/` each carrying a SKILL.md plus a `rules/` directory of individual rule files.
**Category:** Terraform / Terramate Infrastructure as Code skills
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

`terramate-io/agent-skills` ships two Infrastructure as Code best-practice skills from Terramate. `terraform-best-practices` encodes 37 rules across 10 categories for writing, reviewing and refactoring Terraform or OpenTofu; `terramate-best-practices` encodes 24 rules across 8 categories for Terramate stacks, orchestration, code generation, Cloud integration, Catalyst and CI/CD.

Both skills follow the Vercel Labs Agent Skills format and keep each rule as a standalone markdown file under `rules/`, so an agent can load a single rule or the whole category set depending on the task.

## Installation

The README documents a whole-repo install plus per-skill installs:

```bash
# Install all skills
npx skills add terramate-io/agent-skills

# Or install individual skills
npx skills add terramate-io/agent-skills --skill terraform-best-practices
npx skills add terramate-io/agent-skills --skill terramate-best-practices
```

Pinned releases install with a version tag, for example `npx skills add terramate-io/agent-skills@v1.1.0`. Skills are auto-discovered by skills.sh from the public GitHub repo, and each GitHub release runs a validation workflow that checks SKILL.md format and builds AGENTS.md files.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| terraform-best-practices | 439 | Terraform and OpenTofu optimization guidelines: 37 rules across 10 categories covering security, state management, module design, resource organization, variables and outputs, and testing. |
| terramate-best-practices | 385 | Terramate CLI, Cloud and Catalyst best practices: 24 rules across 8 categories covering stacks, orchestration, code generation, Cloud integration and CI/CD workflows. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Infrastructure as Code mistakes are security- and cost-sensitive, and most of them are repeatable: hardcoded secrets, missing state locking, unversioned modules, no variable validation. Encoding those as rules means an agent applies them on the first draft instead of discovering each one through review churn.

The two skills split cleanly along the tool boundary: Terraform or OpenTofu code on one side, Terramate stacks and orchestration on the other. Each rule file carries its own examples, so an agent doing a targeted review can load only the rules that match the change rather than the whole suite.

For builders, the repo is also a clean example of rule-per-file packaging that stays reviewable as text and grows without breaking earlier rules.

## Usage

| You say | What happens |
|---|---|
| "Review this Terraform module for security issues" | terraform-best-practices applies its security rules and flags findings with examples. |
| "Help me optimize this AWS infrastructure" | terraform-best-practices covers provider configuration, performance and resource organization rules. |
| "Refactor this Terraform configuration to use modules" | terraform-best-practices applies module composition, naming and single-responsibility rules. |
| "Create a Terramate stack structure for my infrastructure" | terramate-best-practices guides stack layout and CLI fundamentals. |
| "Set up change detection for my Terramate stacks" | terramate-best-practices applies orchestration and change-detection rules. |
| "Generate provider configurations for all my stacks" | terramate-best-practices applies code generation rules to keep configurations DRY. |

## Verification

Probe the skills before installing. Both SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/terramate-io/agent-skills/main/skills/terraform-best-practices/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/terramate-io/agent-skills/main/skills/terramate-best-practices/SKILL.md | head -12
```

Each skill lives at `skills/<name>/SKILL.md` with its rules under `skills/<name>/rules/`. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| terraform-best-practices | Pass | Pass | Fail |
| terramate-best-practices | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. terraform-best-practices carries a Snyk Fail and terramate-best-practices a Snyk Warn; review the security pages on skills.sh for the specific findings before adopting either in a production pipeline.

## Limitations

- Snapshot data, verified 2026-12-16: 824 combined installs across 2 indexed listings; 35 GitHub stars; MIT license; last pushed 2026-11-29. Counts drift over time.
- terraform-best-practices carries a Snyk Fail verdict; verify what Snyk flagged before production use.
- Two skills only; the suite does not yet cover broader IaC topics beyond Terraform/OpenTofu and Terramate.
- Install is whole-repo or per-skill with `--skill`; the README documents no other install surface.
- The rules encode Terramate's own guidance, so they are opinionated by design rather than a neutral vendor-agnostic reference.

## Related

- [Terraform Skill - IaC Testing and Modules Setup](/hermes/skills/catalog/terraform-skill-setup)
- [Pulumi Agent Skills - Infrastructure as Code Setup](/hermes/skills/catalog/pulumi-agent-skills-setup)
- [CC DevOps Skills - Kubernetes and IaC Suite](/hermes/skills/catalog/cc-devops-skills-setup)
- [DevOps Claude Skills - CI/CD and Infrastructure Setup](/hermes/skills/catalog/devops-claude-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install terraform-best-practices in any repo where you write Terraform or OpenTofu so security and state rules apply on the first draft.
- Use `--skill` to install a single skill in a narrower repo rather than both everywhere.
- Pin releases (`npx skills add terramate-io/agent-skills@v1.1.0`) so agent setups stay reproducible across machines.
- Each rule is a standalone file under `rules/`, so point an agent at one rule file for a focused review.
- Review the Snyk Fail finding on terraform-best-practices before adopting it in a production pipeline.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
