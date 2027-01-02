---
title: "Aurora Smart Home Skills - Home Automation Suite Setup"
description: "tonylofgren/aurora-smart-home: 0.6K combined installs across 9 listings; smart home specialists for Home Assistant, ESPHome and Node-RED."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tonylofgren-aurora-smart-home-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "home assistant", "esphome", "node-red"]
---

# Aurora Smart Home Skills - Setup Guide

**Source:** [tonylofgren/aurora-smart-home](https://www.skills.sh/tonylofgren/aurora-smart-home) via skills.sh - 0.6K combined installs across 9 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 116 stars, MIT license, `main` branch, last pushed 2026-12-16, seven skill folders (`aurora/`, `esphome/`, `node-red/`, `home-assistant/`, `ha-dashboard-design/`, `ha-integration-dev/`, `api-catalog/`), 912 files.
**Category:** Smart home specialists (Home Assistant automations and dashboards, ESPHome firmware, Node-RED flows, HACS integrations)
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 12 Pass, 2 Warn, 1 Fail.

Aurora Smart Home is a Claude Code plugin that routes every smart home request to a specialist backed by verified reference data. Home Assistant automations and dashboards, ESPHome firmware, HACS-ready Python integrations, and Node-RED flows are checked before code is generated, so reserved GPIO pins, I2C address collisions, missing entities and broken syntax are refused with a concrete fix instead of shipped as silent failures.

The orchestrator skill (`aurora`) decides which specialist to invoke and hands multi-skill projects off through a shared snapshot, so the entity a firmware build creates is the entity an automation triggers on and a dashboard shows. The same specialists also install into OpenAI Codex.

## Installation

The README installs Aurora as a Claude Code plugin. In Claude Code 2.1.275 or later, one command:

```bash
/plugin install aurora --marketplace tonylofgren/aurora-smart-home
```

Older Claude Code uses two commands (`/plugin marketplace add tonylofgren/aurora-smart-home` then `/plugin install aurora@aurora-smart-home`). From the terminal, `claude plugin install aurora --marketplace tonylofgren/aurora-smart-home` also works. For OpenAI Codex:

```bash
codex plugin marketplace add https://github.com/tonylofgren/aurora-smart-home.git
codex plugin add aurora@aurora-smart-home
```

The README carries no `npx skills add` line; for any harness that supports Agent Skills, the skills.sh listing command is:

```bash
npx skills add tonylofgren/aurora-smart-home
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ESPHome | 121 | ESPHome device configuration, firmware and IoT product development across ESP32, RP2040, nRF52 and other chips. |
| Node-RED | 106 | Visual automation flows for Home Assistant, from flow JSON and function nodes to timer patterns and error handling. |
| Home Assistant YAML | 105 | Home Assistant YAML configuration and automation: automations, blueprints, scripts, scenes, templates and dashboards. |
| aurora | 81 | Routing layer for all smart home skills; invoke it first so it picks the right specialist for the request. |
| HA Dashboard Design | 70 | Bespoke Home Assistant dashboards with original layouts, CSS themes and button-card templates. |
| HA Integration Dev | 68 | Custom integration development in Python: custom_components, config_flow, OAuth2 and HACS publishing. |
| API Catalog | 53 | Reference guide for connecting external APIs to Home Assistant via Node-RED, YAML or custom integrations. |
| home-assistant-automation | 24 | No matching directory in the current tree; the listing carries an install count but no in-repo SKILL.md. |
| esphome-devices | 7 | No matching directory in the current tree; the listing carries an install count but no in-repo SKILL.md. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Smart home codegen is full of plausible-but-wrong answers: reserved pins, colliding I2C addresses, entities an automation references but nothing creates, and Home Assistant syntax that changed across releases. Aurora wraps that in a specialist-plus-validator design where the reference data, not the model's memory, decides whether a pin or entity is safe.

For Hermes agents, the routing layer is the reusable idea: a first skill that reads the request, picks a specialist, and coordinates multi-skill builds through one shared snapshot. That keeps a "build a sensor that shows on a dashboard and triggers automations" request coherent end to end instead of three independent answers.

The suite is also dependency-light: it is markdown and JSON with no runtime dependencies, so an agent can load the specialists without installing a service.

## Usage

| You say | What happens |
|---|---|
| "Build a motion light for my hallway" | Loads aurora, then routes firmware, automation and dashboard work to the right specialists. |
| "Write ESPHome firmware for an ESP32 sensor" | Loads ESPHome and validates board and pins before writing YAML. |
| "Automate my lights at sunset" | Loads Home Assistant YAML and writes a modern triggers and actions automation. |
| "Make a dashboard that does not look stock" | Loads HA Dashboard Design and applies a CSS theme and button-card templates. |
| "Connect my Spotify account to Home Assistant" | Loads API Catalog and walks the auth and endpoint for the integration. |
| "Build a custom integration for the Acme cloud API" | Loads HA Integration Dev and scaffolds the custom_components structure with config flow. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tonylofgren/aurora-smart-home/main/aurora/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/tonylofgren/aurora-smart-home/main/home-assistant/SKILL.md | head -8
```

After installing, check the plugin is on the Installed tab, then run `/aurora:aurora` and confirm the specialist loads.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ESPHome | Pass | Pass | Warn |
| Node-RED | Pass | Pass | Pass |
| Home Assistant YAML | not parsed | not parsed | not parsed |
| aurora | Pass | Pass | Fail |
| HA Dashboard Design | not parsed | not parsed | not parsed |
| HA Integration Dev | not parsed | not parsed | not parsed |
| API Catalog | not parsed | not parsed | not parsed |
| home-assistant-automation | Pass | Pass | Pass |
| esphome-devices | Pass | Pass | Warn |

The sample covers 9 of 9 indexed listings, with 12 Pass, 2 Warn and 1 Fail across the three scanners. Four listings (Home Assistant YAML, HA Dashboard Design, HA Integration Dev, API Catalog) return not parsed from all three scanners, so the counts reflect only the five parsed listings. The single Fail is aurora (Snyk); the two Warn cells are ESPHome and esphome-devices (Snyk).

## Limitations

- Snapshot data, verified 2027-01-01: 635 combined installs across 9 indexed listings; 116 GitHub stars; MIT; last pushed 2026-12-16. Counts drift over time.
- Two indexed listings (home-assistant-automation, esphome-devices) have no matching directory in the current tree, so their install counts cannot be cross-checked against a repo SKILL.md.
- Four of the nine listings carry no parsed security verdict from any scanner; treat them as unreviewed.
- Smart home output involves mains electricity, batteries and devices that control locks, water, heating and gas; the README's disclaimer limits liability and AI configs can still be wrong.
- The install path is plugin-oriented (Claude Code and Codex); a plain npx skills install is not documented in the README.

## Related

- [Home Assistant Skills - Automation Setup Guide](/hermes/skills/catalog/home-assistant-skills-setup)
- [Home Assistant Add-ons Skills - Setup Guide](/hermes/skills/catalog/bradsjm-hassio-addons-setup)
- [Balloob LLM Skills - Home Assistant and Ollama Setup](/hermes/skills/catalog/balloob-llm-skills-setup)
- [AAHL Skills - Smart Home & TTS Setup](/hermes/skills/catalog/aahl-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always invoke the aurora skill first; it routes to the right specialist and recommends a model to keep token use low.
- Ask for the result, not the skill name; Aurora picks the specialist from your request.
- Give one complete request ("motion light, sensor on ESP32, automation in Home Assistant, a dashboard tile") so the shared snapshot stays coherent.
- Keep a plain repo clone available to run Codex without a plugin install; AGENTS.md routes to the same SKILL.md files.
- Re-check the two not-parsed and two drift listings on skills.sh before depending on them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
