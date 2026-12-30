---
title: "Aegis Skills - Defensive Security Audit Suite Setup"
description: "as-foss/aegis-skills: 2.4K combined installs across 40 listings; defensive security skills that audit code, Linux servers and infrastructure."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/as-foss-aegis-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "security audit", "defensive security", "hardening"]
---

# Aegis Skills - Setup Guide

**Source:** [as-foss/aegis-skills](https://www.skills.sh/as-foss/aegis-skills) via skills.sh - 2.4K combined installs across 40 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 19 stars, Apache-2.0 license, `master` branch, last pushed 2026-08-26, 40 check modules under `skills/code/`, `skills/server/` and `skills/operations/`, one `SKILL.md` per module plus references, 148 files.
**Category:** Defensive security audit and hardening (code, Linux server and infrastructure review)
**Quality Tier:** 🟡 Yellow. 20 of 40 sampled skills, 3 scanners each: 51 Pass, 9 Warn, 0 Fail.

AS-FOSS/aegis-skills is a reusable defensive security audit skillset that any coding agent can run, from top-tier models down to basic file-reading assistants. The 40 check modules are organized under three orchestrators - SKILL-CODE.md (code and application audits), SKILL-SERVER.md (Linux server audits) and SKILL-OPERATIONS.md (detection and response) - and every module writes a standardized finding report with proof and a proposed fix.

The suite targets solo developers and small teams protecting their own internet-facing services. It needs nothing to install and no accounts, just bash, grep (ripgrep recommended), find and standard Unix tooling. Audit output is structured: a target profile, a resumable progress ledger, a summary with chained attack paths, and per-finding files carrying severity and CVSS vectors.

## Installation

Install all 40 modules with the skills CLI, or pick modules by slug:

```bash
npx skills add AS-FOSS/aegis-skills
npx skills add AS-FOSS/aegis-skills -s injection -s AUTHN
```

Claude Code users can install it as a plugin instead:

```text
/plugin marketplace add AS-FOSS/aegis-skills
/plugin install aegis@aegis
```

The three orchestrator files stay at the repository root as entry-point documents; read them in the agent chat rather than installing them. Each module follows the agentskills.io format (`<name>/SKILL.md`), so the kit also installs into OpenCode, Cursor, Codex, Windsurf and 40+ compatible agents.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| aegis-api-token-security | 407 | API-token lifecycle from design through leak response. |
| aegis-api-security | 299 | Mass assignment, missing rate limits and GraphQL/gRPC gaps. |
| aegis-authz-access-control | 275 | IDOR/BOLA, privilege escalation and tenant isolation. |
| aegis-tls-proxy | 228 | Reverse proxy hardening, modern TLS and admin-path shielding. |
| aegis-firewall-edge | 170 | Default-deny firewall, egress filtering, fail2ban and docker bypass. |
| aegis-vulnerability-management-process | 86 | Prioritization, SLAs, exception register and metrics cadence. |
| aegis-blue-team-detection | 44 | Detection coverage per class, alert thresholds and purple-team replay. |
| aegis-secrets-data-exposure | 40 | Hardcoded credentials, secret sprawl and PII/log exposure. |
| aegis-configuration-hardening | 40 | Debug/prod confusion, CORS, headers and IaC misconfig. |
| aegis-cloudflared-tunnel-hardening | 39 | Tunnel token protection, ingress precision and origin isolation. |
| aegis-oauth-sso | 34 | OAuth/OIDC/SAML flows, PKCE and redirect validation. |
| aegis-authn-session | 33 | Login flaws, session management and JWT/MFA/reset weaknesses. |
| aegis-cloud-iam | 32 | Cloud IAM misconfig from Terraform/IaC, trust policies and public buckets. |
| aegis-service-sandboxing | 31 | systemd sandboxing, seccomp/AppArmor and docker.sock risks. |
| aegis-logging-monitoring | 31 | journald/auditd/rsyslog integrity and alert wiring. |
| aegis-incident-response-lifecycle | 31 | Response playbooks, containment scenarios and a tabletop kit. |

The remaining 24 indexed listings range from 21 to 30 installs.

## Why This Matters for Hermes Agents

Security audits are a strong fit for agents because they are long, checklist-heavy and easy to do badly. This skillset turns the review into a deterministic contract: read-only recon first, findings with quoted file:line evidence, and a lookup-table severity rubric, so a weak model following the letter of a module still produces a complete and honest audit instead of improvising commands.

The cheap-before-expensive structure matters for builders on a budget. The sweep scripts pull the same set of facts from a host every time (listeners, firewall state, config keys, secrets on disk) and change nothing, so an agent interprets captured output rather than inventing commands, which is where weak models drift.

The skillset also bakes in guardrails an agent should honor: an authorization gate that refuses targets the user does not own, a redaction rule that keeps secret values out of reports, and a read-only default where applying fixes is a separate, explicitly requested phase.

## Usage

| You say | What happens |
|---|---|
| "Audit my codebase for security bugs" | Reads SKILL-CODE.md, dispatches the applicable code modules and writes findings under security-audit/<run-id>/. |
| "Audit my server over SSH" | Reads SKILL-SERVER.md, maps exposure first, runs hardening checks and ends in a prioritized checklist. |
| "Collect evidence before the server audit" | Runs the tools/run-all-sweeps.sh sweeps on the host and hands back plain-text reports for the agent to interpret. |
| "Review my OAuth/SSO flow" | Loads aegis-oauth-sso and walks the OAuth/OIDC/SAML flow, PKCE and redirect validation. |
| "Find hardcoded secrets in my repo" | Loads aegis-secrets-data-exposure and flags credential sprawl and PII/log exposure with proof. |
| "Harden my reverse proxy and TLS" | Loads aegis-tls-proxy and returns reverse proxy hardening, modern TLS and admin-path shielding checks. |

## Verification

Confirm two module files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AS-FOSS/aegis-skills/master/skills/code/api-security/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/AS-FOSS/aegis-skills/master/skills/server/tls-proxy/SKILL.md | head -12
```

After installing, confirm the modules are present in the agent's skills directory and read the SKILL-CODE.md registry for trigger conditions and priorities.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| aegis-api-token-security | Warn | Pass | Pass |
| aegis-api-security | Pass | Warn | Pass |
| aegis-authz-access-control | Pass | Warn | Pass |
| aegis-tls-proxy | Pass | Pass | Pass |
| aegis-firewall-edge | Pass | Pass | Pass |
| aegis-vulnerability-management-process | Pass | Pass | Pass |
| aegis-blue-team-detection | Pass | Pass | Pass |
| aegis-secrets-data-exposure | Pass | Pass | Pass |
| aegis-configuration-hardening | Pass | Pass | Pass |
| aegis-cloudflared-tunnel-hardening | Pass | Pass | Pass |
| aegis-oauth-sso | Pass | Warn | Pass |
| aegis-authn-session | Pass | Warn | Pass |
| aegis-cloud-iam | Pass | Pass | Pass |
| aegis-service-sandboxing | Pass | Warn | Pass |
| aegis-logging-monitoring | Pass | Pass | Pass |
| aegis-incident-response-lifecycle | Warn | Pass | Pass |
| aegis-ssrf-url-security | Pass | Warn | Pass |
| aegis-linux-baseline | Pass | Pass | Pass |
| aegis-http-protocol | Pass | Warn | Pass |
| aegis-db-server-hardening | Pass | Pass | Pass |

The sample covers 20 of 40 indexed listings with 51 Pass, 9 Warn and 0 Fail across the three scanners. The 9 Warn cells land on Gen Agent Trust Hub (aegis-api-token-security and aegis-incident-response-lifecycle) and Socket (the other seven); no scanner returned a Fail. The other 20 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-30: 2,435 combined installs across 40 indexed listings; 19 GitHub stars; Apache-2.0; last pushed 2026-08-26. Counts drift over time.
- Only 20 of the 40 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Listing names carry an `aegis-` prefix that does not always match the tree directory (for example `aegis-vulnerability-management-process` maps to `skills/operations/vuln-mgmt-process/`), so resolve a listing to its folder before reading its SKILL.md.
- Server audits need SSH/read access to the host; root gives fuller fidelity but unprivileged still works.
- The sweep scripts are bash and coreutils only and skip tools that are not installed.

## Related

- [CrowdSec Skill - Security Operations Suite Setup](/hermes/skills/catalog/crowdsecurity-crowdsec-skill-setup)
- [UnitOneAI Security Skills - Security Review Suite Setup](/hermes/skills/catalog/unitoneai-securityskills-setup)
- [SlowMist Agent Security - Agent Security Review Setup](/hermes/skills/catalog/slowmist-slowmist-agent-security-setup)
- [Security Skills - Defensive Testing and Hardening Setup](/hermes/skills/catalog/mn-youssef-security-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one module at a time with `-s <slug>`; a short skill list loads faster and routes more reliably.
- Run the evidence sweeps first so the agent interprets captured output instead of inventing commands.
- Give the agent explicit authorization and scope ("static analysis only") so the built-in authorization gate does not refuse the target.
- Keep applying fixes a separate phase; the read-only default is what keeps the audit reviewable.
- Treat a Warn verdict on Gen Agent Trust Hub or Socket as a prompt to read that module before you let it run unattended.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
