---
title: "Managed Code Dotnet Skills - .NET Skill Catalog Setup"
description: "managedcode/dotnet-skills: 4.9K combined installs across 96 indexed listings. A large .NET skill catalog with a CLI and orchestration agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/managedcode-dotnet-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", ".net", "csharp", "claude code"]
---

# Managed Code Dotnet Skills - Setup Guide

**Source:** [managedcode/dotnet-skills](https://www.skills.sh/managedcode/dotnet-skills) via skills.sh - 4.9K combined installs across 96 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [managedcode/dotnet-skills](https://github.com/managedcode/dotnet-skills), 528 stars, MIT license, branch main, last pushed 2026-12-01, not archived. Skills live under `catalog/<Type>/<Package>/skills/<name>/SKILL.md`, with orchestration agents in sibling `agents/<name>/AGENT.md` folders.

**Category:** .NET Development - AI coding skill catalog with a CLI and orchestration agents

**Quality Tier:** 🟡 Yellow. 12 of 96 sampled: 34 Pass, 2 Warn, 0 Fail verdicts; the Warns sit on code-review (Snyk) and signalr (Socket).

managedcode/dotnet-skills is one of the largest .NET-focused skill catalogs for AI coding assistants. The README describes 203 skills across the .NET ecosystem, from ASP.NET Core to Orleans and MAUI, with explicit mappings for 54 NuGet packages. It ships a CLI (`dotnet skills`) plus a parallel layer of orchestration agents such as dotnet-router, dotnet-build, and dotnet-review that route broad requests into narrow skills.

The catalog is community-maintained and tracks official Microsoft documentation, with nightly upstream refreshes vendored from sources like dotnet/skills. skills.sh indexes 96 listings, a subset of the full catalog, and the top of that index is dominated by framework skills rather than tooling.

## Installation

```bash
dotnet tool install --global dotnet-skills
dotnet tool install --global dotnet-agents
```

Then open the interactive control center or install skills directly:

```bash
dotnet skills
dotnet skills install aspire orleans
dotnet skills install blazor --agent claude
```

Use `--agent` to target a specific platform (Claude, Copilot, Gemini, Codex, Junie, Grok) and `--scope` to choose global or project install. `dotnet skills install --auto` inspects local project files and installs matching skills automatically.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| aspnet-core | 136 | Build, debug, or modernize ASP.NET Core applications with correct hosting and deployment patterns |
| wpf | 134 | Build and modernize WPF applications with XAML, data binding, and commands |
| modern-csharp | 133 | Write modern, version-aware C# compatible with the repo's target framework |
| xunit | 118 | Write, run, or repair xUnit tests with the right package, CLI, and runner |
| code-analysis | 111 | Use built-in .NET SDK analyzers with gradual Roslyn warning promotion |
| entity-framework-core | 104 | Design, tune, or review EF Core data access, migrations, and query translation |
| dotnet | 102 | Primary router skill that classifies a repo and switches to the narrowest matching skill |
| minimal-apis | 99 | Design Minimal APIs with handler-first endpoints, route groups, and filters |
| code-review | 84 | Review .NET changes for bugs, regressions, architectural drift, and missing tests |
| architecture | 82 | Design .NET solution architecture across monoliths, clean architecture, microservices, and DDD |
| signalr | 77 | Implement or review SignalR hubs, streaming, and real-time delivery |
| winforms | 73 | Build, maintain, or modernize Windows Forms applications |
| blazor | 59 | Build and review Blazor apps across server, WebAssembly, and hybrid scenarios |
| winui | 58 | Build or review WinUI 3 apps with the Windows App SDK |
| legacy-aspnet | 57 | Maintain classic ASP.NET on .NET Framework and plan modernization |
| project-setup | 56 | Create or reorganize .NET solutions with clean project boundaries |
| maui | 55 | Build, review, or migrate .NET MAUI apps across mobile and desktop |

The remaining 79 indexed listings range from 39 to 54 installs.

## Why This Matters for Hermes Agents

This catalog attacks a specific failure mode for coding agents: generating outdated framework patterns, like EF6 idioms in a .NET 8 project or Startup.cs in a Minimal API. Each skill pins the current pattern for one framework or tool, so an agent stops guessing and starts from maintained guidance. The router-plus-specialist design is the standout idea for Hermes builders: a broad dotnet skill classifies the request, then hands off to the narrowest matching skill instead of staying generic. The orchestration agent layer shows how to wrap groups of skills behind a routing agent that decides ownership, a pattern that scales to any large catalog. The CLI's auto-install and prune commands also model good lifecycle management, matching installed skills to actual project signals. The main caveat is scope: the full catalog is large and the skills.sh index covers only part of it.

## Usage

| You say | What happens |
|---|---|
| "Set up a new .NET solution" | project-setup scaffolds clean boundaries and repeatable SDK defaults |
| "Modernize this Web Forms app" | legacy-aspnet plans a realistic migration boundary toward ASP.NET Core |
| "Add real-time chat to this API" | signalr implements hubs, streaming, and reconnection |
| "Review this .NET PR" | code-review checks for regressions, missing tests, and async or disposal bugs |
| "Write xUnit tests for this service" | xunit sets up the right package, CLI, and runner |
| "Choose between Minimal APIs and controllers" | minimal-apis guides the handler-first choice |

## Verification

After installing, confirm what is installed:

```bash
dotnet skills list --local
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/managedcode/dotnet-skills/main/catalog/Frameworks/ASP.NET-Core/skills/aspnet-core/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| aspnet-core | Pass | Pass | Pass |
| wpf | Pass | Pass | Pass |
| modern-csharp | Pass | Pass | Pass |
| xunit | Pass | Pass | Pass |
| code-analysis | Pass | Pass | Pass |
| entity-framework-core | Pass | Pass | Pass |
| dotnet | Pass | Pass | Pass |
| minimal-apis | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| architecture | Pass | Pass | Pass |
| signalr | Pass | Warn | Pass |
| winforms | Pass | Pass | Pass |

Two sampled skills carry a Warn (code-review on Snyk, signalr on Socket); none failed. The other 84 indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-01: 4,897 combined installs across 96 indexed listings; 528 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- The skills.sh index (96 listings) covers only part of the README's 203-skill catalog, so install counts under-represent the full suite.
- Requires the .NET SDK to install the CLI, and skills target specific .NET versions.
- The catalog is large and actively maintained with nightly upstream refreshes, so individual skills change frequently.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Dotnet Skills - .NET AI Coding Setup](/hermes/skills/catalog/dotnet-skills-setup)
- [Dot Skills - 96-Skill Agent Engineering Collection Setup](/hermes/skills/catalog/dot-skills-setup)
- [CodeStable Skills - AI Coding Workflow Setup](/hermes/skills/catalog/codestable-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `dotnet skills install --auto` once per project to match installed skills to real package signals instead of guessing.
- Use `dotnet skills recommend` first; it scans and prints the install command without changing anything.
- Add `--prune` to auto-install so stale skills that no longer match the project are removed.
- Prefer the narrowest skill over the broad dotnet router once the app model is known.
- Target a specific agent with `--agent` when you need the platform's native skill format rather than portable Markdown.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
