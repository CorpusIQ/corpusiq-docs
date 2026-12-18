---
title: "Lufox Security Audit Skill - PHP Security Audit Setup"
description: "lufox-digital/security-audit-skill: 1.2K combined installs across 1 listing; PHP security audits with OWASP and CWE patterns."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lufox-digital-security-audit-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "security audit", "php", "owasp"]
---

# Lufox Security Audit Skill - Setup Guide

**Source:** [lufox-digital/security-audit-skill](https://www.skills.sh/lufox-digital/security-audit-skill) via skills.sh - 1.2K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 82 stars, NOASSERTION license, `main` branch, last pushed 2026-12-15, one skill at `skills/security-audit/SKILL.md` with `checkpoints.yaml`, 41 reference guides and a `scripts/` scanner toolkit (106 files).
**Category:** Security auditing / PHP security
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

The Security Audit Skill from Lufox Digital GmbH packages security audit patterns (OWASP Top 10, CWE Top 25 2025, CVSS v4.0) and GitHub project security checks for any project. Its headline capability is deep automated PHP/TYPO3 code scanning with 80+ automated checkpoints, 41 reference guides and PreToolUse warnings that flag risky commands before an agent runs them.

The skill follows the open Agent Skills specification and works across Claude Code, Cursor, GitHub Copilot and other skills-compatible agents. Beyond PHP, the reference set spans APIs, frontend, Terraform/K8s/Docker infrastructure-as-code, AWS cloud, and AI agent configuration, so the one listing covers a wide audit surface.

## Installation

The skills.sh listing installs the SKILL.md-based skill with any Agent Skills-compatible agent:

```bash
npx skills add https://github.com/lufox-digital/security-audit-skill --skill security-audit
```

Or add the Lufox marketplace and install from it in Claude Code:

```bash
/plugin marketplace add lufox-digital/claude-code-marketplace
/plugin install security-audit@netresearch-claude-code-marketplace
```

The marketplace route also installs the repo's hooks, which the `npx skills` route does not. A skills-directory clone also works:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/lufox-digital/security-audit-skill.git \
  ~/.claude/skills/security-audit
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| security-audit | 1,162 | Security assessments: OWASP Top 10/API/LLM, CWE Top 25 and CVSS scoring across PHP/TYPO3, APIs, frontend, Terraform/K8s/Docker IaC, AWS and dependency scanning. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Security review is exactly the kind of work where an agent's gaps are dangerous: missing a deserialization sink or a path traversal is a real vulnerability, not a style nit. This skill turns the OWASP Top 10, CWE Top 25 and CVSS v4.0 into procedural reference material the agent loads on demand, with per-vulnerability reference guides for XXE, SQL injection, SSRF, JWT flaws and the rest.

The PHP/TYPO3 layer is the differentiator. Most security skills are generic; this one carries 80+ automated checkpoints in a machine-readable checkpoints.yaml plus scanner scripts per ecosystem (PHP, Node.js, Java, Go, Python, C#, WordPress, Drupal and more), driven by a dispatcher that detects the stack and runs the matching scanners.

The PreToolUse hook matters for agent safety: it checks risky commands before execution, which is a guard an autonomous agent should have when it is about to run shell commands it just read from a repo.

## Usage

| You say | What happens |
|---|---|
| "Audit this PHP code for XXE vulnerabilities" | The skill applies the XXE-prevention reference and the PHP scanner to the codebase. |
| "Score this vulnerability using CVSS v4.0" | It walks the CVSS v4.0 methodology and produces a risk score with prioritization. |
| "Review the authentication implementation" | It checks hashing, session fixation, CSRF tokens and rate limiting against the checklist. |
| "What security headers should this app set?" | It lists HSTS, CSP, nosniff and frame protection with the security-headers reference. |
| "Set up a CI/CD security pipeline" | It applies the ci-security-pipeline and DevSecOps references (SAST, dependency scanning, SLSA). |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lufox-digital/security-audit-skill/main/skills/security-audit/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| security-audit | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings. The skill is Pass on the Gen Agent Trust Hub and Socket and carries a Fail on Snyk; review it before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 1,162 combined installs across 1 indexed listing; 82 GitHub stars; NOASSERTION license; last pushed 2026-12-15. Counts drift over time.
- GitHub reports NOASSERTION, but the repo ships split licensing: MIT for code (LICENSE-MIT) and CC-BY-SA-4.0 for content (LICENSE-CC-BY-SA-4.0); treat the code and the reference guides under their own terms.
- The `npx skills` route installs SKILL.md-based skills only; the repo's hooks and scanners need the marketplace or skills-directory route.
- The audit scripts need bash 4+, GNU grep (for `grep -P`) and `find`; `github-security-audit.sh` also needs the `gh` CLI. The hook needs `uv` on Python 3.11 or later.
- The skill carries a Snyk Fail; read the security pages and the scanner scripts before running them against production code.

## Related

- [Pashov Audit Skills - Solidity Security Auditing](/hermes/skills/catalog/pashov-skills-setup)
- [Cloudflare Security Audit Skill - Agent Code Auditing Setup](/hermes/skills/catalog/cloudflare-security-audit-setup)
- [Supabase Pentest Skills - 24-Skill Audit Suite](/hermes/skills/catalog/supabase-pentest-skills-setup)
- [Webconsulting Skills - 140 Skill TYPO3 and PHP Setup](/hermes/skills/catalog/webconsulting-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the marketplace or skills-directory route rather than `npx skills` if you want the PreToolUse hook that blocks risky commands.
- Run `security-audit-dispatcher.sh` at the project root so it detects the stack and runs only the matching scanners.
- Let `checkpoints.yaml` drive the audit; the 80+ checkpoints are the structured checklist, and the reference guides expand each one.
- Install the MCP-style scanning from the skills directory so updates come from `git pull` rather than a marketplace sync.
- For GitHub repos, use `github-security-audit.sh` after installing the `gh` CLI to fold repo-level checks into the same pass.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
