---
title: "ACE Studio Agent Skills - AI Music Studio Setup"
description: "Setup guide for beatmagic/acestudio_agent_plugin: 1.5K combined installs across 4 listings; official agent skills for ACE Studio, the AI music studio."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/beatmagic-acestudio-agent-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "music production", "audio", "ai music"]
---

# ACE Studio Skills - Setup Guide

**Source:** [beatmagic/acestudio_agent_plugin](https://www.skills.sh/beatmagic/acestudio_agent_plugin) via skills.sh - 1.5K combined installs across 4 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 7 stars, MIT license, `main` branch, last pushed 2026-09-18. Four SKILL.md files under `skills/` (ace-studio-features, ace-studio-setup, ace-studio-workflows, ace-studio-audio-plugins), one per skill, with Claude Code and Codex plugin manifests plus a marketplace.json for each harness.

**Category:** AI music studio control and production

**Quality Tier:** 🟡 Beta - 0 Fail cells and 1 Warn cell across 4 sampled verdicts.

beatmagic/acestudio_agent_plugin ships the official agent skills for ACE Studio, the all-in-one AI music studio. The four skills let an agent create and edit a music project through ACE Studio's CLI and MCP surface: tracks, vocals, instruments, effects, stems, and exports. ace-studio-features explains what each feature does and when to reach for it, ace-studio-workflows sequences those features into end-to-end jobs, and ace-studio-audio-plugins drives the hosted VST3/AU and built-in effects.

The suite installs as a plugin in Claude Code or Codex, or through the skills CLI in any skills-capable agent. Three of the four sampled security verdicts are Pass; ace-studio-workflows carries one Warn on Snyk. The repository carries an MIT license.

## Installation

Paste this prompt into your agent; it picks the right route for the harness it is running in:

```text
Install ACE Studio agent plugin/skills from https://github.com/BeatMagic/acestudio_agent_plugin so I can connect ACE Studio with you. See its AGENTS.md for the instructions. Then help me set up the CLI/MCP connection if you didn't get it now.
```

For Claude Code, install through the plugin marketplace:

```text
/plugin marketplace add BeatMagic/acestudio_agent_plugin
/plugin install acestudio@acestudio
```

For Codex:

```text
codex plugin marketplace add BeatMagic/acestudio_agent_plugin
codex plugin add acestudio@acestudio
```

For harnesses without a plugin, install the skills with the skills CLI:

```text
npx skills add BeatMagic/acestudio_agent_plugin
```

The plugin routes install only the skills; the CLI/MCP connection to ACE Studio still has to be set up separately (click Connect to Agents in ACE Studio's bottom-right toolbar).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ace-studio-features | 374 | What each ACE Studio feature does and when to reach for it: track types, audio effects, Vocal Synth, AI Instruments, generative kits, and utilities like Stem Splitter and Voice Changer. |
| ace-studio-setup | 373 | Guiding the agent to connect to ACE Studio when the acestudio-cli or ACE Studio MCP tools are not set up. |
| ace-studio-workflows | 372 | End-to-end workflows: the order to run features in, which feature at each step, and where work leaves Studio for an external tool. |
| ace-studio-audio-plugins | 369 | Driving hosted third-party VST3/AU instruments and built-in effects through Studio's computer use, plus parameter, state, and preset tools. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

The hard part of agent music production is not the model; it is knowing which feature to reach for and in what order. ACE Studio bundles that knowledge into four skills. ace-studio-features is the reference for what each feature does, ace-studio-workflows sequences features into a whole song, a reworked imported audio file, or printable sheet music, and ace-studio-audio-plugins covers the plugins that live only inside Studio's interface.

ace-studio-setup closes the bootstrapping gap: it guides the agent through connecting to ACE Studio when the CLI or MCP tools are not there yet. The pairings are deliberate: features answers what, workflows answers in what order, and setup answers how to get connected. For a builder wiring a Hermes agent to a DAW-like surface, this is a ready-made, maintained skill layer.

## Usage

| You say | What happens |
|---|---|
| "Connect ACE Studio to this agent" | ace-studio-setup guides the connection through the CLI or MCP when the tools are not set up. |
| "Write me a song" | ace-studio-workflows sequences features into a full song and aligns the project to it. |
| "Add a vocal track with a singer" | ace-studio-features explains track types, Vocal Synth, and the voice library to pick a sound source. |
| "Load this VST3 plugin and tweak its preset" | ace-studio-audio-plugins drives the plugin through Studio's computer use and the parameter and preset tools. |
| "Split these stems" | ace-studio-features points to the Stem Splitter utility and when to use it. |
| "Turn this project into sheet music" | ace-studio-workflows converts the finished project into printable sheet music. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/BeatMagic/acestudio_agent_plugin/main/skills/ace-studio-features/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ace-studio-features | Pass | Pass | Pass |
| ace-studio-setup | Pass | Pass | Pass |
| ace-studio-workflows | Pass | Pass | Warn |
| ace-studio-audio-plugins | Pass | Pass | Pass |

The sample covers 4 of the 4 indexed listings. ace-studio-workflows carries one Warn cell on Snyk; the other three skills are Pass across the board.

## Limitations

- Snapshot data, verified Dec 12, 2026: 1,488 combined installs across 4 indexed listings; 7 GitHub stars; MIT; last pushed 2026-09-18. Counts drift over time.
- The README flags the plugin as experimental; things may change under the hood, and it updates quickly.
- Run the agent and ACE Studio on the same machine; the skills drive Studio's local CLI and MCP surface.
- The plugin routes install only the skills; the CLI/MCP connection to ACE Studio must still be set up separately.
- ace-studio-workflows carries a Snyk Warn in the sampled verdicts; re-check before production use.

## Related

- [MiniMax Music 3 - Music Caption Rewriter Skill Setup](/hermes/skills/catalog/minimax-music3-setup)
- [Ecliptic AI Skills - Beat-Synced Video Editing Setup](/hermes/skills/catalog/ecliptic-ai-skills-setup)
- [RunComfy Agent Skills](/hermes/skills/catalog/runcomfy-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with the plugin route for Claude Code or Codex so the skills update through the marketplace; the manual copy route does not update with the repository.
- Pair ace-studio-features (what a feature does) with ace-studio-workflows (the order to do things in) for any multi-step request.
- Ask "write me a song" to exercise the end-to-end workflow, or "I have this audio and I want to..." for reworking an imported file.
- Keep the agent and ACE Studio on the same machine; the skills drive Studio's local surface.
- Re-check the security pages on skills.sh before production use; ace-studio-workflows carries a Snyk Warn.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
