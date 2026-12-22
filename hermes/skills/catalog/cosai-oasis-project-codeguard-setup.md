---
title: "Project CodeGuard - Secure Coding Rules Setup"
description: "cosai-oasis/project-codeguard: 0.4K combined installs across 4 listings; secure-by-default rules and review skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cosai-oasis-project-codeguard-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "security", "secure coding", "owasp"]
---

# Project CodeGuard - Setup Guide

**Source:** [cosai-oasis/project-codeguard](https://www.skills.sh/cosai-oasis/project-codeguard) via skills.sh - 0.4K combined installs across 4 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 395 stars, license reported as NOASSERTION by GitHub (the README badge states CC BY 4.0), `main` branch, last pushed 2026-12-17, skills at `skills/codeguard/SKILL.md` and `sources/skills/<name>/SKILL.md` with 205 files.
**Category:** Secure coding rules and security review
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 10 Pass, 0 Warn, 2 Fail.

Project CodeGuard is an open-source, model-agnostic security framework from the Coalition for Secure AI (CoSAI), an OASIS Open Project. It embeds secure-by-default practices into AI coding agent workflows, giving agents guidance for secure code generation, vulnerability remediation and review across cryptography, input validation, authentication, authorization, supply chain, cloud and platform security.

The main codeguard skill carries a ruleset of over one hundred OWASP-derived guidance files under `sources/rules/owasp/`, and the repo adds two focused workflows: a security-review skill for producing a markdown report of findings, and a memory-safe-migration skill for moving C and C++ code to memory-safe languages.

## Installation

The repo README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add cosai-oasis/project-codeguard
```

The README's Quick Start is a manual copy: download Source code (zip) from the latest release, extract it, and copy the complete `skills/codeguard/` folder to your client's personal skill location, `~/.claude/skills/codeguard/` for Claude Code or `~/.agents/skills/codeguard/` for Codex. Then start a new session and ask the agent to use CodeGuard to review some code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| software-security | 236 | Umbrella CodeGuard rules for secure code generation and review; listed as software-security on skills.sh and carried by the repo's codeguard skill. |
| codeguard | 126 | Guide secure implementation, vulnerability remediation and security review across security domains. |
| security-review | 43 | Run a comprehensive security code review of a repository and produce a markdown report of findings. |
| memory-safe-migration | 3 | Guide migration of C and C++ code to memory-safe languages, including FFI boundary design. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

AI coding agents produce code that can omit input validation, hardcode secrets, use weak cryptography or skip authorization checks, and a generic agent has no reliable way to catch those before they ship. CodeGuard gives the agent a security rulebook to consult while planning, writing and reviewing, which is far cheaper than finding the same defects in review.

The framework is model-agnostic and rule-based rather than tool-bound, so the same guidance works regardless of which model or client is generating the code. A Hermes agent can load the codeguard rules for any task that touches untrusted data, credentials, cryptography, files or network boundaries.

The review and migration workflows extend the core rules into repeatable procedures, which is the right shape for an agent: a checklist it can run to a report, not a pile of advice it has to remember to apply.

## Usage

| You say | What happens |
|---|---|
| "Use CodeGuard to review this authentication code" | Applies the codeguard rules to flag missing controls and suggest safer patterns. |
| "Review this repo for security issues" | Uses security-review to produce a markdown report of findings and recommendations. |
| "Migrate this C++ module to Rust" | Uses memory-safe-migration to plan the rewrite and design the FFI boundary. |
| "Is this SQL query safe?" | Checks input validation and query parameterization guidance before answering. |
| "How should I store these secrets?" | Consults the key-management and credential rules instead of guessing. |
| "Check this Dockerfile" | Applies the container and IaC hardening rules. |
| "Is this dependency safe to add?" | Uses the supply-chain and vulnerable-dependency guidance. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cosai-oasis/project-codeguard/main/skills/codeguard/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cosai-oasis/project-codeguard/main/sources/skills/security-review/SKILL.md | head -12
```

After copying the `codeguard/` folder into place, start a fresh session and confirm the skill loads, then run the security-review workflow against a small repo to see the report format.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| software-security | Pass | Pass | Pass |
| codeguard | Pass | Pass | Fail |
| security-review | Pass | Pass | Fail |
| memory-safe-migration | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings. codeguard and security-review carry a Snyk Fail, while software-security and memory-safe-migration pass all three scanners; the Gen Agent Trust Hub and Socket pass everything. The rules themselves are Markdown guidance, but the migration workflow ships a Python assessment script, so review that script before use.

## Limitations

- Snapshot data, verified 2026-12-22: 408 combined installs across 4 indexed listings; 395 GitHub stars; license NOASSERTION (README badge states CC BY 4.0); last pushed 2026-12-17. Counts drift over time.
- GitHub reports the license as NOASSERTION while the README carries a CC BY 4.0 badge; treat the license as needing confirmation rather than assuming a standard permissive OSI license.
- Four listings are indexed but the repo has three skill directories; the software-security listing has no separate directory and corresponds to the codeguard skill's rules scope.
- The rule files live under `sources/rules/owasp/` and `sources/skills/`, not under a single skills root, so manual installs must copy the right folder.
- Two of four sampled skills carry a Snyk Fail; re-check the security pages before production use.

## Related

- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [OXC Project Skills - Linter & Formatter Migration Setup](/hermes/skills/catalog/oxc-project-skills-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy the whole `skills/codeguard/` folder, references included; the skill cites its reference files by relative path.
- Use CodeGuard alongside your existing tests and scanners, not instead of them; the rules are guidance for the agent, not a scanner.
- For a one-off deep review, run the security-review workflow rather than the full codeguard rules.
- For C or C++ rewrites, let memory-safe-migration own the FFI boundary design instead of hand-writing the interop.
- Treat the license as unresolved until you confirm it, given the NOASSERTION vs CC BY 4.0 mismatch.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
