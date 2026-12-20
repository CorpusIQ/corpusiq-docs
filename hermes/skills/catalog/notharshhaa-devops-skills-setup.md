---
title: "DevOps Skills - Read-Only Advisor Suite Setup"
description: "notharshhaa/devops-skills: 0.7K combined installs across 15 listings; read-only DevOps advisor skills for reviews and audits."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/notharshhaa-devops-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "devops", "sre", "infrastructure"]
---

# DevOps Skills - Setup Guide

**Source:** [notharshhaa/devops-skills](https://www.skills.sh/notharshhaa/devops-skills) via skills.sh - 0.7K combined installs across 15 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 25 stars, MIT license, `master` branch, last pushed 2026-09-19, one directory per skill at the repo root (`<skill>/SKILL.md`), 45 files.
**Category:** DevOps / SRE advisory
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 42 Pass, 3 Warn, 0 Fail.

DevOps Skills is a collection of 15 reusable agent skills that package senior SRE, platform and cloud expertise as read-only advisors. The publisher, NotHarshhaa, positions every skill as a senior engineer that investigates, reviews and writes structured plans another agent or a human can execute, while never changing infrastructure itself.

The roster splits into four groups: incident response and estate auditing, layer reviews (Kubernetes, Terraform, CI/CD, Docker, databases, GitOps), cross-cutting posture (observability, security, cost, disaster recovery), and ship-and-operate (release readiness, upgrade review, runbook authoring). Every skill follows the same shape: recon, evidence-based findings, then self-contained remediation plans with a HIGH, MED or LOW confidence label on each finding.

## Installation

```bash
npx skills add NotHarshhaa/devops-skills
```

Or add a single skill:

```bash
npx skills add NotHarshhaa/devops-skills/k8s-review
```

Each skill is a directory containing a SKILL.md, and the collection also ships a `.claude-plugin/` manifest. Invoke a skill as a slash command such as `/incident`, `/k8s-review` or `/terraform-review`, with optional modifiers like `quick`, `deep`, `<focus>` or `branch` to scope the run.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pipeline-review | 56 | Review CI/CD pipelines for reliability, speed, security and correctness. |
| incident | 54 | Investigate a production incident and produce a hypothesis-driven investigation. |
| security-review | 53 | Identify security risks and misconfigurations across IaC, K8s, containers and pipelines. |
| observability | 53 | Review monitoring, metrics, logging, tracing and alerting for gaps and noise. |
| docker-review | 53 | Review Dockerfiles, images and Compose files for size, security and correctness. |
| k8s-review | 52 | Review Kubernetes manifests, Helm charts and live workloads for reliability and security. |
| runbook | 50 | Write or audit operational runbooks, one per failure mode. |
| terraform-review | 49 | Review Terraform or OpenTofu code and IaC design for correctness, security and cost. |
| db-review | 49 | Review database operations and schema-change safety with read-only analysis. |
| release-readiness | 48 | Validate production deployment readiness and produce a go or no-go assessment. |
| audit | 48 | Broad infrastructure and DevOps audit that fans out to the focused review skills. |
| cost | 45 | Identify cloud cost optimization opportunities across compute, storage and networking. |
| dr-review | 44 | Review backup, restore and disaster-recovery readiness against RTO and RPO. |
| upgrade-review | 39 | Audit for deprecated APIs, breaking changes and EOL runtimes before upgrades. |
| gitops-review | 37 | Review GitOps delivery pipelines, reconciliation and repo-to-cluster sync safety. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

The core value is the read-only contract. Every skill runs only read-only and diagnostic commands such as `terraform plan`, `kubectl get` and `docker inspect`, and the only files it writes are plans under `plans/`, investigations under `investigations/` and runbooks under `runbooks/`. That is a strong default for an agent that will be pointed at a production cluster: it can reason hard and still be unable to break anything.

The findings format is the second reason to care. Each finding is backed by `file:line` or command-output evidence, carries a confidence label, and every run states what it did not examine. A Hermes agent inheriting these skills gets a discipline against vibes-based advice, which is exactly where LLM-driven infrastructure review tends to drift.

The routing also composes: `/audit` fans out to the focused review skills when the problem area is unknown, so a single request can surface the right specialist without the agent guessing which one applies. Plans land as standalone markdown files, so a weaker executor or a human can pick them up later.

## Usage

| You say | What happens |
|---|---|
| "Why is production broken?" | Runs `/incident` to produce a hypothesis-driven, evidence-logged investigation. |
| "Audit my Kubernetes cluster" | Runs `/k8s-review` and returns a findings table ordered by leverage. |
| "Is this ready to ship to production?" | Runs `/release-readiness` for a go or no-go gate with a gap list. |
| "Where can I cut cloud spend?" | Runs `/cost` for right-sizing findings with the reliability trade-off stated. |
| "Write a runbook for this alert" | Drafts a runbook under `runbooks/` with detection, triage and rollback. |
| "Plan findings 1, 3 and 5" | Writes self-contained remediation plans plus an index with a recommended order. |
| "Review my Terraform before merge" | Runs `/terraform-review branch` scoped to what the current branch changes. |

## Verification

Confirm a skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/NotHarshhaa/devops-skills/master/k8s-review/SKILL.md | head -12
```

After installing, run `/audit quick` in a repo and confirm the output is a findings table with evidence references and confidence labels, not edits to any file.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pipeline-review | Pass | Pass | Pass |
| incident | Pass | Pass | Warn |
| security-review | Pass | Pass | Pass |
| observability | Pass | Pass | Pass |
| docker-review | Pass | Pass | Pass |
| k8s-review | Pass | Pass | Pass |
| runbook | Pass | Pass | Warn |
| terraform-review | Pass | Pass | Pass |
| db-review | Pass | Pass | Warn |
| release-readiness | Pass | Pass | Pass |
| audit | Pass | Pass | Pass |
| cost | Pass | Pass | Pass |
| dr-review | Pass | Pass | Pass |
| upgrade-review | Pass | Pass | Pass |
| gitops-review | Pass | Pass | Pass |

The sample covers 15 of 15 indexed listings. Gen Agent Trust Hub and Socket Pass on all fifteen; three listings carry a Snyk Warn (incident, runbook, db-review) and there are no Fails. The skills run diagnostic commands against your infrastructure, so confirm the target context before invoking them in a live environment.

## Limitations

- Snapshot data, verified 2026-12-20: 730 combined installs across 15 indexed listings; 25 GitHub stars; MIT license; last pushed 2026-09-19. Counts drift over time.
- The default branch is `master`, not `main`; keep `master` in any raw URLs and do not "fix" it to main.
- The skills are read-only on systems but do run live diagnostic commands; scope what they are pointed at, and treat unverifiable findings as unverified per the skill contract.
- Output paths are fixed (`plans/`, `investigations/`, `runbooks/`), so runs write into the repository you invoke them from.
- The skills write plans for a human or weaker executor to apply; nothing is executed automatically, which is a safety feature but means the work still needs a follow-up step.

## Related

- [DevOps Claude Skills - CI/CD and Infrastructure Setup](/hermes/skills/catalog/devops-claude-skills-setup)
- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup)
- [Jorge Alves Agent Skills - Security Setup Guide](/hermes/skills/catalog/jorgealves-agent-skills-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `/audit` when you do not know which skill applies; it fans out and routes for you.
- Scope pre-merge reviews with the `branch` modifier so findings only cover what the branch changes.
- Ask for plans by number after a review; they land as self-contained files an executor can follow.
- Confirm cluster context, account and commit before trusting live evidence; the skills pin findings to a target.
- Secrets stay secret by design: the skills reference a credential's location and type but never reproduce its value.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
