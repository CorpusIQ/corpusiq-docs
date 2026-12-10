---
title: "JoySafeter Skills - Offensive Security Agent Platform Setup"
description: "jd-opensource/joysafeter on skills.sh: 1.9K combined installs across 32 listings; offensive security skills from the JoySafeter AI agent platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/joysafeter-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "penetration testing", "security", "offensive security"]
---

# JoySafeter Skills - Setup Guide

**Source:** [jd-opensource/joysafeter](https://www.skills.sh/jd-opensource/joysafeter) via skills.sh - 1.9K combined installs across 32 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [jd-opensource/joysafeter](https://github.com/jd-opensource/joysafeter), 318 stars, Apache-2.0 license, branch main, last pushed 2026-10-20, not archived. An enterprise AI agent platform with a FastAPI and LangGraph backend and a Next.js frontend; 30-plus pentest skills live under skills/pentest-<name>/SKILL.md, alongside document, planning and OpenClaw helper skills.

**Category:** Offensive security skills from an enterprise AI agent platform.

**Quality Tier:** 🟠 Community. pentest-osint-recon, pentest-exploit-validation and pentest-network-internal carry Fail cells in the sampled verdicts.

JoySafeter is an AI-native platform for building, orchestrating and running security agents at scale, published by JD's open source office. It pairs a visual no-code agent builder with 200-plus pre-integrated security tools reached through the Model Context Protocol, and runs agents through DeepAgents and LangGraph with manager-worker orchestration and long and short-term memory.

The indexed skills are the platform's built-in capability units. The pentest group covers reconnaissance, API and mobile testing, exploitation, LLM security, binary and CTF work, and hardening, while the remaining listings cover document handling (pdf, pptx, xlsx), planning and an OpenClaw security-checking trio. Each pentest skill ships a SKILL.md plus tools and workflows references.

## Installation

The repository README installs the whole JoySafeter platform, not individual skills:

```bash
./deploy/quick-start.sh
```

It does not document a per-skill install path. To install the skills through skills.sh, use the generic skills.sh installer form:

```bash
npx skills add jd-opensource/joysafeter --all -g
```

Or add selected skills only:

```bash
npx skills add jd-opensource/joysafeter --skill pentest-osint-recon -g
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pentest-osint-recon | 166 | Open Source Intelligence gathering and attack surface management for external reconnaissance. |

The remaining 31 indexed listings range from 19 to 88 installs.

## Why This Matters for Hermes Agents

The pentest skills encode a real escalation path: they move an agent from passive reconnaissance through API and mobile testing to proof-driven exploitation with a four-level evidence system, which is far more structured than a generic security prompt. Because the skills are versioned units that compose into workflows, an agent can be pointed at a scoped, authorized target and follow a repeatable playbook instead of improvising. The platform angle matters too: skills, tools and agent memory live together, so a security agent retains context across sessions rather than restarting from zero. The caveat is safety and trust, the sampled verdicts show multiple Fail and Warn cells, and the platform needs Docker plus a sandbox image for penetration runs, so these skills are for supervised, authorized testing only.

## Usage

| You say | What happens |
|---|---|
| Map the attack surface of this domain | pentest-osint-recon runs OSINT gathering and attack surface management. |
| Test this API for authz flaws | pentest-api-deep runs OWASP API Security Top 10 checks across REST, GraphQL and gRPC. |
| Review this Android app | pentest-mobile-app runs the OWASP Mobile Top 10 checks for Android and iOS. |
| Test this app for prompt injection | pentest-ai-llm-security runs LLM security checks per OWASP LLM Top 10. |
| Find hardcoded secrets in this repo | pentest-secrets-exposure searches for credentials, keys and exposed config. |
| Audit this source code | pentest-whitebox-code-review runs taint analysis and produces an exploitation queue. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/jd-opensource/joysafeter/main/skills/pentest-osint-recon/SKILL.md | head -20
```

The SKILL.md fetch returned HTTP 200. After install, confirm the skills landed with:

```bash
ls ~/.claude/skills | grep pentest
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pentest-osint-recon | Fail | Warn | Warn |
| pentest-api-deep | Pass | Pass | Warn |
| pentest-mobile-app | Pass | Warn | Pass |
| pentest-exploit-validation | Fail | Warn | Pass |
| pentest-ai-llm-security | Pass | Warn | Pass |
| pentest-ctf-binary | Pass | Warn | Pass |
| pentest-secrets-exposure | Pass | Warn | Pass |
| pentest-whitebox-code-review | Pass | Warn | Pass |
| pentest-network-internal | Fail | Warn | Warn |
| pentest-race-conditions | Pass | Warn | Pass |

All 10 sampled listings carry real verdicts; three of them (pentest-osint-recon, pentest-exploit-validation and pentest-network-internal) carry a Fail, and eight carry at least one Warn. 10 of 32 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-10: 1,861 combined installs across 32 indexed listings; 318 GitHub stars; Apache-2.0; last pushed 2026-10-20. Counts drift over time.
- The sampled verdicts carry multiple Fail and Warn cells, so audit the skills before giving an agent unattended use.
- The README documents the whole platform, not a per-skill install path, so skills.sh installation uses the generic npx form.
- Penetration testing runs need Docker and a sandbox image, so the skills are not drop-in standalone; use them only on authorized targets.

## Related

- [WgpSec AboutSecurity - Offensive Security Skills Setup](/hermes/skills/catalog/wgpsec-aboutsecurity-setup)
- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup)
- [CTF Security Skills - Offensive Security Suite Setup](/hermes/skills/catalog/ctf-security-skills-setup)
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the pentest skills your engagement needs rather than the full set, to keep the attack surface and context small.
- Start engagements with pentest-osint-recon, then follow the recon output into pentest-api-deep or pentest-mobile-app.
- Treat pentest-exploit-validation as the evidence gate: it enforces an EXPLOITED/POTENTIAL/FALSE_POSITIVE classification before you report.
- Run these skills inside the JoySafeter sandbox, never directly against production without explicit authorization.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
