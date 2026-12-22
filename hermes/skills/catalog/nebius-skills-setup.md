---
title: "Nebius Skills - AI Cloud Agent Skills Setup"
description: "nebius/skills: 1.7K combined installs across 14 listings; Nebius AI Cloud skills for GPU jobs, vLLM endpoints and capacity via the nebius CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nebius-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "cloud", "gpu", "nebius", "vllm"]
---

# Nebius Skills - Setup Guide

**Source:** [nebius/skills](https://www.skills.sh/nebius/skills) via skills.sh - 1.7K combined installs across 14 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 22 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-11, 14 skill directories under `skills/<name>/SKILL.md` with per-skill evals and plugin manifests (105 files).
**Category:** Cloud infrastructure / GPU compute
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 34 Pass, 5 Warn, 3 Fail.

Nebius Skills is the official Nebius AI Cloud agent skill set for researching the platform and operating cloud resources with the `nebius` CLI. One repo serves three channels: a Claude Code plugin marketplace, a Codex plugin marketplace, and a plain `skills/` tree for `npx skills`. The 14 listings cover GPU capacity and quotas, compute provisioning, serverless jobs and endpoints (including vLLM deployments), billing and pricing policies, and public-docs research.

The operational skills ship a three-tier safety model in prose and in the `allowed-tools` field: read commands run freely, gated writes require an explicit human confirmation, and destructive operations are refused outright and printed for a human to run. The docs skill needs no account or CLI; the rest require `nebius` CLI version 0.12.247 or newer (0.12.277 for the serverless skills).

## Installation

The documentation skill needs only web access. Operational skills need the `nebius` CLI (0.12.247 or newer; 0.12.277 for the `nebius-serverless-*` skills) with a configured profile.

Claude Code:

```
/plugin marketplace add nebius/skills
/plugin install nebius-cloud@nebius
```

Or non-interactively:

```bash
claude plugin marketplace add nebius/skills && claude plugin install nebius-cloud@nebius
```

Codex:

```bash
codex plugin marketplace add nebius/skills
```

Anything Agent Skills compatible:

```bash
npx skills add nebius/skills
```

As a last resort, copy `skills/*` into your agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nebius-public-docs | 131 | Answer questions about Nebius capabilities, configuration, versions and documented limits with source links. |
| nebius-billing | 126 | Price estimates and preemptible-VM pricing policies; "how much will this cost" and spot-price caps. |
| nebius-serverless-recipes | 124 | End-to-end playbooks: multi-GPU training, vLLM serving, batch fan-out, preemptible fine-tuning. |
| nebius-compute-inventory | 124 | Read-only inventory of instances, disks, GPU clusters, images and platforms. |
| nebius-serverless-troubleshooting | 123 | Diagnose stuck jobs and endpoints from states, logs and an error catalog. |
| nebius-serverless-jobs | 123 | Run containerized GPU and CPU batch jobs with dry-run, cost statement and timeouts. |
| nebius-serverless-endpoints | 123 | Deploy and manage inference endpoints (vLLM and other models) with smoke tests and cost guardrails. |
| nebius-cloud-basics | 123 | Foundation for the nebius CLI: profiles, parent-id, JSON output, paging and safety tiers. |
| nebius-compute-provision | 122 | Gated create and update of instances, disks, filesystems and GPU clusters. |
| nebius-capacity-quotas | 122 | GPU capacity advice and quota checks; "can I launch 8xB200" and reservation questions. |
| nebius-serverless-setup | 121 | Non-interactive auth and project bootstrap for agents and CI. |
| nebius-serverless-data-secrets | 121 | S3 volumes, env and registry secrets, and artifact egress for jobs and endpoints. |
| nebius-devlabs | 121 | Create and operate interactive GPU and CPU development environments. |
| nebius-api-debug | 112 | Debug failed nebius CLI, Terraform provider and SDK calls with Trace IDs and log dumps. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

The three-tier safety model is the standout. The skills encode read, gated-write and refuse tiers in both prose and the machine-readable `allowed-tools` field, so an agent can pre-approve reads while forcing a human stop before any provisioning, quota change or deletion. For anyone giving an agent cloud credentials, that pattern is directly copyable.

The portability story is also clean: one canonical `skills/` tree with a spec-conformant, vendor-neutral payload, plus marketplace manifests on top for Claude Code and Codex. That is a good reference for publishing one skill set to multiple hosts without forking content.

For builders doing GPU work, the coverage is concrete: capacity and quota checks, vLLM endpoint deployment, batch jobs with cost statements, and recipes for multi-GPU training. Each skill ships at least three eval scenarios, which is more rigor than most listings.

## Usage

| You say | What happens |
|---|---|
| "Can I launch 8xB200 in us-central1-b?" | `nebius-capacity-quotas` checks capacity advice and quota allowances. |
| "Deploy this model with vLLM" | `nebius-serverless-endpoints` creates an inference endpoint and runs a smoke test. |
| "Run this training job on an H100" | `nebius-serverless-jobs` launches a gated batch job with a cost statement. |
| "What is my GPU VM going to cost?" | `nebius-billing` estimates hourly and monthly prices and can cap a spot bid. |
| "List my running instances" | `nebius-compute-inventory` returns the read-only inventory. |
| "Why is my job stuck?" | `nebius-serverless-troubleshooting` diagnoses from states and bounded logs. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nebius/skills/main/skills/nebius-cloud-basics/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/nebius/skills/main/skills/nebius-serverless-jobs/SKILL.md | head -12
```

After installing, run `nebius version` to confirm you meet the 0.12.247 floor (0.12.277 for the serverless skills) and that a profile is configured.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nebius-public-docs | Pass | Pass | Pass |
| nebius-billing | Pass | Pass | Warn |
| nebius-serverless-recipes | Pass | Pass | Pass |
| nebius-compute-inventory | Pass | Pass | Warn |
| nebius-serverless-troubleshooting | Fail | Pass | Warn |
| nebius-serverless-jobs | Fail | Pass | Warn |
| nebius-serverless-endpoints | Pass | Pass | Warn |
| nebius-cloud-basics | Pass | Pass | Pass |
| nebius-compute-provision | Pass | Pass | Pass |
| nebius-capacity-quotas | Pass | Pass | Pass |
| nebius-serverless-setup | Pass | Pass | Pass |
| nebius-serverless-data-secrets | Pass | Pass | Pass |
| nebius-devlabs | Pass | Pass | Pass |
| nebius-api-debug | Fail | Pass | Pass |

The sample covers all 14 indexed listings, with 34 Pass, 5 Warn and 3 Fail. Three listings carry a Gen Agent Trust Hub Fail (`nebius-serverless-troubleshooting`, `nebius-serverless-jobs`, `nebius-api-debug`); Socket is Pass everywhere and the Warns sit on Snyk. The README is explicit that the tier model is prose, not a sandbox, so review every command an agent proposes before it runs.

## Limitations

- Snapshot data, verified 2026-12-21: 1,716 combined installs across 14 indexed listings; 22 GitHub stars; Apache-2.0 license; last pushed 2026-12-11. Counts drift over time.
- Skills encode command shapes verified against a specific `nebius` CLI version and drift as the CLI and platform change; docs and `nebius <command> --help` win over the skill on disagreement.
- The safety tiers are prose plus `allowed-tools`, not a sandbox; provisioning, quota changes and deletion still need human review.
- Documentation research needs web access, and operational skills need the `nebius` CLI with a configured profile.
- These are best-effort guidance, not official Nebius documentation.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pre-approve read commands via `allowed-tools` so inventory and capacity checks run without prompting, while writes stay gated.
- Use `--dry-run` on serverless jobs before spending money; the CLI enforces it from 0.12.277.
- Run `nebius update` first if the serverless skills complain about missing flags.
- For a team rollout, add the marketplace to a shared `settings.json` with `autoUpdate` so everyone tracks the same version.
- Report a security issue through the GitHub Security Advisory tab rather than a public issue.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
