---
title: "dotnet-agent-kit - .NET 10 and C# 14 Agent Skills"
description: "codewithmukesh/dotnet-agent-kit: 201.6K combined installs. .NET 10 and C# 14 skills, workflows and a Roslyn MCP server for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dotnet-agent-kit-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "dotnet", "csharp", "claude code"]
---

# dotnet-agent-kit - Setup Guide

**Source:** [codewithmukesh/dotnet-agent-kit](https://www.skills.sh/codewithmukesh/dotnet-agent-kit) via skills.sh - 201.6K combined installs across 65 indexed listings; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [codewithmukesh/dotnet-agent-kit](https://github.com/codewithmukesh/dotnet-agent-kit) - 853 stars, MIT license, branch main, last pushed 2026-11-29; skills live under `skills/<name>/SKILL.md`, with a Claude Code plugin marketplace under `.claude-plugin/` and a Roslyn MCP server under `mcp/CWM.RoslynNavigator/`.

**Category:** Development

**Quality Tier:** 🟡 Yellow - MIT and 853 stars; 18 of the 20 sampled listings pass all three auditors, while ef-core and ci-cd carry a Warn cell on Snyk and none carry a Fail.

codewithmukesh publishes dotnet-agent-kit as a single Claude Code plugin that makes Claude write .NET 10 and C# 14 code the way a team would. The repo ships 34 skills (11 workflow skills plus 23 knowledge skills), 3 agents, 8 rules, 24 read-only Roslyn MCP tools and guard hooks. The skills.sh index lists 65 skills at 201,634 combined installs.

The install band is flat: because one install of the plugin pulls the whole set, nearly every indexed listing sits between roughly 4,120 and 4,374 installs, and the 65 listings do not map one-to-one to the 34 in-tree skill directories. The kit was renamed from dotnet-claude-kit in 2026, and several high-install listings are reference documents under other skills rather than standalone SKILL.md files.

## Installation

You need Claude Code and the .NET 10 SDK. Then, inside Claude Code:

```
/plugin marketplace add codewithmukesh/dotnet-agent-kit
/plugin install dotnet-agent-kit
```

Open any .NET repo and the kit is active. Optionally run `/dotnet-init` once per project to generate a `CLAUDE.md` for the stack and architecture, and to copy the 8 rules into `.claude/rules/` so they are always loaded. The Roslyn MCP server starts by itself through `.mcp.json`, so there is no `dotnet tool install` step. Other install routes (APM, local checkout, macOS/Linux `DOTNET_ROOT`) are in `docs/reference.md`.

If you installed the kit under its old name, reinstall once:

```
/plugin uninstall dotnet-claude-kit@dotnet-claude-kit
/plugin marketplace remove dotnet-claude-kit
/plugin marketplace add codewithmukesh/dotnet-agent-kit
/plugin install dotnet-agent-kit@dotnet-agent-kit
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| clean-architecture | 4,373 | No standalone SKILL.md in the current tree; the Clean Architecture reference lives under architecture-advisor/references/clean-architecture.md. |
| ddd | 4,273 | No standalone SKILL.md in the current tree; the DDD tactical-patterns reference lives under architecture-advisor/references/ddd.md. |
| modern-csharp | 4,263 | Modern C# for .NET 10 and C# 14: primary constructors, collection expressions, records, pattern matching and spans. |
| vertical-slice | 4,236 | No standalone SKILL.md in the current tree; the single-project vertical slice reference lives under architecture-advisor/references/vertical-slice.md. |
| security-scan | 4,232 | Indexed listing with no counterpart in the current repository tree. |
| docker | 4,219 | Containerize .NET 10 apps with multi-stage Dockerfiles or SDK PublishContainer, non-root and chiseled images. |
| ef-core | 4,218 | Entity Framework Core 10: DbContext configuration, named query filters, compiled queries and keyset pagination. |
| serilog | 4,216 | No standalone SKILL.md in the current tree; the Serilog configuration reference lives under logging/references/serilog.md. |
| architecture-advisor | 4,208 | Pick an architecture for a new or restructured .NET solution, defaulting to modular slices with Clean Architecture, VSA or DDD as options. |
| testing | 4,206 | Testing for .NET 10: xUnit v3, WebApplicationFactory, Testcontainers, Verify snapshots and bUnit. |
| error-handling | 4,206 | Error handling for .NET 10: TypedResults unions, ProblemDetails, FluentValidation filters and IExceptionHandler. |
| minimal-api | 4,194 | Minimal APIs on .NET 10: one IEndpoint per feature with MapModules discovery, TypedResults and endpoint filters. |
| dependency-injection | 4,193 | Dependency injection for .NET 10: service lifetimes, keyed services, decorators and factories. |
| resilience | 4,188 | Resilience and HTTP clients for .NET 10: Polly v8, retry, circuit breaker, timeout and IHttpClientFactory. |
| ci-cd | 4,187 | CI/CD pipelines for .NET: GitHub Actions and Azure DevOps YAML with build, test and deploy stages. |
| authentication | 4,187 | Authentication and authorization for ASP.NET Core: JWT bearer, OpenID Connect, Identity and policies. |
| logging | 4,185 | Logging for .NET 10: ILogger message templates, LoggerMessage source generation and Serilog. |
| project-structure | 4,183 | No standalone SKILL.md in the current tree; the project-structure and stack-defaults reference lives under architecture-advisor/references/project-structure.md. |
| httpclient-factory | 4,181 | No standalone SKILL.md in the current tree; the typed, named and keyed client reference lives under resilience/references/httpclient-factory.md. |
| de-sloppify | 4,180 | Clean up working .NET code in seven steps: format, unused usings, analyzer warnings, dead code and sealed classes. |

The remaining 45 indexed listings range from 31 to 4,179 installs.

## Why This Matters for Hermes Agents

dotnet-agent-kit is a worked example of packaging domain knowledge as an agent plugin. The repo separates what good .NET looks like (23 knowledge skills covering architecture, EF Core, minimal APIs, testing and resilience) from how the work gets done (11 workflow skills such as verify, spec and tdd that orchestrate the others). Each skill carries code, a BAD/GOOD anti-pattern pair and a decision table, a format that keeps guidance actionable rather than prose. A SessionStart hook injects a skill index and a digest of the eight rules at session start because agents rarely load skills without a nudge, and the repo measures the effect with a 23-case eval harness that scored 0.57 without the hook and 0.92 to 0.95 with it. The bundled CWM.RoslynNavigator MCP server answers navigation questions with bounded, read-only snippets instead of whole-file reads, a direct pattern for keeping tool responses inside a token budget. Guard hooks that block destructive shell commands and format edited files show one way to enforce conventions mechanically.

## Usage

| You say | What happens |
|---|---|
| "Set up a new .NET solution" | Runs /dotnet-init to detect the stack, ask architecture questions and generate CLAUDE.md. |
| "Which architecture should I use?" | Uses architecture-advisor to recommend modular slices by default, or Clean Architecture, VSA or DDD. |
| "Review my code for correctness and security" | Runs /code-review, prioritised by blast radius: data access, security and concurrency first. |
| "My build is broken" | Uses /build-fix to run bounded build-fix and test-fix loops that stop when no progress is made. |
| "Add EF Core to my API" | Uses ef-core to configure DbContext, named query filters and compiled queries. |
| "Make my HTTP calls resilient" | Uses resilience to apply Polly retry, circuit breakers and IHttpClientFactory. |
| "Run the full pre-PR gate" | Runs /verify, a 7-phase check covering build, analyzers, antipatterns, tests, security, format and diff. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/codewithmukesh/dotnet-agent-kit/main/skills/minimal-api/SKILL.md
```

Thirty-four skill directories ship in the tree, but the skills.sh index lists 65 listings; several index entries are reference documents under other skills rather than standalone SKILL.md files, and one (security-scan) has no counterpart in the tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| clean-architecture | Pass | Pass | Pass |
| ddd | Pass | Pass | Pass |
| modern-csharp | Pass | Pass | Pass |
| vertical-slice | Pass | Pass | Pass |
| security-scan | Pass | Pass | Pass |
| docker | Pass | Pass | Pass |
| ef-core | Pass | Pass | Warn |
| serilog | Pass | Pass | Pass |
| architecture-advisor | Pass | Pass | Pass |
| testing | Pass | Pass | Pass |
| error-handling | Pass | Pass | Pass |
| minimal-api | Pass | Pass | Pass |
| dependency-injection | Pass | Pass | Pass |
| resilience | Pass | Pass | Pass |
| ci-cd | Pass | Pass | Warn |
| authentication | Pass | Pass | Pass |
| logging | Pass | Pass | Pass |
| project-structure | Pass | Pass | Pass |
| httpclient-factory | Pass | Pass | Pass |
| de-sloppify | Pass | Pass | Pass |

skills.sh sampled 20 of the 65 listings: 18 pass all three auditors, and two (ef-core, ci-cd) carry a Warn on Snyk. This guide is Yellow because of those Warn cells, so review each skill's Snyk page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-11-29: 201,634 combined installs across 65 indexed listings; 853 GitHub stars; MIT license; last pushed 2026-11-29. Counts drift over time.
- The install band is flat: nearly every listing sits between 4,120 and 4,374 installs because one install of the kit pulls the whole set, so the per-listing counts do not reflect independent adoption.
- The index outruns the tree: the skills.sh index lists 65 listings but the repo ships 34 skill directories. clean-architecture, ddd, vertical-slice, project-structure, serilog and httpclient-factory are reference documents under other skills, and security-scan has no counterpart in the current tree.
- The kit was renamed from dotnet-claude-kit, and the plugin ID changed with it; installs made under the old name no longer receive updates.
- Claude Code is the only runtime covered by the evals, hook tests and session hook. Cursor, Codex, OpenCode and Kimi configs ship but are untested end to end.

## Related

- [Dotnet Skills - .NET AI Coding Setup](/hermes/skills/catalog/dotnet-skills-setup)
- [DotNet Claude Kit - .NET 10 Engineering Setup](/hermes/skills/catalog/codewithmukesh-dotnet-claude-kit-setup)
- [Aaronontheweb Dotnet Skills - Akka.NET Suite](/hermes/skills/catalog/aaronontheweb-dotnet-skills-setup)
- [Wshaddix .NET Skills - Developer Suite Setup](/hermes/skills/catalog/wshaddix-dotnet-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before relying on it; the curl path above returns the whole file to review.
- Run /dotnet-init once per project to generate CLAUDE.md and copy the 8 rules into .claude/rules/.
- Prefer the Roslyn navigator over whole-file reads for navigation questions; its tools are read-only and return bounded snippets.
- Set CWM_SESSION_CONTEXT=off if you do not want the session hook loading outside .NET repos.
- If you installed dotnet-claude-kit under the old plugin ID, reinstall under the new ID so it keeps receiving updates.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
