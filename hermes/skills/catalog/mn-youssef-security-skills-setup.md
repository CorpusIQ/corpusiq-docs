---
title: "Security Skills - Defensive Testing and Hardening Setup"
description: "mn-youssef/security-skills: 1.5K combined installs across 16 listings; defensive skills to test and harden apps you own or are authorized to test."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mn-youssef-security-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "security", "pentest", "hardening"]
---

# Security Skills - Setup Guide

**Source:** [mn-youssef/security-skills](https://www.skills.sh/mn-youssef/security-skills) via skills.sh - 1.5K combined installs across 16 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 49 stars, MIT license, `master` branch, last pushed 2026-06-12, 16 skills each at `skills/<name>/SKILL.md` with a `references/` folder (39 files).
**Category:** Security testing / hardening
**Quality Tier:** 🟠 Orange. 16 of 16 sampled skills, 3 scanners each: 25 Pass, 18 Warn, 5 Fail.

Security Skills is a portable set of defensive security skills for testing and hardening an application you own or are authorized to test. It applies attacker thinking (red team) to find vulnerabilities, then guides you to fix them (blue team), following a lifecycle from reconnaissance through planning, finding, exploiting, fixing and reporting.

The 16 skills split into an orchestrator (`security-testing`), reconnaissance and planning (`recon-and-osint`, `threat-modeling`), static review (`security-code-audit`), an execution harness (`active-pentest`) with nine deep-dive specialist skills, a fix skill (`security-hardening`) and a reporting skill (`pentest-reporting`). Each skill carries a `references/` file with attack playbooks and recipes.

## Installation

This repo is packaged as a skills plugin. Install with the skills CLI:

```bash
npx skills add mn-youssef/security-skills
```

In Claude Code, add the plugin marketplace and install:

```text
/plugin marketplace add mn-youssef/security-skills
/plugin install security@security-skills
```

The manifest points at `./skills/`, so all 16 install together. To install manually, copy any directory from `skills/` into your agent's skills path, for example `~/.claude/skills/` or `.claude/skills/`; the frontmatter `name` and `description` are the standard fields.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threat-modeling | 235 | Map an application's attack surface, enumerate trust boundaries and rank what to test first before auditing code or running tools. |
| access-control-testing | 167 | Test IDOR/BOLA, horizontal and vertical privilege escalation, multi-tenant isolation, forced browsing and mass assignment. |
| vulnerability-chaining | 152 | Combine multiple low/medium findings into realistic end-to-end attack paths and one critical-impact exploit chain. |
| security-hardening | 146 | Fix a finding with secure-coding patterns and verify the fix actually closes it. |
| api-security-testing | 120 | Test REST, GraphQL, gRPC and WebSocket APIs against the OWASP API Security Top 10. |
| security-code-audit | 104 | Read source for OWASP Top 10 vulnerabilities across frontend, backend and database, producing a findings register. |
| authentication-testing | 93 | Test login, sessions, password reset, OAuth/OIDC/SAML/SSO, MFA and JWTs for account-takeover weaknesses. |
| pentest-reporting | 66 | Score findings with CVSS, write reproduction and impact, prioritize remediation and track retests to closure. |
| security-testing | 55 | Orchestrator entry point: confirm authorization and route to threat model, code audit, active test or hardening. |
| secrets-management-audit | 55 | Hunt exposed keys, tokens and passwords in source, git history, binaries, logs, config and CI. |
| file-upload-and-ssrf | 54 | Test file-upload bypasses, SSRF to cloud metadata and internal services, and insecure deserialization. |
| business-logic-testing | 54 | Test workflow, pricing and race-condition flaws that scanners cannot find. |
| client-side-exploitation | 53 | Test DOM XSS, CSP bypass, CORS misconfiguration, postMessage abuse, prototype pollution, smuggling and cache poisoning. |
| recon-and-osint | 52 | Discover subdomains, hosts, endpoints, technologies, exposed services and leaked secrets to map the attack surface. |
| active-pentest | 50 | Run safe, non-destructive tests against a running app you own, capturing standardized proof-of-concept evidence. |
| injection-testing | 49 | Confirm SQL/NoSQL, command, SSTI, XXE, LDAP/XPath and CRLF injection on a running app. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

Security testing is one of the few agent tasks where a wrong or destructive action has real legal and business consequences, so the ordering and authorization discipline here matters as much as the techniques. The suite routes every request through an authorization gate and scopes `active-pentest` to your own lab or staging, avoiding destructive and denial-of-service techniques.

The reference-driven layout is well suited to agents: each skill is a thin instruction layer pointing at a `references/` playbook of attack patterns and recipes, so the agent loads the right recipe on demand instead of carrying a wall of exploit text in context. Builders wiring their own security agents will find that pattern directly reusable.

The fix side is what makes it a complete loop rather than a scanner: findings flow into `security-hardening` for a corrected pattern and a re-test, then into `pentest-reporting` for CVSS scoring and closure tracking. A Hermes agent that only finds vulnerabilities without closing them leaves the work half done.

## Usage

| You say | What happens |
|---|---|
| "Security-test this app I own" | `security-testing` confirms authorization and routes you to the right phase of the lifecycle. |
| "What is actually exposed on our domain?" | `recon-and-osint` discovers subdomains, hosts, endpoints and leaked secrets to map the real attack surface. |
| "Find vulnerabilities in this codebase" | `security-code-audit` reads the source and produces a findings register with severity and file:line. |
| "Run the tests safely on my staging app" | `active-pentest` executes non-destructive checks and captures standardized proof-of-concept evidence. |
| "Can one user reach another user's data?" | `access-control-testing` checks IDOR/BOLA and privilege escalation. |
| "Fix this finding the right way" | `security-hardening` applies a secure-coding fix and re-tests to confirm it closes the issue. |
| "Score and write up these findings" | `pentest-reporting` applies CVSS and produces an actionable report with retest tracking. |

## Verification

Confirm a skill exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mn-youssef/security-skills/master/skills/threat-modeling/SKILL.md | head -12
```

After installing, confirm all 16 skill directories are present in your agent's skills path. Start with `security-testing` to confirm the authorization gate and routing behave as documented, then invoke one phase skill directly.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threat-modeling | Pass | Pass | Pass |
| access-control-testing | Pass | Warn | Warn |
| vulnerability-chaining | Pass | Warn | Warn |
| security-hardening | Pass | Pass | Pass |
| api-security-testing | Pass | Warn | Fail |
| security-code-audit | Pass | Pass | Pass |
| authentication-testing | Pass | Warn | Fail |
| pentest-reporting | Pass | Pass | Pass |
| security-testing | Pass | Warn | Warn |
| secrets-management-audit | Pass | Pass | Warn |
| file-upload-and-ssrf | Pass | Fail | Fail |
| business-logic-testing | Pass | Warn | Warn |
| client-side-exploitation | Pass | Warn | Fail |
| recon-and-osint | Pass | Warn | Warn |
| active-pentest | Pass | Warn | Warn |
| injection-testing | Pass | Warn | Warn |

The sample covers all 16 indexed listings: 25 Pass, 18 Warn and 5 Fail verdicts across the three scanners. Every skill carries a Pass on the Gen Agent Trust Hub, while Socket and Snyk are heavier on Warn and Fail for the offensive skills (`api-security-testing`, `authentication-testing`, `file-upload-and-ssrf`, `client-side-exploitation`). These skills hold attack recipes, so review the reference files and respect the authorization boundary before running them.

## Limitations

- Snapshot data, verified 2026-12-21: 1,505 combined installs across 16 indexed listings; 49 GitHub stars; MIT license; last pushed 2026-06-12. Counts drift over time.
- Unauthorized testing is illegal in most jurisdictions; every skill is scoped to systems you own or have written authorization to test, and `active-pentest` avoids destructive and DoS techniques.
- The reference files carry attacker playbooks that double as misuse instructions, which is why several Snyk and Socket verdicts land on Warn or Fail.
- The skills are guidance and recipes, not a scanner: they assume an agent that can reason about findings, and they do not replace a human triage before shipping a fix.
- The repo has not been pushed since mid-2026, so treat the guidance as current practice but re-check the OWASP references it cites.

## Related

- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [Transilience Community Tools - Security Skills Setup](/hermes/skills/catalog/communitytools-setup)
- [Google Tag Manager Automation - Setup Guide](/hermes/skills/catalog/aimonk2025-google-tag-manager-automation-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always start with `security-testing` (or `threat-modeling`) so the assessment is ranked by risk instead of ad hoc.
- Feed the threat model with real targets from `recon-and-osint` rather than assumed ones.
- Run `security-code-audit` before `active-pentest` so the dynamic tests confirm what static review already flagged.
- Have `security-hardening` re-test every fix before you mark a finding closed.
- Keep `pentest-reporting` in the loop from the first finding so severity and reproduction are captured as you go, not reconstructed at the end.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
