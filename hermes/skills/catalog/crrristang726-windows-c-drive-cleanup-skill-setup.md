---
title: "Windows C Drive Cleanup Skill - Setup Guide"
description: "crrristang726/windows-c-drive-cleanup-skill: 0.2K combined installs across 1 listing; a privacy-first Codex skill for safe Windows C: drive cleanup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crrristang726-windows-c-drive-cleanup-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "windows", "disk cleanup", "powershell"]
---

# Windows C Drive Cleanup Skill - Setup Guide

**Source:** [crrristang726/windows-c-drive-cleanup-skill](https://www.skills.sh/crrristang726/windows-c-drive-cleanup-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 113 stars, MIT license, `main` branch, last pushed 2026-06-19, one skill under `windows-c-drive-cleanup/` with a SKILL.md, references and two PowerShell scripts, 9 files.
**Category:** Windows system maintenance (safe C: drive analysis and cleanup)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

crrristang726/windows-c-drive-cleanup-skill is a privacy-first Codex skill for safely analyzing and cleaning Windows system drive space. It turns cleanup into a staged workflow: read-only inventory first, risk classification before action, explicit approval before any deletion, verification after each step, and quarantine instead of blind deletion for high-risk Windows Installer artifacts.

The skill is built to help an AI agent reason about cleanup safety, not to delete everything. It makes no network calls, sends no telemetry, bundles no user data, and operates only on the local machine where the user runs it.

## Installation

The skills.sh listing command installs the skill; the README itself carries no `npx skills add` line:

```bash
npx skills add crrristang726/windows-c-drive-cleanup-skill
```

The README installs by copying the `windows-c-drive-cleanup` folder into your Codex skills directory, at:

```powershell
$env:CODEX_HOME\skills
```

or, if `CODEX_HOME` is not set:

```powershell
$HOME\.codex\skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| windows-c-drive-cleanup | 153 | Safe Windows C: drive space analysis and cleanup: read-only inventory first, risk classification, explicit approval before deletion, and quarantine for Windows Installer artifacts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Windows C: drive cleanup is exactly the kind of task an agent gets asked to do and can get wrong: system folders, installer caches, app data and personal files are easy to confuse, and deleting the wrong thing breaks a machine. This skill turns the job into a staged, approval-gated workflow instead of a free-form "delete stuff" prompt.

The read-only-first discipline matters for safety. The skill runs a read-only inventory before any action, classifies each cleanup opportunity by risk, and requires explicit approval before deletion, moving files, ACL changes or uninstalling. That maps cleanly onto how a careful agent should behave even when it is told to free space.

The quarantine step is the standout: destructive Windows Installer cleanup is disabled by default, and the recommended path copies and hash-verifies suspect MSP files into quarantine for a week or two before any deletion, which turns a risky irreversible action into a reversible one.

## Usage

| You say | What happens |
|---|---|
| "Analyze my C: drive and tell me what is safe to clean" | Runs a read-only inventory and returns cleanup opportunities classified by risk. |
| "Scan my C: drive but do not delete anything" | Runs the read-only analysis and makes no changes to the system. |
| "Find high-value cleanup candidates and classify them by risk" | Lists candidates and classifies each before any action is taken. |
| "Check Windows Installer for orphan MSP cache files" | Runs the Quarantine-OrphanMsp.ps1 dry-run to find suspect orphan MSP files. |
| "Clean low-risk caches after I approve the paths" | Deletes only the explicitly approved paths and verifies after each step. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/crrristang726/windows-c-drive-cleanup-skill/main/windows-c-drive-cleanup/SKILL.md | head -12
```

After installing, run the read-only analysis script to confirm it works and makes no changes:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\windows-c-drive-cleanup\scripts\Analyze-CDrive.ps1 -DriveLetter C -Top 40
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| windows-c-drive-cleanup | Pass | Pass | Pass |

The single sampled listing scores Pass across all three scanners (Gen Agent Trust Hub, Socket and Snyk), with 0 Warn and 0 Fail. The skill's own privacy claims reinforce this: no telemetry, no network calls and no bundled user data, with scripts that operate only on the local machine.

## Limitations

- Snapshot data, verified 2026-12-30: 153 combined installs across 1 indexed listing; 113 GitHub stars; MIT; last pushed 2026-06-19. Counts drift over time.
- The skill is a Codex skill; installing it into other agents means copying the folder into their skills directory and reading the SKILL.md frontmatter for the trigger wording.
- The two bundled scripts are PowerShell, so they run only on Windows.
- Deleting original Windows Installer MSP files requires both `-DeleteOriginals` and explicit user approval; the recommended workflow quarantines first.
- The skill guides an agent's reasoning rather than automating cleanup; it is not a "delete everything" utility.

## Related

- [Windows Dev Skills - WinUI and WinDbg Setup](/hermes/skills/catalog/microsoft-win-dev-skills-setup)
- [Hermes Windows Native - Setup Guide](/hermes/skills/catalog/hermes-windows-native)
- [Hermes Session Maintenance - Setup Guide](/hermes/skills/catalog/hermes-session-maintenance-setup)
- [Elithrar Dotfiles - Dev Environment and Agent Skills Setup](/hermes/skills/catalog/elithrar-dotfiles-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always let the skill run the read-only inventory before proposing any deletions.
- Keep the quarantine for at least one to two weeks before deleting original MSP files.
- Never manually delete WinSxS, System32, SysWOW64 or the servicing folders; use the skill's guided workflow instead.
- Approve exact paths rather than categories so the agent never removes something you did not list.
- Run the PowerShell scripts with `-NoProfile -ExecutionPolicy Bypass` exactly as the README shows.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
