---
title: "Duoduo - Autonomous Agent Runtime Skills Setup"
description: "openduo/duoduo: 1.0K combined installs across 8 listings; host-mode operations skills for the DuoDuo autonomous agent runtime."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openduo-duoduo-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "agent runtime", "daemon", "channels"]
---

# Duoduo - Setup Guide

**Source:** [openduo/duoduo](https://www.skills.sh/openduo/duoduo) via skills.sh - 1.0K combined installs across 8 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 10 stars, NOASSERTION license, `main` branch, last pushed 2026-12-16, skills at `skills/<name>/SKILL.md` (87 files).
**Category:** Agent runtime operations
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 16 Pass, 3 Warn, 5 Fail.

DuoDuo is a long-lived local runtime for Claude, Codex, Grok and Pi: conversations, jobs, outputs and prompts live in files on the machine. Foreground sessions handle live work, while a scheduled subconscious distills experience into an intuition layer kept in Git, so every change to what DuoDuo has learned has a diff and a revert. This repo publishes host-mode operations skills for agents that use the skills.sh installer.

The eight skills cover host-mode operations after onboarding: understanding how stdio, the daemon, channels and runtime files fit together, installing and operating Feishu and other channel plugins, changing runtime settings such as debug logs, telemetry and cadence, investigating problems, and preparing public-safe issues. Two more skills set up channels outside this package: duoduo-ambient (the Pocket app and Passport) and duoduo-tether (connecting another assistant over MCP).

## Installation

Install the runtime first (Node.js 20+ required):

```bash
npm install -g @openduo/duoduo
duoduo
```

On first run an interactive wizard walks through model configuration and directory setup. Then install the operations skills with the skills.sh installer:

```bash
npx -y skills add https://github.com/openduo/duoduo --list
npx -y skills add https://github.com/openduo/duoduo --all
npx -y skills add https://github.com/openduo/duoduo --global --all
```

To install only the operations skills:

```bash
npx -y skills add https://github.com/openduo/duoduo --skill duoduo-admin duoduo-channel-admin duoduo-runtime-admin
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| duoduo-channel-admin | 183 | Install, start, stop, inspect, reset and configure host-mode channels (Feishu, stdio, ACP). |
| duoduo-admin | 181 | Explain and manage a host-mode duoduo install: config, state, upgrades and session recovery. |
| duoduo-runtime-admin | 175 | Manage daemon settings, diagnostics and the duoduo session/job/spine CLIs across runtimes. |
| duoduo-loop | 129 | Set up and manage recurring /loop jobs and their background schedules. |
| smart-compaction | 126 | Manage duoduo's idle auto-compact per conversation and retune thresholds. |
| duoduo-pipeline | 125 | Build event-driven pipelines that wake an agent only when something worth acting on arrives. |
| duoduo-tether | 51 | Connect another assistant (ChatGPT, Grok, Cursor, Claude Code) to duoduo through the tether MCP channel. |
| duoduo-ambient | 49 | Set up the ambient channel so the owner can talk to duoduo from the Pocket app and a Passport. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

DuoDuo answers the question of what happens after a model call ends. It keeps state in files rather than process memory, writes a canonical event log before each action executes, and resumes exactly where it left off after a crash. For an agent that runs long-lived work across sessions, that durability is the difference between a helper and a runtime.

The dual-loop design is the useful pattern to study: a foreground cortex answers live channel messages, while a background subconscious consolidates memory and maintains a broadcast board every new session reads. The runtime ships a scaffold and the agent increasingly authors its own behavior over time.

The skills in this repo are deliberately scoped to operations, not authoring: they teach an agent to run and repair a duoduo host rather than to extend it. That split keeps the skill set small and reviewable.

## Usage

| You say | What happens |
|---|---|
| "Explain my current duoduo setup" | duoduo-admin walks the host-mode config, state and layout. |
| "Install and start the Feishu channel" | duoduo-channel-admin installs and starts the channel, then checks status and logs. |
| "Turn on debug logs and turn off telemetry" | duoduo-runtime-admin changes the runtime settings and explains the result. |
| "Make this task run every hour" | duoduo-loop creates a recurring /loop job on a schedule. |
| "Let me talk to duoduo from my phone" | duoduo-ambient sets up the ambient channel and pairs the Pocket app and Passport. |
| "Connect Dots in ChatGPT to duoduo" | duoduo-tether connects the assistant over the tether MCP channel, approved by passkey. |
| "Why was this session compacted?" | smart-compaction reads the compaction stats and explains the trigger. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openduo/duoduo/main/skills/duoduo-admin/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/openduo/duoduo/main/skills/duoduo-tether/SKILL.md | head -12
```

After installing, confirm the daemon runs (`duoduo`) and the dashboard responds at http://localhost:20233/dashboard, then list available skills with the `--list` command above.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| duoduo-channel-admin | Pass | Pass | Fail |
| duoduo-admin | Pass | Pass | Warn |
| duoduo-runtime-admin | Fail | Pass | Fail |
| duoduo-loop | Pass | Pass | Pass |
| smart-compaction | Pass | Pass | Warn |
| duoduo-pipeline | Pass | Pass | Fail |
| duoduo-tether | Pass | Pass | Warn |
| duoduo-ambient | Pass | Pass | Fail |

The sample covers all 8 indexed listings. Four skills carry a Snyk Fail (duoduo-channel-admin, duoduo-runtime-admin, duoduo-pipeline, duoduo-ambient) and duoduo-runtime-admin also carries a Gen Agent Trust Hub Fail; three carry a Snyk Warn; the rest pass. The runtime ships minified JavaScript that an agent is expected to read, so review each skill and its scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 1,019 combined installs across 8 indexed listings; 10 GitHub stars; NOASSERTION license; last pushed 2026-12-16. Counts drift over time.
- GitHub metadata reports NOASSERTION, while the README states FSL-1.1-Apache-2.0 with an Agent Addendum, each version converting to Apache-2.0 two years after first publish; treat the bundle as source-available rather than a standard permissive license.
- The published npm packages contain minified JavaScript, which the README says is the source an agent should read; that makes third-party review harder.
- The skills assume a completed onboarding; they cover host-mode operations, not first-time install of the runtime itself.
- The runtime is for local long-lived work; it is not a hosted service, and state lives in host directories chosen during onboarding.

## Related

- [5dive Skills - Knowledge Compile and Dev Loop Setup](/hermes/skills/catalog/5dive-skills-setup)
- [OpenShell - Agent Runtime Sandbox Skills Setup](/hermes/skills/catalog/openshell-setup)
- [AAHL Skills - Smart Home & TTS Setup](/hermes/skills/catalog/aahl-skills-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read LICENSE.agents.yaml first; it is the summary an agent can act on, and the full terms are in LICENSE.
- Trigger skills with plain prompts, not `$skill-name` syntax; the README says the latter is unreliable.
- Use `--list` before `--all` so you know exactly what the installer detected.
- Keep the subconscious partition prompts under Git so every change to learned behavior has a diff and a revert.
- When an upgrade does not change partition prompts, skip the subconscious refresh; only refresh when release notes say prompts changed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
