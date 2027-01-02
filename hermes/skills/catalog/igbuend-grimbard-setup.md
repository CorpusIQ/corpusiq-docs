---
title: "Grimbard Security Skills - Code Review and Pentest Setup"
description: "igbuend/grimbard: 1.9K combined installs across 89 listings; security anti-patterns, patterns and SAST tool skills for code review and pentesting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/igbuend-grimbard-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "security", "code review", "pentesting", "sast"]
---

# Grimbard Security Skills - Setup Guide

**Source:** [igbuend/grimbard](https://www.skills.sh/igbuend/grimbard) via skills.sh - 1.9K combined installs across 89 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 9 stars, MIT license, `main` branch, last pushed 2026-03-11, one skill per folder (`skills/<name>/SKILL.md`), 143 files.
**Category:** Security code review and pentesting (anti-patterns, security patterns, static analysis tools, plus a LaTeX typesetting skill cluster)
**Quality Tier:** 🟡 Yellow. 20 of 89 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

grimbard is a security skill suite for Claude Code, Cursor, Windsurf, Gemini CLI and 30+ other agents, built by a pentester and secure code reviewer. The indexed listings span 38 security anti-patterns (XSS, SQLi, command injection, and so on), 21 secure design patterns drawn from the DistriNet Security Pattern Catalogue, 11 static analysis tool skills (Semgrep, CodeQL, Trivy, Gitleaks and others), and review and discovery skills for SARIF triage and attack surface mapping.

The install index also carries a LaTeX typesetting cluster (tikz, pgfplots, latex, amsmath, biblatex, booktabs, tcolorbox, and related skills) that holds the highest per-skill install counts, even though the README's category breakdown focuses on security. The README counts 87 skills while skills.sh indexes 89 listings.

## Installation

Install every skill with the skills CLI, or clone the repository for the full agent workflow:

```bash
npx skills add igbuend/grimbard
```

To review a folder for vulnerabilities after installing, ask the agent to "Review this folder for security vulnerabilities" and it loads the relevant anti-pattern skills for the code context. For the complete 6-phase review workflow (grimbard-review, grimbard-quick, grimbard-triage, grimbard-compliance), clone the repository and open it in Claude Code:

```bash
git clone https://github.com/igbuend/grimbard.git
cd grimbard
```

A DevContainer with the static analysis tools pre-installed is included.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tikz | 327 | LaTeX TikZ/PGF for programmatic vector graphics and diagrams (flowcharts, trees, graphs). |
| pgfplots | 86 | LaTeX pgfplots for data visualization: line plots, bar charts, scatter plots, 3D surfaces. |
| latex | 70 | Comprehensive LaTeX reference for document creation, math, tables, figures and compilation. |
| amsmath | 47 | LaTeX amsmath/amssymb/mathtools packages for mathematical typesetting. |
| biblatex | 43 | LaTeX biblatex/biber for bibliography management and citation styles. |
| ethical-hacking-ethics | 41 | Legal and ethical guidelines for bug bounties, pentesting and security research. |
| booktabs | 23 | LaTeX booktabs/tabularx/multirow for professional, well-formatted tables. |
| authentication-pattern | 23 | Security pattern for implementing authentication and login systems (OWASP). |
| codebase-discovery | 21 | Generate a security-focused DISCOVERY.md for code review and threat modeling. |
| tcolorbox | 20 | LaTeX tcolorbox for colored and framed boxes (theorems, callouts, code listings). |
| weak-encryption-anti-pattern | 19 | Anti-pattern for weak encryption (CWE-326/327): DES, ECB mode, static IVs. |
| hardcoded-secrets-anti-pattern | 19 | Anti-pattern for hardcoded credentials and secrets (CWE-798). |
| attack-surface-xss | 19 | XSS attack surface reconnaissance across headers, frameworks, JS and DOM. |
| self-managed-cryptography-pattern | 18 | Pattern for systems that manage cryptographic keys themselves. |
| missing-security-headers-anti-pattern | 18 | Anti-pattern for missing security headers (CWE-16): CSP, HSTS, X-Frame-Options. |
| insufficient-randomness-anti-pattern | 18 | Anti-pattern for insufficient randomness (CWE-330): weak tokens, seeds, nonces. |

The remaining 73 indexed listings range from 6 to 17 installs.

## Why This Matters for Hermes Agents

Security review is where an agent's help is most valuable and most dangerous: a missed injection bug ships to production, while an overconfident "all clear" is worse than no review at all. This suite gives a Hermes agent exact vulnerable-versus-secure code pairs for 38 anti-patterns, each mapped to a CWE, so reviews cite concrete flaws instead of vague warnings.

The 21 security patterns come from an academic catalogue (DistriNet Research), which gives them a provenance most community skills lack. The static analysis skills teach the agent to run and interpret real SAST tools (Semgrep, CodeQL, Trivy, Gitleaks, KICS) rather than substitute a confident guess for a scan.

Because the skills are plain markdown, they are lightweight to install and only load when relevant. The ethics skill is a meaningful guardrail: it constrains pentesting and bug bounty work to authorized targets, which matters for any agent asked to test security.

## Usage

| You say | What happens |
|---|---|
| "Review this folder for security vulnerabilities" | Loads the relevant anti-pattern skills and flags vulnerable patterns with CWE mappings. |
| "Is this JWT handling safe?" | Loads jwt-misuse-anti-pattern and checks the implementation against the known flaws. |
| "Run a scan with Semgrep" | Loads the semgrep skill and walks through installing and interpreting the SAST tool. |
| "Map this API's attack surface" | Loads noir or attack-surface-xss to discover endpoints and XSS entry points. |
| "Summarize these SARIF findings" | Loads sarif-issue-reporter and triages findings into a report. |
| "Check my authorization logic" | Loads authorisation-pattern or authentication-pattern and reviews the access control design. |
| "Is this pentest legal?" | Loads ethical-hacking-ethics for responsible disclosure and platform rules. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/igbuend/grimbard/main/skills/tikz/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/igbuend/grimbard/main/skills/xss-anti-pattern/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tikz | Pass | Pass | Pass |
| pgfplots | Pass | Pass | Pass |
| latex | Pass | Pass | Pass |
| amsmath | Pass | Pass | Pass |
| biblatex | Pass | Pass | Pass |
| ethical-hacking-ethics | Pass | Pass | Pass |
| booktabs | Pass | Pass | Pass |
| authentication-pattern | Pass | Pass | Pass |
| codebase-discovery | Pass | Pass | Pass |
| tcolorbox | Pass | Pass | Pass |
| weak-encryption-anti-pattern | Pass | Pass | Pass |
| hardcoded-secrets-anti-pattern | Pass | Pass | Pass |
| attack-surface-xss | Pass | Warn | Warn |
| self-managed-cryptography-pattern | Pass | Pass | Pass |
| missing-security-headers-anti-pattern | Pass | Pass | Pass |
| insufficient-randomness-anti-pattern | Pass | Pass | Pass |
| xss-anti-pattern | Pass | Pass | Pass |
| typography | Pass | Pass | Pass |
| noir | Pass | Warn | Pass |
| insecure-temp-files-anti-pattern | Pass | Pass | Pass |

The sample covers 20 of 89 indexed listings, with 57 Pass, 3 Warn and 0 Fail across the three scanners. The three Warn cells sit in attack-surface-xss (Socket and Snyk) and noir (Socket). The other 69 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 1,894 combined installs across 89 indexed listings; 9 GitHub stars; MIT; last pushed 2026-03-11. Counts drift over time.
- The repository has not been pushed since March 2026, so treat the security guidance as stable but not actively maintained.
- Only 20 of the 89 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README counts 87 skills while skills.sh indexes 89 listings, and a LaTeX typesetting cluster sits alongside the security skills.
- Some anti-pattern skills derive from the sec-context repository, which carries no copyright notice; the author flags this as awaiting clarification in the README licensing notes.

## Related

- [Security Skills - Pentest and Compliance Suite](/hermes/skills/catalog/securityskills-setup)
- [Strix Security Skills - Autonomous Pentesting Suite Setup](/hermes/skills/catalog/strix-security-skills-setup)
- [Cybersecurity Skills - 42 Audit and Pentest Skills](/hermes/skills/catalog/briiirussell-cybersecurity-skills-setup)
- [WgpSec AboutSecurity - Offensive Security Skills Setup](/hermes/skills/catalog/wgpsec-aboutsecurity-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only what a job needs with `--skill <name>`; the full suite is large but each skill loads on demand.
- Pair the anti-pattern skills with a real SAST tool (semgrep or codeql) so the agent both knows the flaw and can prove it.
- For a full engagement, clone the repository and use the grimbard-review workflow rather than ad-hoc prompts.
- Read the skill-reviewer and agent-review skills before trusting third-party skills or agent configurations.
- Keep the ethics skill loaded for any bug bounty or pentest task to stay inside authorized scope.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
