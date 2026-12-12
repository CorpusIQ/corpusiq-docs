---
title: "AgentDesk - Agent-Ready Workstation Setup"
description: "Setup guide for arthurzakirov/agentdesk: 3.1K combined installs across 21 listings; workstation skills for WSL2, macOS, browsers, and Bitwarden."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/arthurzakirov-agentdesk-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "workstation", "wsl2", "macos"]
---

# AgentDesk - Setup Guide

**Source:** [arthurzakirov/agentdesk](https://www.skills.sh/arthurzakirov/agentdesk) via skills.sh - 3.1K combined installs across 21 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-11-05. Eighteen skills under `skills/`, plus `global-guidance/` for generated AGENTS.md rules and Claude Code, Codex, and agents plugin manifests; agent-browser-wsl2-setup, voice-delegation-feedback, and browser-aac-login have no directory in the current tree.
**Category:** Workstation setup and agent tooling (WSL2, macOS, monitors, browsers)
**Quality Tier:** 🟡 Beta - no Fail cells; 5 Warn cells across 10 sampled verdicts (wsl2-browser-setup warns on the Gen Agent Trust Hub and Socket, openclaw-browser-setup on the Gen Agent Trust Hub, agent-browser-wsl2-setup on Socket, and job-application-operator on Snyk).

AgentDesk packages repeatable setup skills for the local workstation layer: WSL2, macOS, browsers, monitors, Codex, Claude Code, OpenClaw, Bitwarden-backed personal profiles, and the small repair workflows that make agents useful on a real machine. The repo exists so a fresh or broken workstation can be brought back to a productive, agent-ready state.

The suite is personal-but-published: many skills reference the owner's specific hardware (Dell monitors, a Samsung phone, a MacBook) and are meant as reproducible, evidence-labelled examples rather than universal defaults.

## Installation

List the skills, install all of them for Codex, or install one specific skill:

```bash
npx skills add https://github.com/ArthurZakirov/AgentDesk --list
npx skills add https://github.com/ArthurZakirov/AgentDesk --skill '*' -a codex -g -y
npx skills add https://github.com/ArthurZakirov/AgentDesk --skill wsl2-browser-setup -a codex -g -y
```

Install across Codex, Claude Code, and OpenCode together:

```bash
npx skills add ArthurZakirov/AgentDesk --skill '*' -a codex claude-code opencode -g -y
```

Install as a Claude Code plugin:

```text
/plugin marketplace add ArthurZakirov/AgentDesk
/plugin install agentdesk@arthur-zakirov
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wsl2-browser-setup | 169 | Set up and troubleshoot browser access from WSL2: native Linux Chrome, a Windows Chrome or Edge CDP bridge, or agent-browser on either path. |
| setup-macbook-productivity | 166 | Configure repeatable macOS productivity settings, including voice typing / Dictation and Raycast-friendly Google Drive launching. |
| aerospace-macos-setup | 166 | Install, configure, and debug AeroSpace on macOS: Homebrew setup, window movement hotkeys, Accessibility and server/config problems, and AeroSpace CLI binding tests. |
| setup-dell-monitors | 165 | Troubleshoot Dell P2725DE/P2225D monitor setup, especially DisplayPort daisy chaining and No DP signal errors. |
| openclaw-browser-setup | 164 | Troubleshoot and operate OpenClaw browser on local or remote gateways, including pairing, device approval, and CDP startup failures. |
| job-application-operator | 164 | Assist with human-reviewed job applications using local private profile data, document manifests, browser automation, and stop-before-submit rules. |
| codex-history | 164 | Access Codex CLI conversation history to continue or locate past work by topic or keyword. |
| bitwarden-personal-profile | 164 | Load, validate, and use a private personal profile from Bitwarden CLI for form filling, PDFs, applications, and identity reuse, materializing values outside Git. |
| manage-caffeinate | 162 | Turn macOS caffeinate sleep prevention on or off, check its status, or troubleshoot the launchd-backed setup. |
| agent-browser-wsl2-setup | 162 | Listed on skills.sh with no directory in the current tree, so its behavior is not documented in the repository. |
| personal-task-system | 161 | Manage a personal productivity system: AI-first task capture, Todoist MCP updates, Google Calendar time-blocking, triage, and cross-device constraints. |
| phone-link-samsung-control | 155 | Control a Samsung Galaxy phone through Windows Phone Link using Codex Computer Use. |
| bitwarden-browser-aac-login | 155 | Use Bitwarden Agent Access CLI (aac) with agent-controlled browser login flows, approving credentials without printing passwords. |
| codex-windows-clipboard-screenshots | 154 | Recover pasted screenshot images in Windows Codex Desktop when a Temp codex-clipboard file could not be read. |
| windows-macos-input-setup | 153 | Configure a Windows 11 PC for macOS-like Logitech keyboard shortcuts, virtual-desktop switching, window movement, and natural scrolling. |
| dell-monitor-kvm-setup | 152 | Recall and troubleshoot a documented Dell U3225QE multi-computer hub, KVM, DisplayLink, audio, and peripheral topology. |
| voice-delegation-feedback | 150 | Listed on skills.sh with no directory in the current tree, so its behavior is not documented in the repository. |

The remaining 4 indexed listings range from 1 to 141 installs.

## Why This Matters for Hermes Agents

Most agent skills describe how to write code; AgentDesk describes how to keep the machine the agent runs on working. WSL2 browser bridges, DisplayPort daisy chains, AeroSpace window hotkeys, and Codex clipboard recovery are the failures that stall an agent mid-task, and each has a skill that pins the exact repair path instead of a guessed one.

The Bitwarden skills are the most broadly reusable: bitwarden-personal-profile materializes private profile values outside Git so an agent can fill forms without the data landing in a repo, and bitwarden-browser-aac-login pairs the Agent Access CLI with browser login flows. The published monitor and KVM topologies show a clean pattern for turning personal hardware notes into reproducible, evidence-labelled examples.

## Usage

| You say | What happens |
|---|---|
| "Set up browser access from WSL2" | wsl2-browser-setup installs a Linux Chrome, a Windows CDP bridge, or agent-browser. |
| "Configure my MacBook for productivity" | setup-macbook-productivity applies Dictation and Google Drive launch settings. |
| "Fix my Dell monitor daisy chain" | setup-dell-monitors walks the DisplayPort and No DP signal fixes. |
| "Resume my Codex session from yesterday" | codex-history locates the past conversation by topic or keyword. |
| "Fill this application from my profile" | job-application-operator uses the private profile and stops before submit. |
| "Keep my Mac awake during this build" | manage-caffeinate enables the sleep prevention and reports status. |

## Verification

Confirm skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/ArthurZakirov/AgentDesk/main/skills/wsl2-browser-setup/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Five Warn cells appear across the 10 sampled skills (wsl2-browser-setup on the Gen Agent Trust Hub and Socket, openclaw-browser-setup on the Gen Agent Trust Hub, agent-browser-wsl2-setup on Socket, and job-application-operator on Snyk), so review those pages before relying on the skills in production.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wsl2-browser-setup | Warn | Warn | Pass |
| setup-macbook-productivity | Pass | Pass | Pass |
| aerospace-macos-setup | Pass | Pass | Pass |
| setup-dell-monitors | Pass | Pass | Pass |
| openclaw-browser-setup | Warn | Pass | Pass |
| job-application-operator | Pass | Pass | Warn |
| codex-history | Pass | Pass | Pass |
| bitwarden-personal-profile | Pass | Pass | Pass |
| manage-caffeinate | Pass | Pass | Pass |
| agent-browser-wsl2-setup | Pass | Warn | Pass |

The sample covers 10 of 21 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 3,087 combined installs across 21 indexed listings; 1 GitHub star; MIT license; last pushed 2026-11-05. Counts drift over time.
- Three indexed listings (agent-browser-wsl2-setup, voice-delegation-feedback, browser-aac-login) have no directory in the current tree, so their behavior is not documented in the repository.
- Five Warn cells appear across the 10 sampled verdicts, and only 10 of 21 listings are security-sampled.
- The repo is personal (1 star) and references the owner's specific hardware, so many skills are reproducible examples rather than universal defaults.
- Generated AGENTS.md guidance lives in `global-guidance/`; edit skills in the repo and treat `npx skills` copies as generated installations.

## Related

- [Agent Desktop - Computer Use for Agents Setup](/hermes/skills/catalog/agent-desktop-setup)
- [Agent Device - Mobile Device Control for Agents](/hermes/skills/catalog/agent-device-setup)
- [OpportunityOS - Job and Apartment Workflow Setup](/hermes/skills/catalog/arthurzakirov-opportunityos-setup)
- [CoWork OS - Local-First AI Desktop Setup](/hermes/skills/catalog/cowork-os-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `--skill '*'` to install everything, or target individual skills by name.
- Edit skills in the repository and refresh installed copies after committing.
- Codex and OpenCode discover `~/.agents/skills` directly; Claude Code uses aliases to that same tree.
- For a reversible experiment, run the chezmoi global-guidance pilot rather than replacing the editable source.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
