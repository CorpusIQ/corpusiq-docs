---
title: "Kubernetes Skill - KubeShark K8s Best Practices Setup"
description: "lukasniessen/kubernetes-skill: 1.6K combined installs, failure-mode-first Kubernetes and Helm guidance for Claude Code and Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kubernetes-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "kubernetes", "helm", "kustomize", "devops"]
---

# Kubernetes Skill (KubeShark) - Setup Guide

**Source:** [lukasniessen/kubernetes-skill](https://www.skills.sh/lukasniessen/kubernetes-skill) via skills.sh - 1.6K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [lukasniessen/kubernetes-skill](https://github.com/lukasniessen/kubernetes-skill), 481 stars, MIT license, branch main, last pushed 2026-09-13, not archived. A single SKILL.md sits at the repo root, flanked by 26 focused reference files (six of them conditional platform references under references/conditional/) plus a docs/ site.

**Category:** Infrastructure - Kubernetes manifests, Helm charts and Kustomize overlays with a failure-mode-first workflow for Claude Code and Codex

**Quality Tier:** 🟢 Green. 1 of 1 skills sampled: 3 Pass, 0 Warn, 0 Fail verdicts across the three scanners. MIT license and the repository was pushed to in September 2026.

KubeShark (lukasniessen/kubernetes-skill) is a Kubernetes skill for Claude Code and Codex that targets LLM hallucination in Kubernetes work. Instead of dumping the Kubernetes docs at the agent, it wraps a compact seven-step failure-mode workflow around 26 focused reference files covering the six failure modes the author identifies - insecure workload defaults, resource starvation, network exposure, privilege sprawl, fragile rollouts and API drift - plus Helm, Kustomize, security hardening and validation.

The single indexed skill grounds its guidance in the official Kubernetes documentation, the NSA/CISA hardening guide, the OWASP Kubernetes Top 10, Pod Security Standards and the CIS Kubernetes Benchmark. Conditional Reference Retrieval (CRR) loads platform-specific references for EKS, GKE, AKS, OpenShift, GitOps controllers and observability stacks only when the task mentions them, keeping token use low on a plain Deployment review.

## Installation

Install from skills.sh or GitHub with the skills CLI:

```bash
npx skills add https://github.com/lukasniessen/kubernetes-skill --skill kubernetes-skill
```

Or clone directly into the Claude Code skills directory:

```bash
git clone https://github.com/LukasNiessen/kubernetes-skill.git ~/.claude/skills/kubernetes-skill
```

Claude Code auto-discovers skills in `~/.claude/skills/` with no restart. The README also documents a marketplace path:

```
/plugin marketplace add LukasNiessen/kubernetes-skill
/plugin install kubernetes-skill
```

For Codex there is no global skill system, so the README has you clone into the project and reference it from AGENTS.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kubernetes-skill | 1,641 | Failure-mode-first Kubernetes manifest, Helm and Kustomize authoring, review and hardening for Claude Code and Codex |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

KubeShark is built around a failure mode that matters: Kubernetes accepts most manifests without error and surfaces problems only at runtime. A Service with a mismatched selector, a NetworkPolicy with a mistyped label, or a removed API version all deploy "successfully" and fail later. The skill forces an agent through a diagnostic sequence before it generates anything - capture cluster context, identify the likely failure modes, load only the relevant references, propose fixes with risk controls, generate artifacts, validate, then deliver an output contract with assumptions, tradeoffs and rollback notes. That output contract is the most reusable part: every manifest response carries its assumptions and a rollback path, which makes the result auditable by a downstream agent or a human reviewer. The CRR design is also worth copying - platform depth stays out of context until a signal such as EKS, GKE, AKS, Argo CD or Prometheus actually fires, so common work stays cheap while platform-specific work stays accurate.

## Usage

| You say | What happens |
|---|---|
| "Review my deployment.yaml for security issues" | The skill runs the failure-mode workflow, loads security hardening, RBAC and NetworkPolicy references, and returns a validated, hardened manifest |
| "Create a production-ready Deployment with an Ingress and autoscaling" | Generates the manifest plus Ingress and autoscaling, with assumptions and rollback notes in the output contract |
| "Create a Helm chart for a PostgreSQL StatefulSet with backup CronJobs" | Produces a Helm chart following the helm-patterns reference with StatefulSet and CronJob guidance |
| "This is for EKS" | CRR loads references/conditional/eks-patterns.md for AWS identity, networking and storage specifics |
| "/kubernetes-skill Review my Deployment for RBAC issues" | Explicit invocation runs the same workflow with RBAC and privilege-sprawl references |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/lukasniessen/kubernetes-skill/main/SKILL.md
```

After a clone, confirm the reference files shipped:

```bash
ls ~/.claude/skills/kubernetes-skill/references/
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kubernetes-skill | Pass | Pass | Pass |

Across the 1 sampled skill there are 3 Pass, 0 Warn and 0 Fail cells.

## Limitations

- Snapshot data, verified 2026-12-03: 1,641 combined installs across 1 indexed listing; 481 GitHub stars; MIT license; last pushed 2026-09-13. Counts drift over time.
- The skill targets Kubernetes 1.25+ as its baseline; pre-1.25 deprecated APIs are flagged rather than treated as supported.
- It is reference guidance, not a cluster integration: it improves what an agent generates but does not itself apply manifests to a live cluster.
- As a single skill it covers manifest, Helm and Kustomize work but not full cluster operations or incident debugging end to end.

## Related

- [DevOps Skills - Field Guide Library Setup](/hermes/skills/catalog/devops-skills-setup)
- [Docker Agent Skills - Container Workflow Suite](/hermes/skills/catalog/docker-agent-skills-setup)
- [Terraform Skill - IaC Testing and Modules Setup](/hermes/skills/catalog/terraform-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke explicitly with /kubernetes-skill for the full seven-step workflow on high-risk changes.
- Ask naturally for routine reviews; the skill auto-activates on Kubernetes topics.
- Let CRR handle platform depth - mention EKS/GKE/AKS/OpenShift/GitOps only when the task actually targets them to keep token use low.
- Read the do-dont-patterns.md checklist before committing generated manifests.
- The references are plain Markdown, so they can be reused from any workflow, not just Claude Code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
