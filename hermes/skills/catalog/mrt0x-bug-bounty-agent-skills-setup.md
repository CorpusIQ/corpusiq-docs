---
title: "MRT0X Bug Bounty Skills - Offensive Security Library"
description: "mrt0x/bug-bounty-agent-skills: 4.1K combined installs across 88 listings; authorized bug bounty, red-team and offensive security skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mrt0x-bug-bounty-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "bug bounty", "offensive security", "red team"]
---

# Bug Bounty Agent Skills - Setup Guide

**Source:** [mrt0x/bug-bounty-agent-skills](https://www.skills.sh/mrt0x/bug-bounty-agent-skills) via skills.sh - 4.1K combined installs across 88 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 9 stars, GitHub reports NOASSERTION (the README states MIT), `main` branch, last pushed 2026-09-26, flat `skills/<skill-name>/SKILL.md` layout with 128 files.
**Category:** Offensive security / bug bounty hunting
**Quality Tier:** 🟠 Orange. 20 of 88 sampled skills, 3 scanners each: 26 Pass, 15 Warn, 19 Fail.

MRT0X Bug Bounty Agent Skills is a library of 93 agent skills for authorized bug bounty hunting, external red-team operations, and offensive security research. Every skill is a single `SKILL.md` package written to the open Agent Skills standard, one file for every AI coding agent. The suite is organized around a verify-or-kill triage discipline: `triage-validation` gates every finding through a 7-question check before any report is written, and the `bb-*` family models a multi-agent operating system from recon through dispatch, verification, and reporting.

The collection spans the modern offensive surface, from client-side web classes and injection bugs to cloud and CI/CD abuse, agentic AI security (OWASP ASI01 to ASI10), mobile red-team pipelines, and Web3 contract auditing. Each `hunt-*` skill ships as an exploit primitive with explicit chain-to sections, so a CSRF becomes an account takeover and an SSRF becomes cloud-metadata compromise. The README installs from `murrtada/bug-bounty-agent-skills`, while skills.sh indexes the source as `mrt0x`; the two owners resolve to the same content.

## Installation

Quick start with the repository installer:

```bash
git clone https://github.com/murrtada/bug-bounty-agent-skills.git
cd bug-bounty-agent-skills
./install.sh          # auto-detects your installed agents and copies skills in
```

Manual install for a single agent:

```bash
cp -r skills/* ~/.claude/skills/            # Claude Code (global)
cp -r skills/* ~/.config/opencode/skills/   # opencode (global)
cp -r skills/* ~/.gemini/skills/            # Gemini CLI (global)
cp -r skills/* .github/skills/              # GitHub Copilot (this project)
cp -r skills/* ~/.codex/skills/             # Codex CLI (global)
```

Or use the cross-agent Skills CLI:

```bash
npx skills add murrtada/bug-bounty-agent-skills -a claude-code   # also: -a opencode -a gemini -a codex -a copilot -a cursor
```

Start a new session after installing; skills activate when a request matches their `description`. The skills.sh listing is under `mrt0x/bug-bounty-agent-skills`, so `npx skills add mrt0x/bug-bounty-agent-skills` also works.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bug-bounty | 62 | Complete bug bounty workflow from recon and pre-hunt learning through hunting, validation, and reporting. |
| triage-validation | 54 | Gate every finding through the 7-Question Gate and 4 pre-submission checks before writing any report. |
| hunt-idor | 53 | Hunt IDOR (broken object-level authorization) vulnerabilities, built from 26 public reports. |
| bb-methodology | 51 | Master orchestrator that combines the 5-phase hunting workflow with the critical thinking framework. |
| hunt-sqli | 50 | Hunt SQL injection including modern ORM raw-fragment, NoSQL, and time-based blind SQLi variants. |
| ywh-write | 49 | Structure and format a YesWeHack bug bounty report for a confirmed finding. |
| ywh-rules | 49 | Always-on drafting discipline for YesWeHack reports: no invented facts, no theoretical impact. |
| ywh-gotchas | 49 | Per-class false-positive patterns and proof requirements for YesWeHack reports. |
| web3-audit | 49 | Smart contract security audit across 10 DeFi bug classes with Foundry PoC templates. |
| hunt-xss | 49 | Hunt cross-site scripting, built from 174 public bug bounty reports. |
| hunt-ssrf | 49 | Hunt server-side request forgery with OOB collaborator confirmation for blind cases. |
| hunt-race-condition | 49 | Hunt race conditions and TOCTOU bugs including HTTP/2 single-packet attack cases. |
| hunt-csrf | 49 | Hunt CSRF with modern SameSite and chain-to-ATO patterns, built from 15 reports. |
| writeup-ingest | 48 | Convert disclosed reports, CVEs, and advisories into additive, cited skill sections. |
| supply-chain-attack-recon | 48 | External recon for software supply-chain attack surface, identification only. |
| security-arsenal | 48 | Security payloads, bypass tables, wordlists, and the always-rejected bug list. |
| report-writing | 48 | Bug bounty report templates, tone, CVSS 3.1 scoring, and impact-first writing. |
| hunt-spa-api | 48 | Map a single-page-app's backend API from its JS bundle and test for broken access control. |
| hunt-source-leak | 48 | Hunt source maps, Swagger, exposed .env/.git, and other build-artifact leakage. |
| hunt-oauth | 48 | Hunt OAuth vulnerabilities, built from 19 public bug bounty reports. |
| hunt-http-smuggling | 48 | Hunt HTTP request smuggling (CL.TE, TE.CL, H2.CL, H2.TE) on CDN and origin stacks. |
| hunt-graphql | 48 | Hunt GraphQL vulnerabilities including IDOR, SSRF, batching-DoS, and authz bypass. |
| hunt-file-upload | 48 | Hunt file upload bugs: RCE via webshell, XSS via SVG/HTML, XXE in DOCX, path traversal. |
| hunt-business-logic | 48 | Hunt business logic vulnerabilities with emphasis on financial-impact cases. |

The remaining 64 indexed listings range from 44 to 47 installs.

## Why This Matters for Hermes Agents

A bug bounty campaign is a long chain of decisions where the weakest link is usually a finding that was written up before it was proven. This library's central idea is verify-or-kill: `triage-validation` forces a 7-question gate on every candidate so an agent spends its time on findings that survive scrutiny instead of inflating an N/A ratio. That discipline transfers directly to any Hermes agent that must distinguish proof from suspicion.

The `hunt-*` skills encode per-class validation gates and chain-building economics. A blind SSRF is not a finding until an out-of-band callback confirms it, and each primitive documents how it chains into a higher-impact bug. An agent armed with these skills stops after proof, not after a hunch, which is exactly the behavior a security workflow needs.

The library also keeps current with modern surfaces, agentic AI security, CI/CD abuse, HTTP/2 single-packet races, and shadow APIs, rather than recycling 2015-era checklists. For a builder wiring an agent into an authorized security workflow, that means the methodology reflects what actually ships today.

## Usage

| You say | What happens |
|---|---|
| "Start a bug bounty engagement on this scope" | Loads bb-methodology and bug-bounty to run the 5-phase workflow from recon through reporting. |
| "Is this finding real or should I drop it?" | Runs triage-validation's 7-Question Gate and kills the candidate if any answer is wrong. |
| "Hunt IDOR on this target" | Uses hunt-idor's report-derived patterns to test object-level authorization across the app. |
| "Write this up for HackerOne" | Uses report-writing for templates, CVSS scoring, and impact-first structure. |
| "Map this SPA's hidden API" | Uses hunt-spa-api to reconstruct backend routes from the JS bundle and test access control. |
| "Chain this CSRF into account takeover" | Uses hunt-csrf's SameSite and chain-to-ATO patterns to escalate the primitive. |
| "Audit this Solidity contract" | Uses web3-audit's DeFi bug classes and Foundry PoC template to check for reentrancy and access-control flaws. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mrt0x/bug-bounty-agent-skills/main/skills/hunt-ssrf/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mrt0x/bug-bounty-agent-skills/main/skills/triage-validation/SKILL.md | head -12
```

After installing, check that the chosen skill directories exist under `skills/`, then read each `SKILL.md` frontmatter to confirm the `description` states its trigger scenario and scope.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bug-bounty | Fail | Warn | Fail |
| triage-validation | Pass | Pass | Fail |
| hunt-idor | Pass | Warn | Fail |
| bb-methodology | Pass | Warn | Fail |
| hunt-sqli | Pass | Warn | Fail |
| ywh-write | Pass | Pass | Fail |
| ywh-rules | Pass | Pass | Pass |
| ywh-gotchas | Pass | Pass | Fail |
| web3-audit | Pass | Pass | Pass |
| hunt-xss | Pass | Warn | Warn |
| hunt-ssrf | Pass | Warn | Fail |
| hunt-race-condition | Pass | Warn | Warn |
| hunt-csrf | Pass | Warn | Fail |
| writeup-ingest | Pass | Pass | Warn |
| supply-chain-attack-recon | Fail | Warn | Fail |
| security-arsenal | Pass | Warn | Fail |
| report-writing | Pass | Pass | Pass |
| hunt-spa-api | Fail | Pass | Fail |
| hunt-source-leak | Fail | Warn | Fail |
| hunt-oauth | Fail | Warn | Fail |

The sample covers 20 of 88 indexed listings. Four listings carry a Gen Agent Trust Hub Fail (bug-bounty, supply-chain-attack-recon, hunt-spa-api, hunt-source-leak) and sixteen Snyk Fail verdicts sit across fifteen listings; fifteen Warn verdicts appear on Socket or Snyk. The content is offensive security by design, so the Fail signals largely reflect scanner discomfort with exploit and recon material rather than a specific vulnerability, but review each skill's security page before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 4,055 combined installs across 88 indexed listings; 9 GitHub stars; NOASSERTION license; last pushed 2026-09-26. Counts drift over time.
- License reporting is split: GitHub reports NOASSERTION while the README states MIT and credits Awarexone's Agentic-Bug-Hunter as the upstream origin; treat the reuse terms as unresolved until you read the LICENSE file.
- The README's install commands reference `murrtada/bug-bounty-agent-skills`, while skills.sh indexes the source as `mrt0x`; the same content resolves under both owners.
- The library is for authorized testing only. Using it against assets you do not own or lack written permission for is illegal in most jurisdictions.
- Several skills ship references and scripts (for example `offensive-osint` bundles a Python dashboard); treat the whole tree, not just the `SKILL.md` files, as untrusted until reviewed.
- The sampled security verdicts include 19 Fail and 15 Warn cells; the unsampled 68 listings carry no verdicts here and should be checked individually.

## Related

- [Claude Bughunter - Red Team Skill Bundle Setup](/hermes/skills/catalog/elementalsouls-claude-bughunter-setup)
- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup)
- [Reverse Skill - Security Research Router Pack](/hermes/skills/catalog/reverse-skill-setup)
- [Qodex AI Agent Skills - 81 Skill Starter Library](/hermes/skills/catalog/qodex-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every engagement from `bug-bounty` for the full campaign loop, or `bb-methodology` for the standalone 5-phase framework.
- Install all 93 skills if you can; only a skill's name and description occupy context until it is triggered.
- Run `triage-validation` before writing anything, one wrong answer on the 7-Question Gate kills the finding.
- For blind SSRF, treat the out-of-band callback as mandatory; no callback, no report.
- Keep `supply-chain-attack-recon` in identification-only mode; actual package publishing or typosquatting requires separate written sign-off.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
