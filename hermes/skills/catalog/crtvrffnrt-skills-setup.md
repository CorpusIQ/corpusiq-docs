---
title: "crtvrffnrt Skills - Blue Team and Red Team Suite Setup"
description: "crtvrffnrt/skills: 1.7K combined installs across 33 listings; blue and red team skills for incident response, pentesting and security research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crtvrffnrt-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "pentesting", "incident response", "red team", "blue team"]
---

# crtvrffnrt Skills - Setup Guide

**Source:** [crtvrffnrt/skills](https://www.skills.sh/crtvrffnrt/skills) via skills.sh - 1.7K combined installs across 33 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-12-23, one skill per top-level folder (`<skill>/SKILL.md` with references, assets and scripts), 47 files.
**Category:** Cybersecurity (incident response, authorized penetration testing, security research)
**Quality Tier:** 🟡 Yellow. 20 of 33 sampled skills, 3 scanners each: 40 Pass, 20 Warn, 0 Fail.

crtvrffnrt/skills is a task-specific skill library for defensive incident response, authorized security assessment, penetration tests, Azure operations and security research workflows. It is the companion skill layer for the instruction profiles in crtvrffnrt/AGENTS.md, which set the operating posture while each skill provides the focused workflow, evidence standard and output shape for the current task. The skills can also be installed independently in any agent that supports the Agent Skills format.

The repository is organized around two work modes: incident-response skills for defensive Microsoft security investigations, and pentest skills for authorized assessments from reconnaissance through validation, exploit proof and final reporting. Several helper skills cover Azure and Microsoft 365 operations, Hack The Box labs, HackTricks lookup and CVE research. The intended pattern is one owner skill per phase, with supporting skills added only when they materially improve evidence quality or handle a phase transition.

## Installation

Install the skills into an Agent Skills-compatible runtime:

```bash
npx skills add crtvrffnrt/skills
```

For local development, clone the repository and point the agent runtime at the repository root or at individual skill directories. Install only the tools the active phase needs: the pentest skills are tool-aware rather than hard-bound, and the incident-response skills prefer Azure CLI and Microsoft Graph for Microsoft cloud investigations.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pentest-xss | 126 | Reflected, stored, DOM and blind XSS assessment with CSP and WAF bypass analysis and safe payload design. |
| pentest-exploit-execution-payload-control | 101 | Deterministic exploit execution and payload control from validated primitives with bounded impact proof. |
| pentest-web-application-logic-mapper | 100 | Spidering, crawling, hidden API discovery, workflow mapping and state-machine analysis with handoff targets. |
| pentest-hacktricks-finder | 98 | HackTricks technique and payload research, bypasses, prerequisites and edge cases across web, network and cloud. |
| pentest-business-logic-abuse | 98 | Workflow bypass, race condition, replay, quota abuse and unauthorized state transition testing. |
| pentest-recon-surface-analysis | 94 | Reconnaissance and attack-surface mapping for endpoint discovery, service enumeration and prioritized next tests. |
| pentest-evidence-structuring-report-synthesis | 92 | Evidence structuring, severity ranking, remediation guidance and final report synthesis for confirmed findings. |
| pentest-authentication-authorization-review | 91 | Authentication and authorization review for sessions, tokens, MFA, IDOR, BOLA, BFLA and privilege escalation. |
| pentest-input-protocol-manipulation | 88 | Injection, parser differential testing, request smuggling, method tampering and payload mutation. |
| pentest-outbound-interaction-oob-detection | 86 | SSRF callbacks, blind XSS beacons, XXE and webhook OOB validation with DNS and HTTP callback correlation. |
| pentest-cve-vulnerability-research-helper | 84 | CVE lookup, product and version applicability, exploit maturity, KEV and PoC status and source ranking. |
| pentest-gemini-az | 79 | Azure, Microsoft 365, Microsoft Graph and Entra ID operations through the current Azure CLI session. |
| pentest-gemini-sub-htb | 73 | Hack The Box, CTF and private lab workflows from recon to foothold and privilege escalation. |
| pentest-web-enumeration | 52 | Authorized web enumeration with fingerprinting, vhost discovery, crawling, API extraction and Nuclei triage. |
| pentest-osint-linkedin | 52 | Authenticated LinkedIn OSINT for people, company, role, certification and network-context research. |
| pentest-advanced-access-control-auditor | 52 | Focused authorization assessment for IDOR, BOLA, BFLA, RBAC, tenant isolation and privilege escalation. |

The remaining 17 indexed listings range from 1 to 50 installs.

## Why This Matters for Hermes Agents

Security work is exactly the domain where a Hermes agent needs the workflow, evidence standard and handoff discipline these skills encode, because the cost of a wrong claim is high. Each skill defines when it activates, what inputs it needs, what evidence proves a finding, and when to hand off to the next skill in the chain, so the agent does not freewheel through an assessment.

The safety boundaries are explicit and worth adopting: do not test without authorization, do not run destructive payloads unless scope permits, and preserve raw evidence before containment or cleanup. A skill like pentest-web-enumeration even spells out that scanner output is a lead until a direct request confirms it, and that technology detection needs two independent signals.

For builders, the routing model is the reusable part: a broad profile sets the operating posture, one owner skill handles the current phase, and supporting skills are added only when they materially improve evidence. That same discipline applies to any multi-phase agent workflow, not just security.

## Usage

| You say | What happens |
|---|---|
| "Map the attack surface of this target" | Loads pentest-recon-surface-analysis and inventories endpoints, services and trust boundaries. |
| "Enumerate this web app" | Loads pentest-web-enumeration and fingerprints, crawls and extracts routes and APIs with Nuclei triage. |
| "Test for XSS here" | Loads pentest-xss and maps sources to sinks, proving execution safely with minimal payloads. |
| "Confirm this blind SSRF" | Loads pentest-outbound-interaction-oob-detection and correlates a tokenized callback by path and timestamp. |
| "Prove this CVE applies to us" | Loads pentest-cve-vulnerability-research-helper and checks product, version and exploit maturity. |
| "Write up the assessment" | Loads pentest-evidence-structuring-report-synthesis and ranks findings with remediation guidance. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/crtvrffnrt/skills/main/pentest-xss/SKILL.md | head -5
curl -fsSL https://raw.githubusercontent.com/crtvrffnrt/skills/main/pentest-web-enumeration/SKILL.md | head -5
```

After installing, check the skills are present in the agent's skills directory and read each SKILL.md for its activation triggers and handoff criteria.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pentest-xss | Pass | Warn | Pass |
| pentest-exploit-execution-payload-control | Pass | Warn | Pass |
| pentest-web-application-logic-mapper | Pass | Warn | Pass |
| pentest-hacktricks-finder | Pass | Pass | Warn |
| pentest-business-logic-abuse | Pass | Pass | Pass |
| pentest-recon-surface-analysis | Pass | Warn | Pass |
| pentest-evidence-structuring-report-synthesis | Pass | Pass | Pass |
| pentest-authentication-authorization-review | Pass | Warn | Pass |
| pentest-input-protocol-manipulation | Pass | Pass | Pass |
| pentest-outbound-interaction-oob-detection | Pass | Pass | Warn |
| pentest-cve-vulnerability-research-helper | Pass | Pass | Warn |
| pentest-gemini-az | Pass | Pass | Warn |
| pentest-gemini-sub-htb | Pass | Warn | Warn |
| pentest-web-enumeration | Pass | Warn | Pass |
| pentest-osint-linkedin | Pass | Warn | Warn |
| pentest-advanced-access-control-auditor | Pass | Warn | Pass |
| pentest-cve-reverse-engineer | Pass | Warn | Warn |
| pentest-shodan-helper | Pass | Warn | Pass |
| incident-response-bec | Pass | Pass | Pass |
| incident-response-main | Pass | Warn | Warn |

The sample covers 20 of 33 indexed listings, with 40 Pass, 20 Warn and 0 Fail across the three scanners. No Fail verdicts appear; the Warn cells concentrate on the Socket and Snyk scanners. The other 13 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 1,725 combined installs across 33 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2026-12-23. Counts drift over time.
- Only 20 of the 33 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The install index outruns the tree: pentest-htb-lab-specialist, ib_trade-osint, ib_trade-analysis, ib_trade-execution, ms-incident-response and cloudflare-api-helper carry install counts but have no matching directory in the current tree, and the index lists vectorcraft-live-edit where the tree has vectorcraft-edit. All sit below the 52-install table cutoff.
- The pentest skills require explicit authorization and are not meant for systems without it; several depend on tools like interactsh-client, ffuf, Nuclei and an active Azure CLI login.
- The repo has no top-level LICENSE file, so treat it as unlicensed community code pending your own review.

## Related

- [Strix Security Skills - Autonomous Pentesting Suite Setup](/hermes/skills/catalog/strix-security-skills-setup)
- [Shannon Skill - Autonomous AI Pentesting Setup](/hermes/skills/catalog/shannon-skills-setup)
- [Cybersecurity Skills - 42 Audit and Pentest Skills](/hermes/skills/catalog/briiirussell-cybersecurity-skills-setup)
- [Supabase Pentest Skills - 24-Skill Audit Suite](/hermes/skills/catalog/supabase-pentest-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use one owner skill per phase and add supporting skills only when they improve evidence quality or handle a phase transition.
- Pair the skills with the matching crtvrffnrt/AGENTS.md profile so the posture and the task workflow stay consistent.
- Load pentest-web-enumeration for active HTTP(S) gathering only after broad recon hands over concrete targets.
- Treat scanner output as a lead, not a finding: confirm each high-impact match with a direct request and a control.
- Install only the tools the current phase needs; missing helpers should not stop the investigation, just get documented.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
