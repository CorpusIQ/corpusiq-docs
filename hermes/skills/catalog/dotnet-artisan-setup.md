---
title: "Dotnet Artisan - .NET Engineering Skill Suite Setup"
description: "novotnyllc/dotnet-artisan: 2,293 combined installs across 96 indexed listings, a .NET skill suite for C#, ASP.NET, Blazor, MAUI, testing, and CI/CD."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dotnet-artisan-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "dotnet", "csharp", "aspnet core"]
---

# Dotnet Artisan - Setup Guide

**Source:** [novotnyllc/dotnet-artisan](https://www.skills.sh/novotnyllc/dotnet-artisan) via skills.sh - 2,293 combined installs across 96 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [novotnyllc/dotnet-artisan](https://github.com/novotnyllc/dotnet-artisan), 239 stars, MIT license, branch main, last pushed 2026-10-17, not archived. 10 SKILL.md files under plugins/dotnet-artisan/skills/<name>/ in a 256-file tree.

**Category:** Engineering Skills - a .NET development skill suite for C#, ASP.NET Core, UI frameworks, testing, and CI/CD.

**Quality Tier:** 🟠 Orange - 20 sampled skills carry 1 Fail cell (dotnet-library-docs on Gen Agent Trust Hub) plus 6 Warn cells.

dotnet-artisan is a comprehensive .NET development skill suite for modern C#, ASP.NET, MAUI, Blazor, and cloud-native applications. It ships 10 skills (2 routing plus 8 domain) and 14 specialist agents, and is compatible with Claude Code, GitHub Copilot CLI, and OpenAI Codex. The installable plugin lives at plugins/dotnet-artisan, where Claude and Copilot read the Claude plugin manifest and Codex reads plugins/dotnet-artisan/.codex-plugin/plugin.json.

The 10 skills split into two routing skills (using-dotnet, the gateway that detects .NET intent, and dotnet-advisor, the dispatcher that routes each request to a domain skill) plus eight domain skills for C#, ASP.NET Core APIs, UI frameworks, testing, CI/CD, build tooling, debugging, and library documentation. Each skill is a SKILL.md with YAML frontmatter and progressive disclosure, backed by 159 reference files of on-demand deep-dive guidance.

## Installation

```bash
# Claude Code: add the marketplace, then install the plugin
/plugin marketplace add novotnyllc/dotnet-artisan
/plugin install dotnet-artisan@dotnet-artisan

# GitHub Copilot CLI
copilot plugin marketplace add novotnyllc/dotnet-artisan
copilot plugin install dotnet-artisan@dotnet-artisan

# OpenAI Codex (from the shared novotnyllc marketplace)
codex plugin marketplace add novotnyllc/marketplace
codex plugin add dotnet-artisan --marketplace novotnyllc

# Direct skill-centric install
$skill-installer install https://github.com/novotnyllc/dotnet-artisan/tree/main/plugins/dotnet-artisan
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dotnet-csharp | 485 | Baseline C# skill for every .NET code path: language patterns, coding standards, async/await, DI, LINQ, serialization, concurrency, analyzers, and native/WASM interop. |
| dotnet-ui | 273 | .NET UI apps across Blazor, MAUI, Uno Platform, WPF, WinUI 3, and WinForms, with JS interop, accessibility, localization, and framework selection. |
| dotnet-api | 226 | ASP.NET Core APIs, EF Core data access, gRPC, SignalR, middleware, security, resilience, messaging, OpenAPI, Aspire, and Semantic Kernel. |
| dotnet-testing | 206 | .NET test strategy and implementation: xUnit, integration testing, snapshot testing, Playwright, BenchmarkDotNet, coverage, and mutation testing. |
| dotnet-debugging | 164 | Debugging Windows and Linux/macOS apps with WinDbg MCP, dotnet-dump, lldb, and container diagnostics for hangs, high CPU, and memory leaks. |
| dotnet-advisor | 155 | Routes .NET/C# requests to the correct domain skill and loads coding standards as a baseline for all code paths. |
| dotnet-tooling | 142 | .NET SDK install, project setup, MSBuild, build optimization, profiling, Native AOT, CLI apps, and version detection/upgrade. |
| dotnet-devops | 131 | .NET CI/CD pipelines, containerization, packaging, release management, and observability for GitHub Actions and Azure DevOps. |
| using-dotnet | 118 | Detects .NET intent from prompt keywords and repository signals; the first skill to invoke for all .NET work. |
| dotnet-sentinel-test | 23 | Test-only skill for verifying sibling file access in Copilot CLI. |
| dotnet-library-docs | 15 | Fetches version-accurate NuGet and third-party library docs through the Context7 HTTP API with curl. |

The remaining 85 indexed listings range from 3 to 9 installs.

## Why This Matters for Hermes Agents

dotnet-artisan gives a Hermes agent a complete, router-driven layer for .NET work. using-dotnet is the gateway that detects .NET intent from prompt keywords and repository signals (.sln, .csproj, global.json, .cs files), then dotnet-advisor dispatches to the right domain skill and loads coding standards as a baseline before any planning or implementation. The eight domain skills cover the breadth of modern .NET: dotnet-csharp for the language, dotnet-api for ASP.NET Core and EF Core, dotnet-ui for Blazor/MAUI/Uno/WPF/WinUI/WinForms, dotnet-testing for xUnit and integration/Playwright coverage, dotnet-devops for CI/CD, dotnet-tooling for SDK/MSBuild/Native AOT, dotnet-debugging for WinDbg and dotnet-dump, and dotnet-library-docs for on-demand NuGet documentation. Each skill is a SKILL.md with structured frontmatter and progressive disclosure, so the agent reads the routing table first and pulls the relevant references only when needed. The plugin also ships 14 specialist agents and two hooks that inject .NET context at session start, so activation is broader than the skill surface alone. Because it spans C#, ASP.NET, MAUI, Blazor, and cloud-native work under one marketplace entry, a single install covers an entire .NET engineering workflow rather than a single framework.

## Usage

| You say | What happens |
|---|---|
| "How do I set up Blazor auth?" | using-dotnet detects .NET intent, dotnet-advisor routes to dotnet-ui, which loads the blazor-auth reference. |
| "Help me build a .NET 9 web API" | dotnet-api loads architecture patterns, middleware, and dependency injection guidance for ASP.NET Core. |
| "My background service processes messages twice" | dotnet-csharp loads async and concurrency patterns to diagnose the race condition. |
| "Set up a GitHub Actions workflow to publish my NuGet package" | dotnet-devops loads gha-patterns to generate the build, test, and publish workflow. |
| "Why is my .NET app hanging under load?" | dotnet-debugging loads hang and high-CPU playbooks for WinDbg and dotnet-dump. |
| "What is the current API for this NuGet package?" | dotnet-library-docs fetches version-accurate docs through the Context7 HTTP API. |

## Verification

```bash
# Confirm the skill directories exist in the plugin layout
ls plugins/dotnet-artisan/skills/

# Fetch a SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/novotnyllc/dotnet-artisan/main/plugins/dotnet-artisan/skills/dotnet-csharp/SKILL.md | head -n 5

# Confirm the marketplace manifest resolves
curl -s https://raw.githubusercontent.com/novotnyllc/dotnet-artisan/main/.claude-plugin/marketplace.json | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dotnet-csharp | Pass | Pass | Pass |
| dotnet-ui | Pass | Pass | Warn |
| dotnet-api | Pass | Pass | Pass |
| dotnet-testing | Warn | Pass | Pass |
| dotnet-debugging | Warn | Pass | Warn |
| dotnet-advisor | Pass | Pass | Pass |
| dotnet-tooling | Pass | Pass | Pass |
| dotnet-devops | Pass | Pass | Pass |
| using-dotnet | Pass | Pass | Warn |
| dotnet-sentinel-test | Pass | Pass | Pass |
| dotnet-library-docs | Fail | Pass | Warn |
| dotnet-wpf-modern | Pass | Pass | Pass |
| dotnet-csharp-code-smells | Pass | Pass | Pass |
| dotnet-winforms-basics | Pass | Pass | Pass |
| dotnet-blazor-components | Pass | Pass | Pass |
| dotnet-wpf-migration | Pass | Pass | Pass |
| dotnet-ui-testing-core | Pass | Pass | Pass |
| dotnet-ui-chooser | Pass | Pass | Pass |
| dotnet-solid-principles | Pass | Pass | Pass |
| dotnet-roslyn-analyzers | Pass | Pass | Pass |

Of the 60 sampled cells, 53 are Pass, 6 are Warn, and 1 is Fail, with dotnet-library-docs carrying the single Fail on Gen Agent Trust Hub.

## Limitations

- Snapshot data, verified 2026-12-05: 2,293 combined installs across 96 indexed listings; 239 GitHub stars; MIT license; last pushed 2026-10-17. Counts drift over time.
- The 96 indexed listings include a long tail; only 11 skills carry 15 or more installs, so most listings are low-volume reference-level skills.
- dotnet-library-docs carries a Fail cell on Gen Agent Trust Hub (plus a Snyk Warn), so vet it before production use.
- Specialist agents under agents/ are used by Claude and Copilot flows; Codex currently routes through the broad skill layer instead.
- The suite is .NET-only and is not a fit for non-.NET tasks such as Python, JavaScript, Go, Rust, or Java.

## Related

- [Dotnet Skills - .NET AI Coding Setup](/hermes/skills/catalog/dotnet-skills-setup) - another .NET skill set.
- [Managed Code Dotnet Skills - .NET Skill Catalog Setup](/hermes/skills/catalog/managedcode-dotnet-skills-setup) - .NET skill catalog.
- [Aaronontheweb Dotnet Skills - Akka.NET Suite](/hermes/skills/catalog/aaronontheweb-dotnet-skills-setup) - Akka.NET-focused .NET skills.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole plugin with `/plugin install dotnet-artisan@dotnet-artisan` after adding the marketplace; one entry covers all 10 skills and 14 agents.
- Let using-dotnet and dotnet-advisor route first; they load coding standards as a baseline and pick the right domain skill before you plan.
- For Copilot, keep the flat plugins/dotnet-artisan/skills/<skill-name>/ layout so one-level-deep skill scanning works.
- Re-check the skills.sh security page for dotnet-library-docs before relying on it, given its Gen Agent Trust Hub Fail cell.
- Prefer the 10 maintained SKILL.md files over the long-tail indexed listings; the SKILL.md surface is the supported contract.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
