---
title: "Windows Dev Skills - WinUI and WinDbg Setup"
description: "microsoft/win-dev-skills: 2.5K combined installs across 20 listings; WinUI 3 app building and WinDbg debugging agent plugins."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/microsoft-win-dev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "windows", "winui", "windbg", "debugging"]
---

# Windows Dev Skills - Setup Guide

**Source:** [microsoft/win-dev-skills](https://www.skills.sh/microsoft/win-dev-skills) via skills.sh - 2.5K combined installs across 20 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 538 stars, MIT license, `main` branch, last pushed 2026-12-18, the windbg plugin ships 11 skills at `plugins/windbg/skills/<name>/SKILL.md` while the winui plugin is maintained in microsoft/winappCli (62 files).
**Category:** Windows development / debugging
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

microsoft/win-dev-skills is a plugin marketplace for Windows development and debugging: apps, services and kernel-mode drivers, with GitHub Copilot, Claude Code, OpenAI Codex, OpenClaw and OpenCode. This repo ships the windbg plugin (WinDbg diagnosis workflows and report validation) plus catalog entries for winui and winappcli, which are maintained in microsoft/winappCli and pinned here.

The windbg plugin is the in-repo star: eleven skills that turn a dump into a methodical diagnosis, from the evidence-first diagnostic-method wrapper to kernel bugcheck, IRP, lock/deadlock and verifier triage, plus user-mode exception, heap corruption, TTD reverse debugging, virtual memory exhaustion, wait chains and mutex-across-await cases. The winui listings cover the full WinUI 3 lifecycle: design, setup, dev workflow, code review, UI testing, packaging, WPF migration and session reports.

## Installation

The README adds this repo as a marketplace, then installs plugins per host. Replace `<plugin>` with winappcli, winui or windbg:

```powershell
copilot plugin marketplace add microsoft/win-dev-skills
copilot plugin install <plugin>@win-dev-skills
```

```powershell
claude plugin marketplace add microsoft/win-dev-skills
claude plugin install <plugin>@win-dev-skills
```

```powershell
codex plugin marketplace add microsoft/win-dev-skills
codex plugin add <plugin>@win-dev-skills
```

OpenClaw cannot use this catalog because its plugins live in two repos, so winappcli and winui install from microsoft/winappCli. OpenCode links the skills folder from a clone into its global skills directory. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add microsoft/win-dev-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| winui-design | 262 | Read before writing WinUI 3 XAML: controls, navigation, layout, Fluent Design, theming and accessibility. |
| winui-ui-testing | 202 | Write and run automated UI tests for Windows desktop apps with the winapp ui harness. |
| winui-dev-workflow | 202 | Create, build, run and fix WinUI 3 apps (C# or C++) with WinApp CLI 0.7+. |
| winui-code-review | 200 | Review WinUI 3 code for MVVM, x:Bind, accessibility, theming, security and performance. |
| winui-setup | 170 | Install and verify WinUI 3 prerequisites: .NET SDK, WinApp CLI and Developer Mode. |
| winui-packaging | 170 | MSIX packaging, signing and Store publishing with WinApp CLI 0.7+. |
| pr-review | 158 | Multi-dimensional PR review with parallel sub-agents for the winappcli repo. |
| winui-wpf-migration | 144 | Migrate WPF desktop apps to WinUI 3: project files, XAML, MVVM, installers and tests. |
| winui-session-report | 139 | Analyze a recent agent session and generate a diagnostic report. |
| windbg-diagnostic-method | 109 | Evidence-first reasoning and confidence calibration for every WinDbg investigation. |
| windbg-kernel-bugcheck-triage | 92 | Decode kernel bugcheck parameters and recover exception context. |
| windbg-user-exception-triage | 91 | Triage native C/C++ structured exceptions in dumps and WinDbg sessions. |
| windbg-kernel-lock-deadlock-triage | 81 | Build an owner/waiter graph for kernel threads blocked on driver locks. |
| windbg-kernel-irp-lifecycle-triage | 80 | Inspect stalled I/O, power IRPs and completion or cancellation misuse. |
| windbg-user-heap-corruption-investigation | 79 | Inspect heap history and bounds when a heap fails or verifier flags corruption. |
| windbg-user-wait-chain-analysis | 75 | Follow the blocker chain when a process is unresponsive on locks, COM/RPC or I/O. |
| windbg-kernel-verifier-triage | 75 | Inspect Driver Verifier violations, flags and bugcheck subcodes. |
| windbg-user-ttd-reverse-debugging-triage | 75 | Use TTD recordings to trace earlier calls, writes and lifetimes. |

The remaining 2 indexed listings range from 70 to 74 installs.

## Why This Matters for Hermes Agents

Windows debugging skills are rare in agent ecosystems, and this repo closes two gaps at once: native app development (WinUI 3) and dump-level diagnosis (WinDbg). The windbg skills encode a discipline agents usually lack: evidence-first reasoning, confidence calibration, contrarian review and deterministic validation, and each triage skill carries a clear not-for clause that stops the agent from blaming a module by name or treating an empty search as proof of health. For builders, the catalog model is also worth studying: one marketplace, plugins pinned across repos, and host-specific install commands documented per agent. A Hermes agent pointed at a kernel dump or a WinUI build error gets a repeatable, checked path instead of a guess.

## Usage

| You say | What happens |
|---|---|
| "Build me a WinUI 3 markdown editor" | Installs the winui plugin and scaffolds the app with the winui-setup and dev-workflow skills. |
| "My kernel dump shows a bugcheck" | Loads windbg-kernel-bugcheck-triage to decode parameters and recover context. |
| "This driver deadlocks under load" | Uses windbg-kernel-lock-deadlock-triage to build an owner/waiter graph. |
| "Review my WinUI PR" | Uses winui-code-review for MVVM, x:Bind and accessibility findings. |
| "Migrate my WPF app to WinUI 3" | Uses winui-wpf-migration for project files, XAML and installers. |
| "My app hangs on a lock" | Uses windbg-user-wait-chain-analysis to follow the blocker chain. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/microsoft/win-dev-skills/main/plugins/windbg/skills/windbg-diagnostic-method/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/microsoft/winappCli/main/plugins/winui/agent-plugin/skills/winui-design/SKILL.md | head -12
```

After installing, confirm the plugin is registered with the host's list command (for example `copilot plugin list`) and start a new session so skills load.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| winui-design | Pass | Pass | Pass |
| winui-ui-testing | Pass | Pass | Pass |
| winui-dev-workflow | Pass | Pass | Pass |
| winui-code-review | Pass | Pass | Pass |
| winui-setup | Pass | Pass | Pass |
| winui-packaging | Pass | Pass | Pass |
| pr-review | Pass | Pass | Pass |
| winui-wpf-migration | Pass | Pass | Pass |
| winui-session-report | Pass | Pass | Warn |
| windbg-diagnostic-method | Pass | Pass | Pass |
| windbg-kernel-bugcheck-triage | Pass | Pass | Pass |
| windbg-user-exception-triage | Pass | Pass | Pass |
| windbg-kernel-lock-deadlock-triage | Pass | Pass | Pass |
| windbg-kernel-irp-lifecycle-triage | Pass | Pass | Pass |
| windbg-user-heap-corruption-investigation | Pass | Pass | Pass |
| windbg-user-wait-chain-analysis | Pass | Pass | Pass |
| windbg-kernel-verifier-triage | Pass | Pass | Pass |
| windbg-user-ttd-reverse-debugging-triage | Pass | Pass | Pass |
| windbg-user-virtual-memory-exhaustion | Pass | Pass | Pass |
| windbg-user-mutex-held-across-co-await | Pass | Pass | Pass |

The sample covers 20 of 20 indexed listings. Nineteen listings pass all three scanners; winui-session-report carries a single Warn on Snyk, and nothing carries a Fail. The catalog is maintained by Microsoft with a security policy, dependency review and CodeQL workflows, but the windbg skills still instruct an agent to read dump state and run validation scripts, so review the report-validation script before trusting its output.

## Limitations

- Snapshot data, verified 2026-12-19: 2,548 combined installs across 20 indexed listings; 538 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The winui and winappcli skills are maintained in microsoft/winappCli, not this repo; the skills.sh listing only indexes them, and winui-session-report is not in the current winappCli tree (it resolves at an earlier commit).
- OpenClaw cannot use this catalog because its plugins live in two repos; install winui and winappcli from microsoft/winappCli instead.
- On Codex, OpenClaw and OpenCode, skills load but agents do not; invoke skills by name such as /winui-setup.
- The winui listings are indexed here but ship from winappCli, so install counts and repo layout are two different sources of truth.

## Related

- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Dotneet Claude Code Marketplace - Plugin Collection Setup](/hermes/skills/catalog/dotneet-claude-code-marketplace-setup)
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)
- [PracticalSwan Agent Skills - 253 Skill Library](/hermes/skills/catalog/practicalswan-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install each plugin from one catalog only; installing a second copy of winui gives duplicate skills.
- Read the windbg diagnostic-method skill first; it sets the evidence-first standard the other triage skills assume.
- Enable Developer Mode only with an explicit UAC prompt; the README asks the agent to print the elevated command rather than trigger it silently.
- If you previously added this catalog as microsoft-winui on Codex, migrate with `codex plugin remove` then re-add win-dev-skills.
- The diagnostic-method skill ships a validate-diagnosis-output.ps1 script; read it before trusting a triage conclusion.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
