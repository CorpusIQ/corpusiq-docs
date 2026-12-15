---
title: "OCI Agent Skills - Oracle Cloud Infrastructure Setup"
description: "Setup guide for acedergren/oci-agent-skills: 2.8K combined installs across 22 listings; Oracle Cloud compute, networking, IAM and FinOps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/acedergren-oci-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "oracle cloud", "oci", "cloud infrastructure"]
---

# OCI Agent Skills - Setup Guide

**Source:** [acedergren/oci-agent-skills](https://www.skills.sh/acedergren/oci-agent-skills) via skills.sh - 2.8K combined installs across 22 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 22 stars, MIT license, `main` branch, last pushed 2026-04-24. Each skill is a `skills/<name>/SKILL.md` with a `references/` directory; the README is marked DEPRECATED and points installs to acedergren/agentic-tools.

**Category:** Oracle Cloud Infrastructure operations

**Quality Tier:** 🟢 Green. 20 of 20 sampled skills, 3 scanners each: 39 Pass, 0 Warn, 0 Fail.

acedergren/oci-agent-skills is a community-maintained suite of 13 Oracle Cloud Infrastructure (OCI) specialist skills plus an OCI Cloud Architect agent that coordinates multi-service work. It covers compute, networking, databases, Oracle DBA operations, monitoring, secrets management, GenAI, IAM, infrastructure as code, FinOps, Landing Zones, and OCI Events, with the stated goal of compensating for limited OCI knowledge in coding-agent training data.

The repository is explicitly not an official Oracle product. Each skill carries OCI CLI command references, Python SDK examples, and OCI-specific anti-patterns rather than generic tutorials. Note up front: the README marks the repository DEPRECATED, consolidated into acedergren/agentic-tools, and says it will no longer be updated.

## Installation

The README now directs new installs to the consolidated repository:

```bash
npx skills add acedergren/agentic-tools --all -g -y
```

The original install for this repository, still listed on skills.sh:

```bash
npx skills add acedergren/oci-agent-skills
```

Claude Code marketplace:

```
/plugin marketplace add acedergren/oci-agent-skills
/plugin install oci-agent-skills
```

Manual install: clone the repository into `~/.claude/plugins/oci-agent-skills` and restart Claude Code. Each skill ships a `references/` directory with full CLI command references and anti-pattern notes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| monitoring-operations | 1,381 | Set up metrics, alarms, and logs and troubleshoot missing data in OCI Monitoring. |
| oracle-dba | 153 | Manage Oracle Autonomous Database, tune performance, and plan HA/DR. |
| networking-management | 137 | Design OCI networks, troubleshoot connectivity, and configure VCN security. |
| best-practices | 128 | Architect OCI solutions and avoid anti-patterns when migrating or designing. |
| compute-management | 125 | Launch and troubleshoot OCI compute instances and manage their lifecycle. |
| database-management | 115 | Create Autonomous Databases and resolve connection and clone issues. |
| infrastructure-as-code | 113 | Write Terraform for OCI and manage state and Resource Manager stacks. |
| finops-cost-optimization | 113 | Find hidden OCI cost traps and plan budgets and right-sizing. |
| iam-identity-management | 111 | Write IAM policies and troubleshoot permission-denied errors. |
| secrets-management | 106 | Store credentials in OCI Vault and implement secret rotation. |
| genai-services | 103 | Call OCI GenAI inference APIs and manage tokens and sensitive data. |
| landing-zones | 97 | Design multi-tenant OCI environments and compartment hierarchies. |
| oci-events | 93 | Set up event-driven automation with CloudEvents rules and Functions. |

The remaining 10 indexed listings each show 1 install; they are older display-name duplicates of the core skills.

## Why This Matters for Hermes Agents

OCI is underrepresented in coding-agent training data, so a curated reference of exact CLI commands and OCI-specific gotchas is genuinely useful for an agent that has to operate the cloud. These skills are anti-pattern-heavy: each one documents real OCI traps such as VCN CIDR immutability, boot volume cost surprises, and reserved IP egress charges, which is more actionable than a generic service overview.

The Cloud Architect agent adds a cross-service layer, coordinating designs that span compute, networking, database, IAM, and monitoring for a three-tier app or a disaster recovery setup. For a Hermes agent steering infrastructure, that is the difference between single-service commands and an end-to-end architecture.

The main caveat is maintenance: the repository is deprecated in favor of acedergren/agentic-tools, so the skills are stable but no longer evolving. Treat them as a reference library and install the successor for new work.

## Usage

| You say | What happens |
|---|---|
| "Launch an OCI compute instance for a web server" | compute-management guides the launch and flags capacity and shape issues. |
| "Create a VCN with public and private subnets" | networking-management plans the CIDR and gateway setup. |
| "My ADB queries are slow" | oracle-dba walks through SQL_ID debugging and scaling decisions. |
| "Store my API key securely" | secrets-management sets up an OCI Vault and shows the retrieval command. |
| "Write an IAM policy for developers" | iam-identity-management drafts the policy and checks least privilege. |
| "Show my top spending services" | finops-cost-optimization finds idle resources and cost traps. |

## Verification

Probe one shipped skill on the `main` branch (returns 200):

```bash
curl -fsSL https://raw.githubusercontent.com/acedergren/oci-agent-skills/main/skills/compute-management/SKILL.md | head -12
```

Each skill is self-contained under `skills/<name>/` with a SKILL.md and a `references/` directory. Confirm the OCI CLI is configured (`oci setup config`) before relying on the commands the skills emit.

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| monitoring-operations | Pass | Pass | Pass |
| oracle-dba | Pass | Pass | Pass |
| networking-management | Pass | Pass | Pass |
| best-practices | Pass | Pass | Pass |
| compute-management | Pass | Pass | Pass |
| database-management | Pass | Pass | Pass |
| infrastructure-as-code | Pass | Pass | Pass |
| finops-cost-optimization | Pass | Pass | Pass |
| iam-identity-management | Pass | Pass | Pass |
| secrets-management | Pass | Pass | Pass |
| genai-services | Pass | Pass | Pass |
| landing-zones | Pass | Pass | Pass |
| oci-events | Pass | Pass | Pass |
| OCI Vault and Secrets Management | not parsed | not parsed | not parsed |
| OCI Networking Management | not parsed | not parsed | not parsed |
| OCI Monitoring and Observability | not parsed | not parsed | not parsed |
| OCI Infrastructure as Code | not parsed | not parsed | not parsed |
| OCI IAM and Identity Management | not parsed | not parsed | not parsed |
| OCI Generative AI Services | not parsed | not parsed | not parsed |
| OCI Database Management | not parsed | not parsed | not parsed |

The sample covers 20 of 22 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 2,784 combined installs across 22 indexed listings; 22 GitHub stars; MIT; last pushed 2026-04-24. Counts drift over time.
- The repository is DEPRECATED: the README consolidates it into acedergren/agentic-tools and states it will no longer be updated. Prefer the consolidated repository for new installs.
- This is a community project, not an official Oracle product, as the README states.
- 10 of the 22 indexed listings are longer display-name variants of the 13 core skills, each at 1 install, and their security cells read "not parsed".
- Install counts are modest outside the monitoring-operations lead (1,381); the other core skills range from 93 to 153 installs.

## Related

- [AWS Agent Skills - Per-Service Cloud Engineering Setup](/hermes/skills/catalog/aws-agent-skills-setup)
- [Sealos Skills - Kubernetes Cloud OS Deployment Setup](/hermes/skills/catalog/sealos-skills-setup)
- [Prowler AI Skills - Cloud Security Dev Suite Setup](/hermes/skills/catalog/prowler-cloud-prowler-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install from acedergren/agentic-tools rather than this deprecated repository.
- Read each skill's `references/` directory for the full CLI command set and anti-pattern notes.
- Configure the OCI CLI first (`oci setup config`) so the commands the skills emit actually run.
- Name the OCI service explicitly (compute, networking, database) to get the matching skill to activate.
- Treat it as a reference library, not a live product: the repository has not been updated since April 2026.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
