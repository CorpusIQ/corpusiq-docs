---
title: "Mark Pitt Skills - Blazor, .NET and Azure Setup"
description: "markpitt/claude-skills: 3.4K combined installs across 31 listings; 70 Claude skills across seven group repos for .NET, Blazor, APIs and tooling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/markpitt-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "blazor", "dotnet", "azure"]
---

# Mark Pitt Skills - Setup Guide

**Source:** [markpitt/claude-skills](https://www.skills.sh/markpitt/claude-skills) via skills.sh - 3.4K combined installs across 31 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [markpitt/claude-skills](https://github.com/markpitt/claude-skills), 26 stars, Apache-2.0 license, branch main, last pushed 2026-12-04, not archived. The repository holds no skills itself: it links seven group repositories (claude-skills-dotnet, claude-skills-api, claude-skills-ai-engineering, claude-skills-engineering-practices, claude-skills-dev-environment, claude-skills-language-gurus, claude-skills-gcse-tutors) and builds one release zip per skill, alongside a shared validator, packaging scripts and the skills-tui terminal browser.

**Category:** .NET, Blazor and Azure agent skills - a catalogue of 70 skills across seven group repos covering .NET, Python, TypeScript, Rust, Go, shell, REST APIs, developer tooling and nine GCSE revision tutors.

**Quality Tier:** 🟡 Yellow - the sampled skills carry Warn verdicts but no Fail.

markpitt/claude-skills is the index repository for Mark Pitt's personal catalogue of Claude Agent Skills. It packages 70 skills across seven group repositories, each covering a distinct axis: .NET and Azure (Blazor, Avalonia, Aspire, Azure DevOps), language gurus (Python, TypeScript, Rust, Go, shell, PowerShell), engineering practices (TDD, KISS, design patterns, twelve-factor, root cause analysis), REST APIs (GitHub, Microsoft Graph, Home Assistant, FreeAgent), AI engineering (agent patterns, fine-tuning data, sandboxed agents), developer environment (mise, devcontainers, markdown) and nine GCSE revision tutors.

The index repository holds no skills of its own. It links the groups, builds one release zip per skill, publishes the skills site, and keeps the shared toolchain. Most skills follow an orchestration hub plus focused resources pattern: a SKILL.md router points at 5-7 topic files. Until 2.0.0 the repo held 31 skills under skills/; they moved to the group repositories unchanged, with microsoft-graph renamed microsoft-graph-api along the way.

## Installation

Each release attaches every skill as its own zip, so there is no need to install a whole group. Download and unzip the skill into the user skills directory:

```bash
curl -LO https://github.com/markpitt/claude-skills/releases/latest/download/skill-name.zip
unzip skill-name.zip -d ~/.claude/skills/
```

Check the zip against the release manifest (SHA-256) before unzipping:

```bash
curl -LO https://github.com/markpitt/claude-skills/releases/latest/download/manifest.json
jq -r '.skills[] | select(.file == "skill-name.zip") | "\(.sha256)  \(.file)"' manifest.json | sha256sum -c -
```

On macOS, use `shasum -a 256 -c -` in place of `sha256sum -c -`. For one project only, unzip into that project's `.claude/skills/` instead. Alternatively, copy a skill straight from a group clone:

```bash
git clone https://github.com/markpitt/claude-skills-dotnet.git
cp -r claude-skills-dotnet/skills/dotnet-guru ~/.claude/skills/
```

The index repo holds no skills, so the standard `npx skills add markpitt/claude-skills` install does not apply; use a release zip or a group clone.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| blazor-expert | 694 | Guides Blazor development across Blazor Web Apps and their render modes. |
| avalonia | 291 | Guides cross-platform .NET UI work with Avalonia, covering MVVM, data binding and XAML layout. |
| microsoft-graph | 265 | Calls Microsoft Graph, the REST API for Microsoft 365 and Microsoft Entra ID (formerly Azure AD). |
| kiss-principle | 254 | Reviews code or a design for complexity it does not need and says what to remove, keep and why. |
| markdown-formatter | 245 | Formats Markdown files to a consistent house style (ATX headings, list markers). |
| azure-devops | 191 | Works with the Azure DevOps REST API and the az devops CLI across Boards and work items. |
| github-api | 148 | Calls the GitHub REST and GraphQL APIs, directly or through gh api, for repos and releases. |
| gof-design-patterns | 147 | Chooses and implements the 23 Gang of Four design patterns in C# (creational, structural, behavioural). |
| root-cause-analysis | 109 | Structured root cause analysis using 5 Whys, Ishikawa fishbone and Pareto analysis. |
| dotnet-aspire | 104 | Adds Aspire orchestration to an existing .NET solution or starts a new one. |

The remaining 21 indexed listings range from 22 to 88 installs.

## Why This Matters for Hermes Agents

This is a catalogue of skills an agent can pull down one at a time, so the payoff is selective depth rather than a monolithic dump. The .NET group alone covers Blazor render modes, Avalonia MVVM, Aspire orchestration and the Azure DevOps and Microsoft Graph APIs, which are exactly the areas where a general-purpose agent falls back to stale or invented API shapes. Each skill routes through a hub with a decision table, so the agent loads a focused resource file for the task instead of an entire reference. The engineering-practices group adds language-neutral craft (KISS, root cause analysis, GoF patterns) that applies to any stack, and the AI-engineering group covers agent patterns and fine-tuning data generation for builders working with models directly. The release process attaches a per-skill zip with a SHA-256 manifest, which is a small but real supply-chain improvement over copying from a bare tree.

## Usage

| You say | What happens |
|---|---|
| "Fix this Blazor page's rendering" | blazor-expert routes to the right render-mode resource for the symptom. |
| "Is this class doing too much?" | kiss-principle flags unneeded complexity and what to remove. |
| "Why did this incident happen?" | root-cause-analysis walks 5 Whys and fishbone analysis. |
| "Add a markdown blog to my Blazor app" | blazor-blog-feature scaffolds the feature for an Azure Static Web Apps host. |
| "Call the GitHub API for releases" | github-api works the REST and GraphQL endpoints directly or via gh api. |
| "Format my docs consistently" | markdown-formatter applies a single house style to Markdown files. |
| "Wire up Aspire orchestration" | dotnet-aspire adds orchestration to an existing .NET solution. |

## Verification

```bash
# Confirm the unzipped skill folder is present
ls ~/.claude/skills/blazor-expert
# Review a skill contract in the .NET group before installing
curl -fsSL https://raw.githubusercontent.com/markpitt/claude-skills-dotnet/main/skills/blazor-expert/SKILL.md | head -n 12
# Microsoft Graph lives in the API group as microsoft-graph-api
curl -fsSL https://raw.githubusercontent.com/markpitt/claude-skills-api/main/skills/microsoft-graph-api/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| blazor-expert | Pass | Pass | Pass |
| avalonia | Pass | Pass | Pass |
| microsoft-graph | Pass | Warn | Pass |
| kiss-principle | Pass | Pass | Pass |
| markdown-formatter | Pass | Pass | Pass |
| azure-devops | Pass | Pass | Pass |
| github-api | Pass | Pass | Warn |
| gof-design-patterns | Pass | Pass | Pass |

Of the 24 sampled cells, 22 are Pass and 2 are Warn (microsoft-graph on Socket, github-api on Snyk); none Fail.

## Limitations

- Snapshot data, verified December 7, 2026: 3,359 combined installs across 31 indexed listings; 26 GitHub stars; Apache-2.0 license; last pushed 2026-12-04. Counts drift over time.
- The index repository holds no skills; installs go through release zips or group repo clones, not `npx skills add`.
- The skills.sh index still reflects the pre-2.0.0 set of 31 skills, while the repo now packages 70 skills across seven groups; microsoft-graph is renamed microsoft-graph-api in the current tree.
- The security scanners sampled 8 of the 31 indexed listings; the other 23 carry no verdict.
- Per-skill summaries here are drawn from the repository's CATALOGUE.md, which describes the current 2.0.0 set rather than the older skills.sh listing names.

## Related

- [Dotnet Artisan - .NET Engineering Skill Suite Setup](/hermes/skills/catalog/dotnet-artisan-setup)
- [Syncfusion Blazor UI Skills - Component Suite Setup](/hermes/skills/catalog/syncfusion-blazor-ui-skills-setup)
- [Managed Code Dotnet Skills - .NET Skill Catalog Setup](/hermes/skills/catalog/managedcode-dotnet-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time from the release zips; there is no need to pull a whole group.
- Run the manifest SHA-256 check before unzipping; it catches a truncated or tampered download.
- Keep the group checkout around so updates are a single `git pull` and `cp -r`.
- Skills follow a hub-plus-resources pattern, so load the focused resource file for the task rather than the whole SKILL.md.
- If a skill name looks missing, check the rename table in the README; microsoft-graph became microsoft-graph-api.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
