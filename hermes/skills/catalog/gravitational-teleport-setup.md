---
title: "Teleport Agent Skills - Infrastructure Access Review Setup"
description: "gravitational/teleport: 1.0K combined installs across 7 listings; access-review, session-audit and discovery skills for infrastructure security."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gravitational-teleport-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "security", "access review", "audit", "infrastructure"]
---

# Teleport Agent Skills - Setup Guide

**Source:** [gravitational/teleport](https://www.skills.sh/gravitational/teleport) via skills.sh - 1.0K combined installs across 7 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 21,214 stars, AGPL-3.0 license, `master` branch, last pushed 2026-12-11, 6 access skills at `skills/teleport-*/SKILL.md` plus `flaky-test` under `.claude/skills/` (15,152 files total).
**Category:** Infrastructure security / access review
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 15 Pass, 6 Warn, 0 Fail.

Teleport is an identity-aware access proxy that issues short-lived certificates instead of long-lived keys, with single sign-on, session recording and just-in-time access requests. These skills teach an agent to operate the compliance side of that platform: access list review, session recording audit, identity investigation and cloud auto-discovery.

The six teleport skills orbit the `tctl` CLI and its access_path query language, turning audit and recertification workflows into repeatable procedures. A seventh skill, flaky-test, is an internal Go testing helper that lives under `.claude/skills/`.

## Installation

The repo README is the Teleport platform README and carries no `npx skills` line; it documents deploying the Teleport cluster itself. The skills.sh listing command is:

```bash
npx skills add gravitational/teleport
```

The skills are plain SKILL.md files at `skills/teleport-*/SKILL.md` (and `.claude/skills/flaky-test/SKILL.md`), so drop them into any SKILL.md-capable agent's skills directory. The access skills assume a running Teleport cluster and a configured `tctl`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| teleport-acl-review | 148 | Review access lists due for audit and recertify ACLs. |
| teleport-discovery | 146 | Configure auto-discovery for AWS EC2, AWS EKS and Azure VMs. |
| teleport-session-review | 144 | Review recorded sessions for SOC triage, compliance and threat hunting. |
| teleport-investigate | 144 | Investigate identity and resource activity with tctl investigate. |
| teleport-access-review | 140 | Review who can reach which resources and whether access is used. |
| teleport-acl-lifecycle | 132 | Create, update and retire access lists with tctl. |
| flaky-test | 116 | Investigate, troubleshoot and fix a flaky Go test. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Access review and session audit are compliance work that has been hard to hand to an agent because the tooling is specialized. These skills compress that tooling into procedures: the access_path query language for "who can reach this database", `tctl investigate` filter semantics for activity, and the workflow for recertifying access lists.

For a security-minded builder, this is a rare example of an infrastructure vendor shipping agent skills for the audit side of its own platform, not just the provisioning side. An agent that can answer "who ran sudo on prod this week" or "which access lists need review" turns a manual SOC chore into a query.

The skills assume a live cluster, so they are most useful to teams that already run Teleport and want their agents to do the compliance legwork with the same CLI a human operator would use.

## Usage

| You say | What happens |
|---|---|
| "Review which access lists need attention" | teleport-acl-review finds lists due for recertification. |
| "Who can reach this database?" | teleport-access-review runs an access_path query and lists grants. |
| "What happened in session 12345?" | teleport-session-review locates and summarizes the recording. |
| "Give alice access to the prod servers" | teleport-acl-lifecycle creates or updates an access list. |
| "Investigate this user's activity" | teleport-investigate runs a facet-first tctl investigate query. |
| "Why isn't this AWS VM enrolling?" | teleport-discovery checks discovery Terraform and enrollment status. |

## Verification

Confirm skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gravitational/teleport/master/skills/teleport-acl-review/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/gravitational/teleport/master/.claude/skills/flaky-test/SKILL.md | head -12
```

After installing, confirm `tctl` is authenticated against your cluster before running any access-review or investigate command.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| teleport-acl-review | Pass | Pass | Warn |
| teleport-discovery | Pass | Pass | Warn |
| teleport-session-review | Pass | Pass | Warn |
| teleport-investigate | Pass | Pass | Warn |
| teleport-access-review | Pass | Pass | Warn |
| teleport-acl-lifecycle | Pass | Pass | Warn |
| flaky-test | Pass | Pass | Pass |

The sample covers 7 of 7 indexed listings: 15 Pass, 6 Warn and 0 Fail verdicts. All six Warns are Snyk results on the teleport access skills; flaky-test is clean on every scanner. Read the security pages before letting an agent run tctl against a production cluster.

## Limitations

- Snapshot data, verified 2026-12-20: 970 combined installs across 7 indexed listings; 21,214 GitHub stars; AGPL-3.0 license; last pushed 2026-12-11. Counts drift over time.
- The repo uses a `master` branch, not `main`; keep `master` in every raw URL and fetch.
- The license is AGPL-3.0, a copyleft license; review its terms before redistributing derived skills.
- The skills are a tiny slice of a large platform repo (15,152 files); the README documents Teleport itself, not the skills.
- Six of seven skills carry a Snyk Warn verdict, and the access skills assume a live Teleport cluster and authenticated tctl.

## Related

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Research Paper Lifecycle Skills - Academic Writing Setup](/hermes/skills/catalog/research-paper-lifecycle-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Authenticate tctl against your cluster first; every access-review and investigate skill depends on it.
- Use facet-only `tctl investigate` queries for fast exploration before constructing a full Lucene query.
- Combine teleport-access-review with teleport-investigate to find dormant standing privileges and then prove whether they are used.
- Keep `master` in the branch for any raw fetch; the repo does not use `main`.
- For compliance reviews, run teleport-acl-review on a schedule and follow up on its findings rather than auditing ad hoc.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
