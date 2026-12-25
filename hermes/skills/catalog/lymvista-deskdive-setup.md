---
title: "DeskDive - Desktop Control Skill Setup"
description: "lymvista/deskdive: 0.2K combined installs across 1 listing; a Rust desktop control skill for screen observation, input and MCP tooling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lymvista-deskdive-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "desktop control", "computer use", "mcp"]
---

# DeskDive - Setup Guide

**Source:** [lymvista/deskdive](https://www.skills.sh/lymvista/deskdive) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 5,660 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-23, one skill at `skills/deskdive/SKILL.md` inside a Rust workspace, 505 files.
**Category:** Desktop control and computer use (screen observation, pointer and keyboard control, MCP)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

lymvista/deskdive is a Rust desktop control tool, and its single indexed skill installs and wires the binary into coding agents. DeskDive gives any AI model low-latency screen observation, pointer and keyboard control, and click-through overlays, with no Electron shell and no CUDA requirement. The skill's job is to install DeskDive v0.4.2 from checksum-verified release archives, run readiness checks, and register MCP tools with the agent.

The repository is a full Rust workspace plus a skill directory, and the README frames it as an alternative to OpenAI Skydive with a roughly 10-14 MB binary, sub-6 ms capture on Linux X11, and a local Confirm gate that external MCP clients cannot approve.

## Installation

Add the skill with the skills CLI, or install the binary directly:

```bash
# Add the skill
npx skills add lymvista/DeskDive

# Linux or macOS (Linux release archives include Wayland support)
curl -fsSL https://raw.githubusercontent.com/lymvista/DeskDive/main/scripts/install.sh | sh

# From source (Rust 1.89+; add --features wayland on Linux)
cargo install --locked --git https://github.com/lymvista/DeskDive
```

Windows users install with PowerShell (`irm https://raw.githubusercontent.com/lymvista/DeskDive/main/scripts/install.ps1 | iex`). After installing, run `deskdive doctor --json` and register the agent with `deskdive connect <claude-code|codex|opencode|cursor|antigravity|github-copilot>`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deskdive | 184 | Install DeskDive v0.4.2, run readiness checks, and connect MCP tools into Claude Code, Codex, OpenCode, Cursor, Antigravity or GitHub Copilot. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Screen-level computer use is the highest-leverage and highest-risk capability an agent can have. DeskDive packages it as a native binary with a local Confirm gate, so risky actions pause until a human clicks Confirm on the physical machine, and external MCP callers cannot approve them. For a Hermes agent driving a desktop, that safety boundary matters more than raw speed.

The skill itself is small and installer-shaped: it fetches checksum-verified release archives, runs deskdive doctor, and registers six MCP tools (desktop_observe, desktop_act, overlay_annotate, session_status, session_resume, session_stop) without rewriting existing provider settings. A builder can add real computer-use capability to an existing agent without disrupting its current model configuration.

Cross-platform support (Linux X11 and Wayland, macOS, Windows) and a no-API-key local path (Ollama plus Whisper) make it usable with or without paid model endpoints, and the README's data-boundary table spells out what leaves the machine in each mode.

## Usage

| You say | What happens |
|---|---|
| "Set up DeskDive for me" | Installs the binary, runs deskdive doctor, and registers it with the coding agent. |
| "Connect DeskDive to Claude Code" | Runs deskdive connect claude-code and registers the MCP tools. |
| "Check my machine before install" | Runs deskdive doctor --json with no API keys and reports readiness. |
| "Observe my screen" | Uses the desktop_observe MCP tool to capture the screen with the HUD excluded. |
| "Click that button" | Uses desktop_act, pausing for a local Confirm on risky actions. |
| "Stop right now" | Double Escape or the HUD Stop halts the session immediately. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lymvista/deskdive/main/skills/deskdive/SKILL.md | head -8
```

After installing, run `deskdive doctor --json` to confirm readiness, then confirm the MCP tools appear in the agent.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deskdive | Pass | Pass | Warn |

The single sampled skill carries one Warn (Snyk) and two Pass cells, with no Fail verdicts. DeskDive's own safety model (physical takeover pause, double Escape stop, local Confirm gate) sits in the binary, so review both the skills.sh page and the repository's SECURITY.md before production use.

## Limitations

- Snapshot data, verified 2026-12-24: 184 combined installs across 1 indexed listing; 5,660 GitHub stars; Apache-2.0; last pushed 2026-12-23. Counts drift over time.
- The README spells the source lymvista/DeskDive while skills.sh lists lowercase lymvista/deskdive; both resolve to the same repository.
- Desktop control needs Screen Recording and Accessibility grants on macOS, and Wayland confirmation stays fail-closed where physical input origin cannot be verified.
- Windows binaries are not Authenticode-signed yet; verify downloads against SHA256SUMS before running them.
- The repository is dual-licensed MIT or Apache-2.0 (LICENSE-MIT and LICENSE-APACHE both present), while skills.sh records Apache-2.0.

## Related

- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup)
- [Agent Desktop - Computer Use for Agents Setup](/hermes/skills/catalog/agent-desktop-setup)
- [Civitai Skills - Open Source Platform Dev Workflows](/hermes/skills/catalog/civitai-skills-setup)
- [AI Research Skills - Research Engineering Library Setup](/hermes/skills/catalog/firecrawl-ai-research-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run deskdive doctor --json before and after connecting to confirm the binary is ready.
- Register with deskdive connect and keep existing model providers untouched; only the MCP tools are added.
- Verify every download against the release SHA256SUMS, especially on Windows.
- Keep the local Confirm gate enabled; it is the boundary that external MCP callers cannot bypass.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
