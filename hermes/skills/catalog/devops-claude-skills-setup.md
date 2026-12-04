---
title: "DevOps Claude Skills - CI/CD and Infrastructure Setup"
description: "ahmedasmar/devops-claude-skills: 1.4K combined installs across 7 indexed listings; DevOps skills for CI/CD, Kubernetes, GitOps and observability."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/devops-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "devops", "kubernetes", "terraform", "ci-cd", "observability"]
---

# DevOps Claude Skills - Setup Guide

**Source:** [ahmedasmar/devops-claude-skills](https://www.skills.sh/ahmedasmar/devops-claude-skills) via skills.sh - 1.4K combined installs across 7 indexed listings; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [ahmedasmar/devops-claude-skills](https://github.com/ahmedasmar/devops-claude-skills), 207 stars, no licence file (GitHub metadata null), branch main, last pushed 2026-04-11, not archived. Six skills ship as directories, each with a skills/SKILL.md and a .claude-plugin/plugin.json; aws-cost-finops has no directory in the current tree.

**Category:** DevOps and infrastructure - Claude Code skills for CI/CD, Kubernetes, GitOps, Terraform, AWS cost and observability

**Quality Tier:** 🟡 Yellow. 7 of 7 skills sampled: 17 Pass, 4 Warn, 0 Fail verdicts; four skills carry a single Warn (aws-cost-finops, k8s-troubleshooter and gitops-workflows on Snyk, iac-terraform on Socket). The repo also ships no licence file (GitHub metadata null).

ahmedasmar/devops-claude-skills is a community marketplace of DevOps-focused skills for Claude Code. Six skills cover infrastructure as code (Terraform and Terragrunt), Kubernetes troubleshooting, GitOps with ArgoCD and Flux, AWS cost optimization, CI/CD pipelines, and monitoring and observability.

Each skill ships as its own directory with a skills/SKILL.md, reference guides, asset templates and helper scripts (pipeline analyzers, SLO calculators, secret auditors). Because the repo is a Claude Code plugin marketplace, skills install individually via /plugin install. aws-cost-finops is an index-only listing with no directory in the current tree.

## Installation

Add the marketplace:

```bash
/plugin marketplace add https://github.com/ahmedasmar/devops-claude-skills
```

Install the skills you need:

```bash
/plugin install iac-terraform@devops-skills
/plugin install k8s-troubleshooter@devops-skills
/plugin install aws-cost-optimization@devops-skills
/plugin install ci-cd@devops-skills
/plugin install gitops-workflows@devops-skills
/plugin install monitoring-observability@devops-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| monitoring-observability | 508 | Metrics, logs, traces and alerting: Prometheus, Grafana, SLOs and OpenTelemetry |
| ci-cd | 370 | Pipeline design and optimization across GitHub Actions and GitLab CI with security scanning |
| aws-cost-optimization | 237 | Find unused AWS resources, rightsize instances and implement FinOps |
| aws-cost-finops | 105 | AWS cost and FinOps workflows; no directory in the current tree |
| k8s-troubleshooter | 65 | Diagnose pod failures, cluster issues and production incidents |
| gitops-workflows | 58 | GitOps with ArgoCD and Flux, secrets management and progressive delivery |
| iac-terraform | 53 | Terraform and Terragrunt: modules, state, drift and validation |

All 7 indexed listings appear in the table above. aws-cost-finops has no directory in the current tree; its description comes from the skills.sh index.

## Why This Matters for Hermes Agents

DevOps is a domain where agents benefit most from reference-grade playbooks rather than ad-hoc guesses. iac-terraform and k8s-troubleshooter give an agent structured runbooks for state drift, CrashLoopBackOff and incident response. gitops-workflows ships production templates (ArgoCD 3.x install, Flux bootstrap, SOPS+age) and Python validators, so an agent generates configurations that are actually deployable. monitoring-observability covers the four golden signals, RED/USE methods and SLO calculation. Several skills pair a prompt with executable helper scripts (pipeline_analyzer.py, slo_calculator.py, secret_audit.py), which is the pattern to copy when turning an agent into a competent infrastructure operator.

## Usage

| You say | What happens |
|---|---|
| "This pod is in CrashLoopBackOff, help me diagnose it" | k8s-troubleshooter runs cluster health and pod diagnostics with an incident playbook |
| "Help me create a reusable Terraform module for VPC" | iac-terraform scaffolds and validates a module structure |
| "Review my Terraform state for drift" | iac-terraform inspects state and flags drift |
| "Find unused AWS resources that are costing me money" | aws-cost-optimization analyzes EC2, RDS and S3 for waste |
| "Set up ArgoCD for my Kubernetes cluster" | gitops-workflows applies ArgoCD 3.x install templates |
| "Design a Grafana dashboard for my Kubernetes cluster" | monitoring-observability generates dashboards from metrics design |

## Verification

After install, confirm each skill is registered in Claude Code, then review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/ahmedasmar/devops-claude-skills/main/monitoring-observability/skills/SKILL.md
```

aws-cost-finops has no SKILL.md in the current tree; check its skills.sh page instead.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| monitoring-observability | Pass | Pass | Pass |
| ci-cd | Pass | Pass | Pass |
| aws-cost-optimization | Pass | Pass | Pass |
| aws-cost-finops | Pass | Pass | Warn |
| k8s-troubleshooter | Pass | Pass | Warn |
| gitops-workflows | Pass | Pass | Warn |
| iac-terraform | Pass | Warn | Pass |

Across the 7 sampled skills there are 17 Pass and 4 Warn cells and no Fail. Four skills carry a single Warn (aws-cost-finops, k8s-troubleshooter and gitops-workflows on Snyk, iac-terraform on Socket). The repo ships no licence file (GitHub metadata null), so confirm licence terms before production use.

## Limitations

- Snapshot data, verified 2026-12-03: 1,396 combined installs across 7 indexed listings; 207 GitHub stars; no licence file (GitHub metadata null); last pushed 2026-04-11. Counts drift over time.
- The repo ships no LICENSE file; the README mentions MIT but GitHub metadata reports no licence, so confirm licence terms before production use.
- aws-cost-finops has no directory in the current tree; its description comes from the skills.sh index.
- Four skills carry a Warn verdict, so re-check the security pages before production use.
- Last push was 2026-04-11, so the suite has been dormant for several months before this snapshot.

## Related

- [DevOps Skills - Field Guide Library Setup](/hermes/skills/catalog/devops-skills-setup)
- [CC DevOps Skills - Kubernetes and IaC Suite](/hermes/skills/catalog/cc-devops-skills-setup)
- [Bagelhole DevOps Security Skills - Setup](/hermes/skills/catalog/bagelhole-devops-security-skills-setup)
- [Terraform Skill - IaC Testing and Modules Setup](/hermes/skills/catalog/terraform-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need; each is self-contained with its own references, templates and scripts.
- The helper scripts (pipeline_analyzer.py, slo_calculator.py, secret_audit.py) are the most reusable assets to copy into your own workflows.
- Treat the reference guides as the source of truth; several skills pair a prompt with executable tooling.
- Re-check licence terms before production use; the repo ships no LICENSE file.
- aws-cost-finops has no directory in the current tree; install by name and re-check the repo before relying on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
