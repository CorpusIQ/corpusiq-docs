---
title: "UnitOneAI Security Skills - Security Review Suite Setup"
description: "unitoneai/securityskills: 6.3K combined installs across 50 listings; framework-grounded security review skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/unitoneai-securityskills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "appsec", "security review", "owasp", "nist"]
---

# UnitOneAI Security Skills - Setup Guide

**Source:** [unitoneai/securityskills](https://www.skills.sh/unitoneai/securityskills) via skills.sh - 6.3K combined installs across 50 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 137 stars, MIT license, `main` branch, last pushed 2026-06-18, one skill per folder under `skills/<domain>/<name>/SKILL.md` plus 5 role bundles in `roles/`, 137 files.
**Category:** Application, AI, cloud, identity and infrastructure security review (OWASP, NIST, MITRE ATT&CK, CIS)
**Quality Tier:** 🟠 Orange. 20 of 50 sampled skills, 3 scanners each: 55 Pass, 4 Warn, 1 Fail.

unitoneai/securityskills is a catalog of 45 structured security skills for AI coding agents, grounded in published frameworks so every finding maps to a verifiable control. The skills span application security, AI security, identity, cloud, vulnerability management, compliance, incident response, SecOps, network and DevSecOps, and run in Claude Code, Gemini CLI, Cursor, Codex CLI, OpenClaw and Kiro.

skills.sh indexes 50 listings: the 45 skills plus five role bundles (vCISO, SOC Analyst, Security Engineer, AppSec Engineer and Cloud Security Engineer). Each skill is injection-hardened, cites real control IDs from OWASP, NIST, MITRE ATT&CK or CIS, and emits findings as normalized JSON with SARIF and tracker-handoff mapping.

## Installation

The README ships no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add unitoneai/securityskills
```

The README's own install path clones the repo and copies the skill folders into your agent's skills directory:

```bash
git clone https://github.com/UnitOneAI/SecuritySkills.git
cd SecuritySkills
cp -r skills/*/* ~/.claude/skills/
```

Each skill is a directory with `SKILL.md` as the entrypoint. Other agents load skills by path: copy to `~/.gemini/skills/` or `.cursor/rules/`, or point Codex and Kiro at a specific `SKILL.md` file.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| secure-code-review | 261 | Structured security code review against OWASP ASVS 4.0.3 and CWE Top 25, mapped to ASVS controls and CWE IDs. |
| api-security | 205 | Reviews REST and GraphQL APIs against the OWASP API Security Top 10:2023, covering BOLA, BFLA, auth, rate limiting and SSRF. |
| threat-modeling | 187 | Runs a structured STRIDE threat model, producing a threat register, data-flow diagram template and MITRE ATT&CK-mapped mitigations. |
| dependency-scanning | 181 | Analyzes dependencies for known CVEs, license risks and supply chain integrity, with an SBOM triaged by EPSS and CISA KEV. |
| owasp-top-10-web | 179 | Reviews web apps against the OWASP Top 10:2021 categories, mapping findings to A01-A10 with CWE references and severity. |
| secrets-management | 157 | Structured secrets management review against the OWASP Secrets Management Cheat Sheet and NIST SP 800-57. |
| rbac-design | 151 | Designs and assesses RBAC/ABAC authorization models against the NIST RBAC model and NIST SP 800-162. |
| agentic-top-10 | 146 | Reviews agentic AI systems against the OWASP Top 10 for autonomous agents, covering permissions, tool security and trust boundaries. |
| prompt-injection | 145 | Tests LLM apps for prompt injection per OWASP LLM01:2025, covering direct and indirect injection with defense recommendations. |
| container-security | 142 | Container and Kubernetes review against the CIS Docker and CIS Kubernetes benchmarks plus NIST SP 800-190. |
| pipeline-security | 139 | Reviews CI/CD pipelines against SLSA v1.0 build levels and the OWASP Top 10 CI/CD Security Risks. |
| cve-triage | 139 | Triages CVEs using CVSS 4.0, SSVC 2.1, EPSS and CISA KEV, producing prioritized remediation with SLA assignment. |
| agent-security | 139 | Reviews AI agent architectures for permission design, blast radius, audit trails and multi-agent trust boundaries. |
| llm-top-10 | 138 | Reviews LLM apps against the OWASP Top 10 for LLM Applications (2025), mapped to LLM01-LLM10 with CWE mappings. |
| dns-security | 137 | Structured DNS security review against NIST SP 800-81 Rev 2 and CIS Controls v8, covering DNSSEC and exfiltration. |
| log-analysis | 134 | Guides structured security log analysis across auth, network, endpoint and cloud logs, mapped to MITRE ATT&CK v16. |

The remaining 34 indexed listings range from 16 to 133 installs.

## Why This Matters for Hermes Agents

Agents can already perform security reviews, but without ground truth they hallucinate framework control numbers, miss whole vulnerability categories and produce inconsistent output between runs. This catalog makes every finding map to a verifiable control in OWASP, NIST, MITRE ATT&CK or CIS, so a review is auditable instead of merely plausible.

For a builder the suite is task-scoped: a code review loads secure-code-review, a design review loads threat-modeling, a PR touching auth loads api-security. The AI-security skills cover agent-specific risk that general AppSec skills do not, which matters when the agent itself is the product.

Output is normalized JSON validated against a schema, with SARIF and tracker-handoff mapping, so findings drop into existing CI and ticket workflows. Role bundles give a pre-sequenced set of skills per engagement type instead of leaving the agent to guess order.

## Usage

| You say | What happens |
|---|---|
| "Review this PR for security issues" | Loads secure-code-review and maps findings to ASVS controls and CWE IDs. |
| "Threat-model this design" | Loads threat-modeling and produces a STRIDE threat register with MITRE ATT&CK mitigations. |
| "Should we patch CVE-2024-1234?" | Loads cve-triage and returns a CVSS, SSVC and EPSS-based priority with an SLA. |
| "Check my API for authorization gaps" | Loads api-security and reviews against the OWASP API Security Top 10:2023. |
| "Review my Dockerfile and Helm chart" | Loads container-security against the CIS Docker and CIS Kubernetes benchmarks. |
| "Audit my GitHub Actions workflows" | Loads pipeline-security against SLSA v1.0 and the OWASP CI/CD Top 10. |
| "Is my agent safe from prompt injection?" | Loads prompt-injection and returns an LLM01:2025 test report with defenses. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/unitoneai/securityskills/main/skills/appsec/secure-code-review/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/unitoneai/securityskills/main/skills/ai-security/agent-security/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| secure-code-review | Pass | Pass | Pass |
| api-security | Pass | Warn | Pass |
| threat-modeling | Pass | Pass | Pass |
| dependency-scanning | Pass | Pass | Pass |
| owasp-top-10-web | Pass | Pass | Pass |
| secrets-management | Pass | Pass | Pass |
| rbac-design | Pass | Pass | Pass |
| agentic-top-10 | Pass | Pass | Pass |
| prompt-injection | Pass | Pass | Pass |
| container-security | Pass | Pass | Pass |
| pipeline-security | Pass | Pass | Pass |
| cve-triage | Pass | Pass | Warn |
| agent-security | Warn | Pass | Pass |
| llm-top-10 | Pass | Pass | Pass |
| dns-security | Pass | Pass | Pass |
| log-analysis | Pass | Pass | Warn |
| iam-review | Pass | Pass | Fail |
| ai-data-privacy | Pass | Pass | Pass |
| sast-config | Pass | Pass | Pass |
| iac-security | Pass | Pass | Pass |

The sample covers 20 of 50 indexed listings, with 55 Pass, 4 Warn and 1 Fail across the three scanners. The single Fail lands in iam-review (Snyk), with Warns in api-security (Socket), cve-triage and log-analysis (Snyk) and agent-security (Gen Agent Trust Hub). The other 30 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 6,342 combined installs across 50 indexed listings; 137 GitHub stars; MIT; last pushed 2026-06-18. Counts drift over time.
- Only 20 of the 50 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README counts 45 skills while skills.sh indexes 50 listings, because the five role bundles are indexed alongside the skills.
- The README install path uses UnitOneAI/SecuritySkills casing while the skills.sh source is unitoneai/securityskills.
- The README's install commands are git clone plus manual copy, with no `npx skills add` line of its own.
- Framework references can age; the README itself warns to validate control IDs and versions against authoritative sources.

## Related

- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time; the whole catalog makes a long skill list and some agents shorten long lists.
- Ask for the outcome ("review this code for security issues") and let the agent pick the right skill from its description.
- Use a role bundle as a shortcut: vCISO, SOC Analyst, Security Engineer, AppSec Engineer and Cloud Security Engineer sequence skills in order.
- Point Codex and Kiro at a single SKILL.md path for one-off reviews without a full install.
- Cross-check framework control IDs and versions against the latest published standards before acting on findings.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
