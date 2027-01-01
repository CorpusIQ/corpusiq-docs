---
title: "cde-dotnetcc - Claude Code Harness for .NET Setup"
description: "atherio-danp/cde-dotnetcc: 0.2K combined installs across 2 listings; a Claude Code harness for .NET with performance and security skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/atherio-danp-cde-dotnetcc-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "dotnet", "claude code", "csharp"]
---

# cde-dotnetcc - Setup Guide

**Source:** [atherio-danp/cde-dotnetcc](https://www.skills.sh/atherio-danp/cde-dotnetcc) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 110 stars, no LICENSE file, `main` branch, last pushed 2026-07-26, skills under `.claude/skills/` with `SKILL.md` (about 20 skills in-tree, two indexed by skills.sh), 65 files.
**Category:** .NET engineering (Claude Code harness with performance review and backend security skills)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

atherio-danp/cde-dotnetcc is a reusable, opinionated Claude Code harness for greenfield .NET 10 plus Next.js products. It packages architecture rules, path-scoped standards, agents, workflows, hooks and a strict build so a coding agent starts day one already knowing the architecture and is physically prevented from the mistakes the author wants to rule out. skills.sh indexes two of its roughly twenty skills: dotnet-performance-review and security-backend.

The repo is the harness itself, not a product: there is no application code yet, and apps/api plus apps/web are scaffolded after you copy the repo into a new project and replace the {{ProjectName}} and {{ProductName}} tokens. The two indexed skills are the review-facing pair, but the harness also carries scaffolding, diagnostics, AI-stack and operating-model skills that are not separately indexed.

## Installation

The README carries no `npx skills add` line. `npx skills add atherio-danp/cde-dotnetcc` is the skills.sh listing command; the README's install is a copy-the-harness bootstrap, not a CLI. Copy the repo into a new project, replace the two template tokens, then scaffold apps/api and apps/web. The two indexed skills live at `.claude/skills/dotnet-performance-review/SKILL.md` and `.claude/skills/security-backend/SKILL.md` and load when invoked.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dotnet-performance-review | 157 | Scans .NET/C# code for performance anti-patterns across async, memory, collections, LINQ, regex, serialization and I/O. |
| security-backend | 1 | Audits the .NET backend against OWASP Top 10 mapped to .NET/Minimal API/EF Core, plus tenant isolation and secret handling. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

The harness's core idea travels well beyond Claude Code: influence and enforcement are different tools. Rules and skills tell the agent what to prefer, while hooks, permissions.deny and a warnings-as-errors build make the unwanted action impossible. The dangerous mistakes go behind enforcement, and everything else stays influence.

The two indexed skills are the review-facing slice of that model. dotnet-performance-review reports allocation, async and LINQ anti-patterns with tiered severity, and security-backend maps OWASP Top 10 to the .NET and EF Core stack with tenant isolation checks. Both are read-only reviewers that report rather than edit, which keeps them safe to run against a codebase.

For builders, the harness is a worked example of encoding standards once as config so they survive a fresh project, instead of being rediscovered every time.

## Usage

| You say | What happens |
|---|---|
| "Review my API for performance issues" | Loads dotnet-performance-review and reports anti-patterns without editing. |
| "Audit the backend for security issues" | Loads security-backend and maps findings to OWASP Top 10. |
| "Check tenant isolation" | Loads security-backend and verifies tenant_id filtering and secret handling. |
| "Review a hot path for allocations" | Loads dotnet-performance-review and flags memory and collection patterns. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/atherio-danp/cde-dotnetcc/main/.claude/skills/dotnet-performance-review/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/atherio-danp/cde-dotnetcc/main/.claude/skills/security-backend/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dotnet-performance-review | Pass | Pass | Pass |
| security-backend | Pass | Pass | Pass |

Both sampled skills cleared all three scanners (6 Pass, 0 Warn, 0 Fail). These are documentation and review skills with no bundled executable code, consistent with the clean verdicts, but re-check before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 158 combined installs across 2 indexed listings; 110 GitHub stars; no LICENSE file; last pushed 2026-07-26. Counts drift over time.
- There is no LICENSE file, so treat the harness as unlicensed until the author clarifies reuse terms.
- skills.sh indexes only two of the roughly twenty in-tree skills, so the catalog listing understates the full harness.
- The README's install is a manual copy-and-token-replace bootstrap, not a CLI install.

## Related

- [DotNet Claude Kit - .NET 10 Engineering Setup](/hermes/skills/catalog/codewithmukesh-dotnet-claude-kit-setup)
- [Managed Code Dotnet Skills - .NET Skill Catalog Setup](/hermes/skills/catalog/managedcode-dotnet-skills-setup)
- [Dotnet Artisan - .NET Engineering Skill Suite Setup](/hermes/skills/catalog/dotnet-artisan-setup)
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the review skills read-only against a branch before merging; they report rather than edit.
- Keep enforcement in hooks and permissions.deny, and keep preferences in rules and skills.
- Replace the {{ProjectName}} and {{ProductName}} tokens before scaffolding, or rules will not scope correctly.
- Copy the whole .claude/ directory when bootstrapping a project so the harness stays intact.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
