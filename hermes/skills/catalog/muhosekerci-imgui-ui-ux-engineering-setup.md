---
title: "Dear ImGui UI/UX Engineering - Skill Setup"
description: "muhosekerci/imgui-ui-ux-engineering: 0.2K combined installs across 1 listing; production-grade Dear ImGui UI/UX design, review and hardening guidance."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/muhosekerci-imgui-ui-ux-engineering-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "imgui", "cpp", "ui ux"]
---

# Dear ImGui UI/UX Engineering - Setup Guide

**Source:** [muhosekerci/imgui-ui-ux-engineering](https://www.skills.sh/muhosekerci/imgui-ui-ux-engineering) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 9 stars, MIT license, `main` branch, last pushed 2026-08-20, a root SKILL.md with references, scripts, templates and evals, 19 files.
**Category:** Dear ImGui / C++ tool UI and UX engineering
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Dear ImGui UI/UX Engineering (muhosekerci/imgui-ui-ux-engineering) is a portable Agent Skills package for designing, reviewing and hardening Dear ImGui tools, editor panels, debugging dashboards and desktop workflows. It treats immediate-mode UI as an engineering problem, not a cosmetic reskin, covering stable widget IDs, state ownership, keyboard navigation, DPI handling, performance and regression validation.

The package ships a design playbook, C++ templates, a scope checker, a contrast validator and a semantic evaluation suite with a 30/30 release contract. It targets skills-compatible CLI agents generally; Codex is one supported client, not the defining platform.

## Installation

Install with the Skills CLI:

```bash
npx skills add muhosekerci/imgui-ui-ux-engineering
```

For a manual install into the shared `.agents/skills` location, on macOS or Linux:

```bash
git clone https://github.com/muhosekerci/imgui-ui-ux-engineering.git \
  "$HOME/.agents/skills/imgui-ui-ux-engineering"
```

Client-specific paths include `~/.claude/skills/` for Claude Code, `~/.config/opencode/skills/` for OpenCode, and `${CODEX_HOME:-$HOME/.codex}/skills/` for Codex. Update an existing install with `npx skills check` then `npx skills update`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| imgui-ui-ux-engineering | 223 | Design, review and harden Dear ImGui tools, editor panels and dashboards, covering ID stability, DPI, keyboard focus, performance and semantic evals. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Dear ImGui is immediate-mode: UI is described every frame, which means correctness lives in stable IDs, scope-stack balance and state ownership rather than the widget tree an agent might expect from retained-mode frameworks. A generic C++ agent that treats it like Qt or GTK produces panels that collide, lose focus and mis-handle DPI, and this skill is exactly the reference that prevents those mistakes.

The quality gates are the part worth reusing directly. The package runs a static scope checker, compiles templates against real Dear ImGui headers, validates theme contrast, and scores semantic regression cases, so a review returns evidence-backed findings with fixes and verification steps instead of aesthetic opinions.

For builders shipping game tools, editors or debugging dashboards, the large-dataset guidance (ImGuiTableSortSpecs, ImGuiListClipper) and the DPI ownership rules are concrete, transferable engineering constraints rather than style advice.

## Usage

| You say | What happens |
|---|---|
| "Review this asset browser for ID collisions" | Returns prioritized findings with evidence, impact, fixes and verification steps. |
| "Design an editor for 20,000 assets" | Applies filtered and sorted index views with ImGuiListClipper for large collections. |
| "Fix the keyboard focus in my ImGui panel" | Applies stable-ID and focus-transfer rules so focus lands somewhere sensible. |
| "Add a design system to my ImGui tool" | Builds centralized spacing, typography and semantic color tokens from the templates. |
| "Run the quality suite on this package" | Runs the offline gate, skipping the official-revision downloads for fast feedback. |
| "Check my C++ panel for Begin/End mistakes" | Runs check_imgui_cpp.py against the files to flag direct Push/Pop and Begin/End misses. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/muhosekerci/imgui-ui-ux-engineering/main/SKILL.md | head -12
```

The skill's SKILL.md sits at the repository root. After a clone, run the offline diagnostic gate for fast local feedback, or check project files directly:

```bash
python scripts/run_quality_suite.py --skip-official-revisions
python scripts/check_imgui_cpp.py path/to/panel.cpp path/to/widgets.h
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| imgui-ui-ux-engineering | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail; the one flag is a Snyk Warn. The skill is a prompt and Python validation scripts with no bundled runtime dependencies, so the risk is low, but re-check the page before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 223 combined installs across 1 indexed listing; 9 GitHub stars; MIT; last pushed 2026-08-20. Counts drift over time.
- Dear ImGui is best suited to game tools, editors and real-time technical workflows; assess screen-reader, RTL and complex text shaping needs before consumer-facing use.
- Custom draw-list controls need more work than built-in widgets: ID, hit area, interaction states, keyboard path and semantic representation.
- The complete release gate needs Python 3.9+, a C++17 compiler, Git, and network access to fetch official Dear ImGui revisions.
- The generated templates require Dear ImGui 1.92.0 or newer; docking stays optional and guarded.

## Related

- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)
- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup)
- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Edukey Agent Toolbox - Practical Agent Skills and Plugins](/hermes/skills/catalog/edukeyteam-agent-toolbox-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the offline gate during development and the complete release gate before publishing; the offline gate skips the official-revision downloads.
- Use check_imgui_cpp.py alongside a compiler and Dear ImGui's runtime debug tools, since the checker is deliberately narrow.
- Anchor repeated widgets on stable model IDs, never visible text, and let derived views index rather than mutate the source model.
- Treat color as a secondary signal: theme values should be semantic and centralized, not the only status indicator.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
