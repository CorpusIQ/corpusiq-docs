---
title: "Magical Yatzy Avalonia Skills - .NET UI and MVVM Setup"
description: "anton-makarevich/magicalyatzyxf: 0.2K combined installs across 2 listings; Avalonia UI and MVVM skills from the Magical Yatzy .NET game remake."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/anton-makarevich-magicalyatzyxf-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "avalonia", "dotnet", "mvvm"]
---

# Magical Yatzy Avalonia Skills - Setup Guide

**Source:** [anton-makarevich/magicalyatzyxf](https://www.skills.sh/anton-makarevich/magicalyatzyxf) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 5 stars, `main` branch, last pushed 2026-12-30, GitHub reports NOASSERTION license while the README states GNU GPL v3.0, two skills under `skills/` (avalonia-ui, add-view-viewmodel), 1,082 files.
**Category:** Avalonia UI (.NET) desktop development and MVVM navigation
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

anton-makarevich/magicalyatzyxf is the repository for Magical Yatzy, a remake of a Windows Phone and UWP dice game rebuilt as a playground for Avalonia UI on .NET 9. It ships two small agent skills distilled from that project: avalonia-ui, which queries the avalonia-docs MCP server for authoritative Avalonia documentation, and add-view-viewmodel, which encodes the repo's exact ritual for adding a new screen.

The skills are narrowly scoped to this codebase's conventions but the avalonia-ui skill is broadly reusable for any Avalonia work, since it forces the agent to verify markup, bindings and APIs against live documentation instead of writing them from memory. The README is a game repository, so it carries no skills install instructions.

## Installation

The README carries no `npx skills add` line. `npx skills add anton-makarevich/magicalyatzyxf` is the skills.sh listing command; the repository README documents the game, not the skills. The avalonia-ui skill also needs the avalonia-docs MCP server available so it can query documentation at runtime.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| avalonia-ui | 115 | Queries the avalonia-docs MCP server for authoritative Avalonia documentation when working on AXAML, styles, bindings or controls. |
| add-view-viewmodel | 112 | Adds a new screen (View plus ViewModel pair) with DI registration, RegisterViews mapping and Narrow/Wide variants for navigation. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Avalonia is fast-moving enough that a model writing AXAML or bindings from memory will drift, especially on compiled bindings with x:DataType and control template details. The avalonia-ui skill makes documentation lookup the default path, which is a small habit that eliminates a whole class of silent UI bugs.

The add-view-viewmodel skill is a different and equally useful lesson: it encodes the exact sequence (DI registration, RegisterViews mapping, Narrow and Wide variants) that a codebase needs for a new screen to actually navigate. Small repos that capture their own conventions this way get consistent agent output for very little effort.

For builders, the pair demonstrates the two kinds of skills worth writing: one that pins a knowledge source, and one that pins a project-specific ritual.

## Usage

| You say | What happens |
|---|---|
| "Add a binding to this Avalonia control" | Loads avalonia-ui and verifies the compiled binding syntax against the docs. |
| "Check this AXAML style selector" | Loads avalonia-ui and queries the avalonia-docs MCP for the current rules. |
| "Add a new screen to the app" | Loads add-view-viewmodel and runs the DI, RegisterViews and Narrow/Wide ritual. |
| "Port a XAML pattern from the legacy app" | Loads avalonia-ui and verifies the pattern against current Avalonia docs. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/anton-makarevich/magicalyatzyxf/main/skills/avalonia-ui/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/anton-makarevich/magicalyatzyxf/main/skills/add-view-viewmodel/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| avalonia-ui | Pass | Pass | Pass |
| add-view-viewmodel | Pass | Pass | Pass |

Both sampled skills cleared all three scanners (6 Pass, 0 Warn, 0 Fail). These are documentation and convention skills with no bundled executable code, consistent with the clean verdicts, but re-check before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 227 combined installs across 2 indexed listings; 5 GitHub stars; NOASSERTION (README states GNU GPL v3.0); last pushed 2026-12-30. Counts drift over time.
- GitHub reports NOASSERTION license while the README states GNU GPL v3.0; treat the repo as GPL v3.0 unless the metadata is clarified.
- The avalonia-ui skill depends on the avalonia-docs MCP server being available.
- The README documents the game, not the skills, so there is no skills install section to follow.

## Related

- [Dotnet Artisan - .NET Engineering Skill Suite Setup](/hermes/skills/catalog/dotnet-artisan-setup)
- [Game Dev Agentic Skills - Godot and Bevy Suite](/hermes/skills/catalog/game-dev-agentic-skills-setup)
- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)
- [BMad Game Dev Studio - Game Development Skills Setup](/hermes/skills/catalog/bmad-code-org-bmad-module-game-dev-studio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the avalonia-docs MCP server connected so the avalonia-ui skill can answer in real time.
- Use add-view-viewmodel whenever you add a screen; skipping RegisterViews mapping is the classic navigation break.
- Port legacy XAML only through avalonia-ui so old patterns are checked against current docs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
