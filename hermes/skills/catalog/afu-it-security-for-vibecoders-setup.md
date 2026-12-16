---
title: "Security for Vibecoders - Web App Hardening Setup"
description: "afu-it/security-for-vibecoders: 0.8K combined installs across 17 listings; OWASP Top 10 and PDPA 2024 web app security skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/afu-it-security-for-vibecoders-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "security", "owasp", "pdpa 2024", "web app security"]
---

# Security for Vibecoders - Setup Guide

**Source:** [afu-it/security-for-vibecoders](https://www.skills.sh/afu-it/security-for-vibecoders) via skills.sh - 0.8K combined installs across 17 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 4 stars, no LICENSE file (README badge claims MIT), `main` branch, last pushed 2026-05-28, 17 skill directories under `skills/` (each with its own SKILL.md).
**Category:** Web app security / OWASP Top 10 / PDPA 2024 compliance skills
**Quality Tier:** 🟡 Yellow. 17 of 17 sampled skills, 3 scanners each: 50 Pass, 1 Warn, 0 Fail.

afu-it/security-for-vibecoders ships 17 single-purpose security skills that enforce OWASP Top 10 and PDPA 2024 (Malaysia) compliance on web apps and APIs. The author frames the suite as "security for vibe coders": ship production code without getting sued, with no security knowledge required.

Skills span the full go-live surface: access control, SQL injection, input validation, secrets, security headers, CORS, auth hardening, data encryption, error handling, audit logging, webhook security, CI/CD gates, rate limiting, SSRF prevention and dependency auditing, plus a meta skill (secure-ship) that runs the whole pass. Each skill lives at `skills/<name>/SKILL.md` on the `main` branch.

## Installation

The README documents installs through the skills CLI, using the older repo slug `afu-it/secure-ship` (which 301-redirects to afu-it/security-for-vibecoders):

```bash
# Install into your current project
npx skills add afu-it/secure-ship

# Install globally (all projects)
npx skills add afu-it/secure-ship -g

# Preview before installing
npx skills add afu-it/secure-ship --list
```

The README says it works with Codex, Claude Code, OpenCode, Cursor, Windsurf and 40+ other agents. The skills.sh listing URL uses the current slug (afu-it/security-for-vibecoders).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| access-control-patterns | 455 | Prevent broken access control, IDOR, tenant data leaks and privilege escalation with RBAC, ABAC and ownership checks. |
| auth-hardening | 25 | Harden auth against session fixation, brute force and weak password storage (bcrypt/argon2, JWT, lockout). |
| security-headers | 21 | Add CSP, HSTS, X-Frame-Options and Permissions-Policy headers to block clickjacking and XSS. |
| webhook-security | 21 | Fix webhook race conditions with idempotency guards and timing-safe token checks (Xendit, Stripe, Paddle). |
| rate-limiting | 21 | Add per-user and per-IP rate limits to API endpoints to prevent abuse and brute force. |
| audit-logging-workers | 21 | Add structured audit logging with immutable R2 storage to Cloudflare Workers. |
| secrets-management | 20 | Prevent hardcoded secrets with .env setup, secret scanning, injection and rotation. |
| input-validation | 20 | Validate and sanitize user input to stop XSS, path traversal and command injection (Zod, Joi, Pydantic). |
| ssrf-prevention | 19 | Block SSRF with allowlists, DNS rebinding defense and private IP/metadata protection. |
| sql-injection-prevention | 19 | Detect and fix SQL injection by enforcing parameterized bindings (Laravel, Node.js, Python, D1). |
| pdpa-security-audit | 19 | Run a full PDPA 2024 + OWASP Top 10 audit and produce a compliance scorecard and fix list. |
| error-handling-security | 19 | Prevent information leakage with sanitized errors and no stack traces in production. |
| cors-configuration | 19 | Configure CORS to prevent credential leaks and unauthorized cross-origin access. |
| ci-security-gates | 19 | Add CodeQL SAST, Gitleaks secret scanning and dependency audit to CI/CD pipelines. |
| secure-ship | 18 | Run the umbrella PDPA 2024 + OWASP Top 10 compliance pass across all controls before go-live. |
| dependency-lockfile-audit | 18 | Detect typosquatting, malicious packages and lockfile tampering in npm, pip and composer. |
| data-encryption | 18 | Encrypt personal data at rest and in transit with AES-256-GCM for PDPA 2024. |

No indexed listings fall below the threshold; all 17 appear above.

## Why This Matters for Hermes Agents

Web app security is a list of repeatable, mechanical checks: parameterize every query, block SSRF, sanitize errors, add the right headers, encrypt PII, gate CI on scans. Encoding these as 17 single-purpose skills lets an agent apply them on the first pass instead of discovering each gap through review or, worse, after go-live.

The PDPA 2024 angle makes the stakes concrete: negligent data processors in Malaysia face fines up to RM1,000,000, so the skills encode a compliance floor rather than just best practice. Each skill states when to invoke it ("when protecting routes", "before go-live"), which maps cleanly onto an agent's trigger conditions.

For builders, the suite is also a worked example of decomposing one big security review into small, independently testable skills that can be wired into CI/CD gates.

## Usage

| You say | What happens |
|---|---|
| "Run a PDPA security audit on this codebase" | pdpa-security-audit runs the full OWASP Top 10 + PDPA 2024 check and returns a compliance scorecard and fix list. |
| "Check this codebase for SQL injection" | sql-injection-prevention finds raw queries and enforces parameterized bindings. |
| "Fix access control and tenant isolation issues" | access-control-patterns applies RBAC/ABAC, ownership checks and multi-tenant scoping. |
| "Add security headers to my app" | security-headers adds CSP, HSTS, X-Frame-Options and Permissions-Policy middleware. |
| "Prevent SSRF in my URL preview feature" | ssrf-prevention adds allowlists, DNS rebinding defense and private IP/metadata blocking. |
| "Add security scanning to my CI pipeline" | ci-security-gates wires in CodeQL SAST, Gitleaks and dependency audit that block bad deploys. |
| "Fix the webhook race condition" | webhook-security adds idempotency guards and timing-safe token comparisons. |

## Verification

Probe the skills before installing. SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/afu-it/security-for-vibecoders/main/skills/access-control-patterns/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/afu-it/security-for-vibecoders/main/skills/secure-ship/SKILL.md | head -12
```

All 17 skills live at `skills/<name>/SKILL.md` on the `main` branch, one directory per skill. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| access-control-patterns | Pass | Pass | Pass |
| auth-hardening | Pass | Pass | Pass |
| security-headers | Pass | Pass | Pass |
| webhook-security | Pass | Pass | Pass |
| rate-limiting | Pass | Pass | Pass |
| audit-logging-workers | Pass | Pass | Pass |
| secrets-management | Pass | Pass | Pass |
| input-validation | Pass | Pass | Pass |
| ssrf-prevention | Pass | Pass | Pass |
| sql-injection-prevention | Pass | Pass | Pass |
| pdpa-security-audit | Pass | Pass | Pass |
| error-handling-security | Pass | Pass | Pass |
| cors-configuration | Pass | Pass | Pass |
| ci-security-gates | Pass | Pass | Pass |
| secure-ship | Pass | Pass | Pass |
| dependency-lockfile-audit | Pass | Pass | Warn |
| data-encryption | Pass | Pass | Pass |

The sample covers 17 of 17 indexed listings. The only non-Pass cell is Snyk on dependency-lockfile-audit (Warn); the other 16 rows pass all three scanners.

## Limitations

- Snapshot data, verified 2026-12-16: 772 combined installs across 17 indexed listings; 4 GitHub stars; no LICENSE file; last pushed 2026-05-28. Counts drift over time.
- License is unclear: GitHub repo metadata reports no license, while the README carries an MIT badge. Treat it as license-unclear and review before production use.
- The README install commands still use the old slug afu-it/secure-ship, which 301-redirects to afu-it/security-for-vibecoders; the skills.sh listing uses the current slug.
- The README "Skills Included" table lists 16 skills, while the index and tree carry 17 (secure-ship is the umbrella skill and is omitted from that table).
- The PDPA 2024 legal framing (fines up to RM1,000,000) comes from the author's account of Malaysian court cases, not an independent reference.
- The suite is application-level only; it does not cover SOC, DFIR or threat hunting, which the author points to broader libraries for.

## Related

- [Web Dev Agent Skills - Semantic HTML and Security Setup](/hermes/skills/catalog/schalkneethling-webdev-agent-skills-setup)
- [Snyk Studio Recipes - Security Fix Skills Setup](/hermes/skills/catalog/snyk-studio-recipes-setup)
- [Privacy and Data Protection Skills - 282 Procedures](/hermes/skills/catalog/privacy-data-protection-skills-setup)
- [Bitwarden AI Plugins - Security Review Suite Setup](/hermes/skills/catalog/bitwarden-ai-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run secure-ship (the umbrella skill) first for a full OWASP Top 10 + PDPA 2024 pass, then drill into the specific skills it flags.
- The README install commands still use the old slug afu-it/secure-ship; either slug reaches the same repo, but the skills.sh listing uses afu-it/security-for-vibecoders.
- Wire ci-security-gates into your pipeline so security checks block deploys instead of happening after go-live.
- Keep the pdpa-security-audit scorecard as a pre-go-live artifact for review.
- For SOC, DFIR or threat-hunting work, pair this suite with a broader cybersecurity skill library.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
