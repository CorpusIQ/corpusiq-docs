---
title: "DevExpress Agent Skills - .NET, JS/TS and VCL Setup"
description: "devexpress/agent-skills: 2.3K combined installs across 89 listings; DevExpress product knowledge for .NET, JS/TS and VCL coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/devexpress-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "dotnet", "ui components", "devextreme"]
---

# DevExpress Agent Skills - Setup Guide

**Source:** [devexpress/agent-skills](https://www.skills.sh/devexpress/agent-skills) via skills.sh - 2.3K combined installs across 89 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 73 stars, MIT license, `main` branch, last pushed 2026-12-18, skills under `plugins/dx-<product>/skills/<name>/SKILL.md` across ten product plugins (1,248 files).
**Category:** Developer libraries / component guidance
**Quality Tier:** 🟡 Yellow. 20 of 89 sampled skills, 3 scanners each: 53 Pass, 7 Warn, 0 Fail.

DevExpress Agent Skills stores product knowledge for coding agents: correct APIs, import paths and ready-to-run code examples for DevExtreme, Blazor, WPF, WinForms, Reports, the Office and PDF File API, XAF, BI Dashboard, VCL and the MCP upgrade assistant. The point is to reduce hallucinations and dependence on third-party libraries when an agent generates DevExpress code.

Each listing is a single component or concern, and the ten product plugins group them by platform. The top listings are the DevExtreme web controls (devextreme-datagrid at 58 installs, then datasource, theming and form), ahead of the WinForms and WPF suites. The skills target DevExpress v26.2 on .NET 10+ (or .NET Framework 4.6.2+ for WinForms, WPF, Reports and Office File API).

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add devexpress/agent-skills
```

The README's fastest route is plugin install. In GitHub Copilot CLI and Claude Code:

```text
/plugin marketplace add DevExpress/agent-skills
/plugin install dx-devextreme@DevExpress-agent-skills
```

In Codex CLI:

```bash
codex plugin marketplace add DevExpress/agent-skills
codex plugin add dx-devextreme@DevExpress-agent-skills
codex plugin list
```

Manually, copy individual skill folders into `.github/skills/`, `.claude/skills/`, `.agents/skills/` or `~/.copilot/skills/`; each plugin's `skills/` directory holds one folder per skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| devextreme-datagrid | 58 | DataGrid across Angular, React, Vue, jQuery and ASP.NET Core. |
| devextreme-datasource | 48 | Configure the DevExtreme data layer: DataSource, stores and OData/CustomStore. |
| devextreme-theming | 46 | Apply and switch DevExtreme themes (Generic, Material, Fluent, Fluent Next). |
| devextreme-form | 46 | Form component: data binding, groups, validation and AI form filling. |
| devexpress-reports-core | 45 | Build and fix XtraReports reports in code with the runtime API. |
| devexpress-winforms-layout | 44 | WinForms layout and docking: LayoutControl, DataLayoutControl, DockManager. |
| devexpress-winforms-data-grid | 43 | WinForms Data Grid: GridControl, GridView, TreeList and card views. |
| devextreme-selectbox | 40 | SelectBox: data binding, search, grouping and value expressions. |
| devextreme-scheduler | 40 | Calendar and scheduling UI with appointments and resources. |
| devextreme-textbox | 39 | TextBox: value binding, masks, labels and input modes. |
| devextreme-datebox | 39 | DateBox: date, time and datetime inputs with range limits. |
| devextreme-numberbox | 38 | NumberBox: value limits, formatting and spin buttons. |
| devextreme-checkbox | 38 | CheckBox: value states and three-state behavior. |
| devextreme-button | 38 | Button: click handling, icons, styling and form submission. |
| devexpress-winforms-ribbon-and-bars | 37 | WinForms Ribbon and Bars for Office-style and menu/toolbar UIs. |
| devexpress-winforms-editors | 37 | WinForms editors under DevExpress.XtraEditors with masks and buttons. |
| devextreme-textarea | 37 | TextArea: multiline input, auto-resize and value binding. |

The remaining 72 indexed listings range from 1 to 35 installs.

## Why This Matters for Hermes Agents

Component libraries are where agents hallucinate most: wrong import paths, wrong overloads, or a made-up API that looks plausible. DevExpress encodes the correct surface per component, so an agent that loads devextreme-datagrid before writing a grid gets the real API instead of inventing one. That is a direct, measurable reduction in rework for .NET and JS/TS builders.

The ten-plugin structure is also a good reference for organizing a large skill catalog. Each platform is a plugin, each component a skill, and the README's Available Skills table maps product to skill list and docs, so a routing layer can pick the right plugin from the task. The companion Documentation MCP Server fills the gap between a skill's patterns and live API reference.

## Usage

| You say | What happens |
|---|---|
| "How do I activate inline row editing in a DataGrid?" | devextreme-datagrid supplies the editing mode and the component API. |
| "Bind this grid to an OData endpoint" | devextreme-datasource configures an ODataStore with paging and sorting. |
| "Switch my app to dark mode with Fluent Next" | devextreme-theming applies the theme and accent variables. |
| "Add a scheduling view with recurring appointments" | devextreme-scheduler builds the calendar with resources and grouping. |
| "Generate a report with group totals and export to PDF" | devexpress-reports-core writes the XtraReports code and export options. |
| "Build a WinForms form with docking panels" | devexpress-winforms-layout uses LayoutControl and DockManager. |

## Verification

Confirm the SKILL.md files resolve on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/DevExpress/agent-skills/main/plugins/dx-devextreme/skills/devextreme-datagrid/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/DevExpress/agent-skills/main/plugins/dx-winforms/skills/devexpress-winforms-layout/SKILL.md | head -12
```

After install, run `/skills` (Claude Code) or `codex plugin list` to confirm the plugin is active, then reference a skill manually with `/devextreme-datagrid` or `#devextreme-datagrid`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| devextreme-datagrid | Pass | Pass | Pass |
| devextreme-datasource | Pass | Pass | Warn |
| devextreme-theming | Pass | Pass | Pass |
| devextreme-form | Pass | Pass | Warn |
| devexpress-reports-core | Pass | Pass | Pass |
| devexpress-winforms-layout | Pass | Pass | Pass |
| devexpress-winforms-data-grid | Pass | Pass | Pass |
| devextreme-selectbox | Pass | Pass | Pass |
| devextreme-scheduler | Pass | Pass | Pass |
| devextreme-textbox | Pass | Pass | Warn |
| devextreme-datebox | Pass | Pass | Pass |
| devextreme-numberbox | Pass | Pass | Warn |
| devextreme-checkbox | Pass | Pass | Warn |
| devextreme-button | Pass | Pass | Pass |
| devexpress-winforms-ribbon-and-bars | Pass | Pass | Pass |
| devexpress-winforms-editors | Pass | Pass | Pass |
| devextreme-textarea | Pass | Pass | Pass |
| devextreme-chat | Pass | Pass | Warn |
| devexpress-blazor-grid | Pass | Pass | Warn |
| devexpress-wpf-mvvm | Pass | Pass | Pass |

The sample covers 20 of 89 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; seven carry a Snyk Warn and none a Fail. These are documentation-style skills with no runtime scripts beyond helper capture tools, so the main risk is low, but re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 2,309 combined installs across 89 indexed listings; 73 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The skills target DevExpress v26.2 on .NET 10+ (or .NET Framework 4.6.2+); an older project must stay on its own target framework and DevExpress version.
- Most installs sit in the DevExtreme web controls; the long tail of 72 listings (1 to 35 installs) is heavily skewed toward the WinForms, WPF and XAF component sets.
- IDE agents do not read the plugin install location automatically; VS Code and Visual Studio users must copy skill folders into `.github/skills/` or `~/.copilot/skills/`.
- The skills encode patterns and guardrails, not live reference; pair them with the DevExpress Documentation MCP Server for current API lookup.

## Related

- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)
- [Power BI Agentic Development - Skills and Agents Suite](/hermes/skills/catalog/power-bi-agentic-dev-setup)
- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup)
- [Syncfusion WPF UI Skills - Desktop Components Setup](/hermes/skills/catalog/syncfusion-wpf-ui-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one product plugin at a time rather than the whole catalog; the DevExtreme plugin is the right default for web work.
- Copy individual skill folders, never the plugin directory itself, when installing manually.
- Reference a skill explicitly with `/devextreme-datagrid` or `#devextreme-datagrid` to force the right component knowledge into context.
- Keep the target framework in mind: the skills assume v26.2 and .NET 10+, so an older project needs its own version pinned.
- A "dxdocs" MCP skip message in Claude Code is harmless when multiple DevExpress plugins are active.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
