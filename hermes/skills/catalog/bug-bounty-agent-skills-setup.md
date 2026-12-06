---
title: "Bug Bounty Agent Skills - Offensive Security Suite Setup"
description: "murrtada/bug-bounty-agent-skills: 2,883 installs across 88 listings; 93 authorized-testing skills from recon and IDOR hunting to triage and report writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bug-bounty-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "security", "bug bounty", "penetration testing"]
---

# Bug Bounty Agent Skills - Setup Guide

**Source:** [murrtada/bug-bounty-agent-skills](https://www.skills.sh/murrtada/bug-bounty-agent-skills) via skills.sh - 2.9K combined installs across 88 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [murrtada/bug-bounty-agent-skills](https://github.com/murrtada/bug-bounty-agent-skills), 7 stars, NOASSERTION license, branch main, last pushed 2026-09-26, not archived. 99 SKILL.md files in a 128-file tree. Under skills/<name>/, one SKILL.md per vulnerability class or workflow stage, plus shared references.

**Category:** Offensive Security Skills - recon, vulnerability hunting by class, triage validation and report writing for authorized testing.

**Quality Tier:** 🟠 Orange - two sampled skills carry Fail cells (bug-bounty and hunt-spa-api on Trust Hub) plus 16 Warn cells, which is expected for exploit methodology and still means a human read before use.

A 93-skill library for authorized bug bounty and external red-team work, written to the open Agent Skills format so one SKILL.md serves every agent. The design is a campaign workflow rather than a checklist pile: `bb-methodology` orchestrates the five hunting phases, `hunt-*` skills carry one vulnerability class each as exploit primitives with explicit chain sections, `triage-validation` gates findings through a seven-question check before any report time is spent, and `report-writing` turns a validated finding into a submission with CVSS 3.1 scoring.

The distinctive content is the per-class discipline. Each hunting skill names the concrete validation gate for its class - an out-of-band callback for blind SSRF, an A-to-B chain for CSRF that only matters if it reaches account takeover - so the agent stops at proof instead of suspicion. Coverage reaches modern surfaces as well: agentic AI security mapped to OWASP ASI01 through ASI10, CI/CD and GitHub Actions abuse, HTTP/2 single-packet races, and protocol-version shadow APIs.

## Installation

```bash
# Install the full library into your agent skills directory
git clone https://github.com/murrtada/bug-bounty-agent-skills
cp -r bug-bounty-agent-skills/skills/* ~/.claude/skills/

# Or install one class through the skills CLI
npx skills add murrtada/bug-bounty-agent-skills --skill hunt-idor
```

Start with `bb-methodology` loaded, then install only the `hunt-*` classes in scope for the program. Every skill is a single SKILL.md, so removing one is a file delete.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bug-bounty | 46 | Full campaign workflow: recon, disclosed-report study, hunting across 20-plus vulnerability classes, LLM security testing and reporting. |
| hunt-idor | 40 | Object-level authorization hunting with ID enumeration and predictable-identifier patterns. |
| triage-validation | 39 | Seven-question gate that kills weak findings before report time. |
| hunt-sqli | 37 | Injection hunting with blind, time-based and out-of-band confirmation gates. |
| hunt-xss | 36 | Reflected, stored and DOM XSS hunting with an execution-proof gate. |
| hunt-ssrf | 36 | Server-side request forgery with IP-bypass tables and a cloud-metadata escalation path. |
| hunt-race-condition | 36 | Single-packet and multi-request race hunting with timing evidence. |
| hunt-csrf | 36 | Modern CSRF variants that chain to account takeover, including SameSite bypasses. |
| bb-methodology | 36 | Orchestrator that routes to the right phase and class, including "what do I do next". |
| web3-audit | 35 | Smart-contract and web3 audit workflow for authorized programs that list contracts. |
| report-writing | 35 | Human-tone report generation with CVSS 3.1 scoring and submission checklists. |
| hunt-spa-api | 35 | Single-page-app API hunting: hidden endpoints, client-side trust and token handling. |
| hunt-source-leak | 35 | Source-map, backup and repository leakage hunting with evidence gates. |
| hunt-oauth | 35 | OAuth and OIDC flow abuse: redirect handling, state handling and token theft chains. |
| hunt-http-smuggling | 35 | Request smuggling on HTTP/1.1 and HTTP/2 boundaries with timing evidence. |
| hunt-graphql | 35 | GraphQL introspection, authorization gaps and batching abuse. |
| hunt-file-upload | 35 | Upload bypass tables: extension, magic byte, polyglot and archive-slip paths. |
| hunt-business-logic | 35 | Business logic abuse from public reports: coupon stacking, negative quantity, price tampering. |

The remaining 70 indexed listings range from 31 to 34 installs.

## Why This Matters for Hermes Agents

Hermes agents get pointed at security work with no method: they run a scanner, report everything it prints, and generate noise. This library supplies the missing judgment layer. The methodology skill decides what phase the engagement is in, the per-class skills define the proof bar, and triage-validation enforces the stop rule, which is the part that keeps an agent from spending tokens writing up a non-finding. For an agent that reviews its own product code, the same classes apply defensively: the authorization checks and injection gates read as test requirements. The authorization warning in the README is not decoration - the library is written for assets you own or are contracted to test.

## Usage

| You say | What happens |
|---|---|
| "Start a hunt on this target" | bb-methodology sets the phase, builds the recon plan and routes to the right class. |
| "Test this endpoint for IDOR" | hunt-idor enumerates object identifiers and confirms cross-tenant reads. |
| "Is this finding real?" | triage-validation runs the seven-question gate and returns keep or kill with the reason. |
| "Hunt for SSRF in the import feature" | hunt-ssrf applies the bypass table and requires an out-of-band callback before confirming. |
| "Write the report for this stored XSS" | report-writing produces a structured submission with impact and CVSS 3.1. |
| "What should I do next on this program?" | bb-methodology reads the current state and names the next phase. |

## Verification

```bash
# Confirm the methodology skill landed
ls ~/.claude/skills/bb-methodology/SKILL.md
# Read the class skill before hunting
curl -s https://raw.githubusercontent.com/murrtada/bug-bounty-agent-skills/main/skills/hunt-idor/SKILL.md | head -n 20
# Check the library layout
curl -s https://api.github.com/repos/murrtada/bug-bounty-agent-skills/git/trees/main?recursive=1 | grep -c "SKILL.md"
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bug-bounty | Fail | Warn | Pass |
| hunt-idor | Pass | Warn | Pass |
| triage-validation | Pass | Pass | Pass |
| hunt-sqli | Pass | Warn | Pass |
| hunt-xss | Pass | Warn | Pass |
| hunt-ssrf | Pass | Warn | Pass |
| hunt-race-condition | Pass | Warn | Pass |
| hunt-csrf | Pass | Warn | Pass |
| bb-methodology | Pass | Warn | Pass |
| web3-audit | Pass | Warn | Pass |
| report-writing | Pass | Pass | Pass |
| hunt-spa-api | Fail | Warn | Warn |
| hunt-source-leak | Pass | Warn | Warn |
| hunt-oauth | Pass | Warn | Pass |
| hunt-http-smuggling | Pass | Warn | Pass |
| hunt-graphql | Pass | Warn | Pass |
| hunt-file-upload | Pass | Warn | Pass |
| hunt-business-logic | Pass | Warn | Pass |
| ywh-write | Pass | Pass | Pass |
| ywh-rules | Pass | Pass | Pass |

Of the 60 sampled cells, 40 are Pass, 18 are Warn, and 2 are Fail; the Fail cells sit on bug-bounty, hunt-spa-api.

## Limitations

- Snapshot data, verified 2026-12-05: 2,883 combined installs across 88 indexed listings; 7 GitHub stars; NOASSERTION; last pushed 2026-09-26. Counts drift over time.
- Authorized testing only: the README requires assets you own or have written permission to test, and the skills are methodology, not permission.
- The repo ships no LICENSE file (GitHub reports NOASSERTION), so the reuse terms are unclear and should be resolved before redistribution.
- The 88 indexed listings exceed the 93-skill README claim in naming, not in count: several listings are aliases of the same class skill, and the install index drifts from the tree.
- Fail verdicts from all three scanners are expected on exploit-primitive content, but they still mean a human read before the agent runs a skill against anything live.
- Nothing here automates platform submission; reports are drafted for a human to file.

## Related

- [Anthropic Cybersecurity Skills Setup Guide](/hermes/skills/catalog/anthropic-cybersecurity-skills-setup)
- [Awesome Security Skills - SecLists Testing Toolkit Setup](/hermes/skills/catalog/awesome-skills-security-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load bb-methodology first and let it route; jumping straight to a hunt-* skill loses the phase context and the stop rules.
- Keep triage-validation in the loop: it is the cheapest token saving in the library and the difference between a report and an N/A.
- For a defensive pass on your own code, run the class skills as test specifications rather than as exploits.
- Chain sections matter more than single bugs: a low-severity CSRF becomes reportable only when the skill shows the path to account takeover.
- Pin the clone you audit against; the repo has no releases and no license file, so record the commit you reviewed.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
