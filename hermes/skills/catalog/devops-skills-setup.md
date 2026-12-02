---
title: "DevOps Skills - Field Guide Library Setup"
description: "arjunprabhulal/devops-skills: 2.0K combined installs across 88 indexed listings. Field-guide skills covering CI/CD to FinOps for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/devops-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "devops", "kubernetes", "ci cd"]
---

# DevOps Skills - Setup Guide

**Source:** [arjunprabhulal/devops-skills](https://www.skills.sh/arjunprabhulal/devops-skills) via skills.sh - 2.0K combined installs across 88 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [arjunprabhulal/devops-skills](https://github.com/arjunprabhulal/devops-skills), 8 stars, MIT license, branch main, last pushed 2026-08-25, not archived. 88 skills live in skills/<category>/<name>/SKILL.md across 15 categories, with a generated .agents/skills/ layout for Antigravity.

**Category:** DevOps - CI/CD, Kubernetes, observability, reliability, security and FinOps field guides

**Quality Tier:** 🟢 Green. 10 of 88 skills sampled: 30 Pass, 0 Warn, 0 Fail verdicts across the three scanners.

arjunprabhulal/devops-skills is DevOps practice written as field guides that an AI coding agent loads on demand. It ships 88 skills across 15 categories: CI/CD, containers, Kubernetes, infrastructure as code, cloud, GitOps, observability, reliability, security, networking, data, platform engineering, automation, FinOps, and performance. Each skill is a numbered procedure whose steps end in a check the agent can verify against a real system, plus a final Report that states what the skill does not cover.

The collection is harness-agnostic: it works in Claude Code, Antigravity, and via npx skills. Skills load by description match rather than explicit naming, and each names sibling skills to hand off to. The install index lists 88 skills; the table below shows the 13 with the most installs, and the remaining 75 carry 21 to 24 installs each.

## Installation

```bash
npx skills add arjunprabhulal/devops-skills
```

Claude Code plugin alternative:

```
/plugin marketplace add arjunprabhulal/devops-skills
/plugin install devops-skills@arjunprabhulal
```

Antigravity reads a flat .agents/skills/ layout, generated from the canonical tree rather than committed:

```bash
git clone https://github.com/arjunprabhulal/devops-skills.git
cd devops-skills && python3 scripts/build-antigravity.py

cp -r .agents /path/to/your-project/
cp -r .agents/skills/kubernetes-operations ~/.gemini/config/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ci-pipelines | 29 | CI pipelines that give a fast, honest merge signal |
| network-troubleshooting | 28 | Layer-by-layer connectivity failure diagnosis |
| performance-tuning | 26 | Measuring before changing to find the real bottleneck |
| observability | 26 | Metrics, logs, and traces as complementary signals |
| kubernetes-operations | 26 | Running workloads through the Kubernetes control loop |
| infrastructure-as-code | 26 | Version-controlled, reviewable infrastructure changes |
| network-security | 25 | Segmentation, default-deny rules, and TLS |
| incident-response | 25 | Running a live incident from alert to resolution |
| gitops | 25 | Git as source of truth with a reconciling controller |
| deployment-strategies | 25 | Blue-green, canary, and rolling deployments |
| database-operations | 25 | Running databases in production without data loss |
| containerization | 25 | Packaging apps into small, reproducible images |
| backup-and-restore | 25 | Backups you can actually restore under pressure |

The remaining 75 indexed listings range from 21 to 24 installs.

## Why This Matters for Hermes Agents

This is one of the broadest DevOps taxonomies packaged as agent skills, and it is a strong reference for how to structure one. Each skill is single-responsibility, opens with a description that names the phrasings a user would actually type, and hands off to a sibling skill for the adjacent case instead of duplicating it. Every procedure ends in a completion condition an agent can actually check against a real system, plus a Report that states what the skill does not cover, which turns vague DevOps advice into something verifiable. The stance that tools are named to illustrate a principle rather than required is a useful guard against vendor lock-in. Because only the name and description sit in context until a skill matches, the 88-skill surface stays cheap to browse and composes naturally, a cost question that becomes a sizing question pulls in rightsizing from cost-optimization.

## Usage

| You say | What happens |
|---|---|
| "A pod keeps restarting with CrashLoopBackOff" | kubernetes-operations reads the previous logs, then describe/events for the exit code |
| "Our terraform plan wants to replace the RDS instance" | infrastructure-as-code finds the forces-replacement line first |
| "Checkout is down for about 30% of users" | incident-response mitigates first, then diagnoses |
| "How much capacity do we need for the launch?" | capacity-planning starts from the measured ceiling and scaling lead time |
| "Review our CI for flakiness" | ci-pipelines restructures stages and required checks |
| "Our alerts page the on-call too often" | alerting redesigns symptom-based alerts and severity routing |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/arjunprabhulal/devops-skills/main/skills/kubernetes/kubernetes-operations/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ci-pipelines | Pass | Pass | Pass |
| network-troubleshooting | Pass | Pass | Pass |
| performance-tuning | Pass | Pass | Pass |
| observability | Pass | Pass | Pass |
| kubernetes-operations | Pass | Pass | Pass |
| infrastructure-as-code | Pass | Pass | Pass |
| network-security | Pass | Pass | Pass |
| incident-response | Pass | Pass | Pass |
| gitops | Pass | Pass | Pass |
| deployment-strategies | Pass | Pass | Pass |

All 10 sampled skills returned Pass from all three scanners. The remaining 78 skills have no published verdicts.

## Limitations

- Snapshot data, verified 2026-12-01: 2,031 combined installs across 88 indexed listings; 8 GitHub stars; MIT license; last pushed 2026-08-25. Counts drift over time.
- Only 10 of 88 skills have published security verdicts; the rest are un-sampled.
- The skills are procedural field guides (advice that shapes how an agent works), not executable tooling.
- Lightly adopted (8 stars) and last pushed August 2026; install counts are skills.sh metrics.
- 88 skills is a large surface; confirm a skill exists in the current tree before depending on it.

## Related

- [Dalestudy Skills - Web and DevOps Skill Library](/hermes/skills/catalog/dalestudy-skills-setup)
- [Bagelhole DevOps Security Skills - Setup](/hermes/skills/catalog/bagelhole-devops-security-skills-setup)
- [Dot Skills - 96-Skill Agent Engineering Collection Setup](/hermes/skills/catalog/dot-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Skills load by description match, so you rarely name one; phrase the problem and the right skill loads.
- To invoke a skill deliberately, name it: "use the incident-response skill."
- Read the Report each skill ends with; it states what the skill does not cover.
- Install the whole set and let composition work rather than hunting for the one right skill.
- Use scripts/build-antigravity.py to generate the flat .agents/skills/ layout for Antigravity instead of editing it by hand.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
