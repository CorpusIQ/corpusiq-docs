---
title: "Home Assistant Add-ons Skills - Setup Guide"
description: "bradsjm/hassio-addons: 4.6K combined installs across 7 listings; Home Assistant automation, dashboard, ESPHome and integration skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bradsjm-hassio-addons-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "home assistant", "smart home", "automation", "esphome"]
---

# Home Assistant Add-ons Skills - Setup Guide

**Source:** [bradsjm/hassio-addons](https://www.skills.sh/bradsjm/hassio-addons) via skills.sh - 4.6K combined installs across 7 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 47 stars, MIT license, `main` branch, last pushed 2026-12-15; the repository is a Home Assistant add-on repo (Hyperion.NG, MCPX and T3 Code containers) with no `skills/` directory, so the seven indexed skills are served from the skills.sh index rather than from SKILL.md files in the 59-file tree.
**Category:** Home Assistant / smart home automation
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 17 Pass, 3 Warn, 1 Fail.

On GitHub, bradsjm/hassio-addons is a Home Assistant add-on repository: it ships container definitions for the Hyperion.NG ambient-lighting daemon, an MCPX add-on and a T3 Code add-on. On skills.sh, the same source is indexed as seven Home Assistant agent skills that span automations, dashboards, entities and services, ESPHome, integrations, custom-integration development and AWTRIX device management.

The indexed skills are built around ha-mcp, the Home Assistant Model Context Protocol server: several descriptions map plain-language requests to ha-mcp automation, dashboard, entity and system tools. That makes the suite a workflow layer for driving a live Home Assistant instance through an agent, rather than a set of self-contained coding skills.

One layout fact matters before installing: the seven indexed listings have no SKILL.md counterpart in the current repository tree. The descriptions below come from the skills.sh index pages, while the repository itself only documents its add-ons.

## Installation

The repository README carries no `npx skills add` line; it documents the Home Assistant add-on store flow (Settings, then Add-ons, then Add-on store, then Repositories, then add `https://github.com/bradsjm/hassio-addons`). The skills.sh listing command is:

```bash
npx skills add bradsjm/hassio-addons
```

Because the current tree holds no SKILL.md files, the skills CLI serves the seven listings from the skills.sh index rather than from files in the repository.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| home-assistant-automation-scripts | 782 | Automations, scripts and blueprints: triggers, conditions, actions and run modes mapped to ha-mcp automation/script tools. |
| home-assistant-dashboards-cards | 731 | Lovelace dashboards and cards: views, sections, card types, resources and HACS cards mapped to ha-mcp dashboard tools. |
| home-assistant-entities-services | 669 | Entity discovery, states, helpers, labels, groups and service calls via ha-mcp tools. |
| home-assistant-esphome | 652 | ESPHome provisioning, adoption, entity naming, encryption keys, OTA updates and offline-device troubleshooting. |
| home-assistant-integrations-addons | 614 | Integrations, add-ons, updates, reloads/restarts and system health mapped to ha-mcp tools. |
| home-assistant-custom-integration | 587 | Scaffolding and checklists for building or reviewing custom integrations from the included example templates. |
| home-assistant-awtrix | 556 | Manage AWTRIX 3 devices: file upload, flash usage, Wi-Fi config, LiveView and LaMetric icon import. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Home Assistant is a state machine with thousands of entities, and most of the useful work an agent can do there is mapping a natural-language request onto the right entity, service or automation. These skills encode exactly that mapping, so an agent does not have to rediscover which ha-mcp tool to reach for when a user says "turn on the porch light at sunset" or "add a card for this sensor".

The ESPHome and custom-integration skills cover the other half of the loop: provisioning new devices and scaffolding new integrations, which is where most of the underlying YAML and Python work happens. Together the listings span both the runtime-operations side and the build side of a Home Assistant setup.

The drift is worth understanding before you rely on the skills.sh data: the install counts and descriptions are real skills.sh index data, but the repository tree no longer carries the source SKILL.md files. Treat this listing as a skills.sh-served capability and confirm the current index before wiring it into a long-lived workflow.

## Usage

| You say | What happens |
|---|---|
| "Turn on the hallway light at sunset every day" | Selects home-assistant-automation-scripts and maps the request to ha-mcp automation tools for triggers and actions. |
| "Add a temperature card to my dashboard" | Uses home-assistant-dashboards-cards to pick the card type and structure the Lovelace view. |
| "Rename this sensor and put it in a group" | Uses home-assistant-entities-services for entity discovery, labels and groups. |
| "Adopt this new ESP32 with ESPHome" | Uses home-assistant-esphome for provisioning, adoption and encryption-key handling. |
| "Check which add-ons need an update" | Uses home-assistant-integrations-addons for updates and system health via ha-mcp tools. |
| "Scaffold a custom integration for my device" | Uses home-assistant-custom-integration checklists and example templates. |
| "Upload a custom icon to my AWTRIX display" | Uses home-assistant-awtrix file and LaMetric import endpoints. |

## Verification

The repository has no SKILL.md files to fetch; confirm the source and index instead:

```bash
curl -fsSL https://raw.githubusercontent.com/bradsjm/hassio-addons/main/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/bradsjm/hassio-addons/main/AGENTS.md | head -20
```

Both files return 200 and document the add-on repository. The seven skill descriptions live on the skills.sh index pages (for example `https://skills.sh/bradsjm/hassio-addons/home-assistant-automation-scripts`); open each before relying on it, since the descriptions reference ha-mcp tools that must be available in your environment.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| home-assistant-automation-scripts | Pass | Pass | Pass |
| home-assistant-dashboards-cards | Fail | Pass | Warn |
| home-assistant-entities-services | Pass | Pass | Pass |
| home-assistant-esphome | Pass | Pass | Pass |
| home-assistant-integrations-addons | Pass | Pass | Pass |
| home-assistant-custom-integration | Pass | Pass | Warn |
| home-assistant-awtrix | Warn | Pass | Pass |

The sample covers 7 of 7 indexed listings. Six of seven pass the Gen Agent Trust Hub, with home-assistant-dashboards-cards carrying a Fail and home-assistant-awtrix a Warn; Snyk flags two listings with Warn. The skills drive a live Home Assistant instance through ha-mcp, so review each skill's security page before granting it access to your instance.

## Limitations

- Snapshot data, verified 2026-12-18: 4,591 combined installs across 7 indexed listings; 47 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The seven indexed skills have no SKILL.md counterpart in the current repository tree; the repository only ships add-on containers, so the skills themselves are served from the skills.sh index.
- The skills describe workflows that call ha-mcp tools; without a running Home Assistant instance and the ha-mcp server, they can only advise, not act.
- One listing carries a Gen Agent Trust Hub Fail (home-assistant-dashboards-cards) and one a Warn (home-assistant-awtrix); verify both before granting access to a production instance.
- The repository is a Home Assistant add-on repo first; add-on installs use the Home Assistant add-on store, not the skills CLI.

## Related

- [Home Assistant Skills - Automation Setup Guide](/hermes/skills/catalog/home-assistant-skills-setup)
- [Civitai Skills - Open Source Platform Dev Workflows](/hermes/skills/catalog/civitai-skills-setup)
- [Kapso Agent Skills - WhatsApp Business Setup](/hermes/skills/catalog/gokapso-agent-skills-setup)
- [Okou Skills - Integration and Automation Skills Setup](/hermes/skills/catalog/okou-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read each skill's skills.sh index page before installing; the descriptions name the ha-mcp tools each skill drives.
- Keep the ha-mcp server running and reachable from the agent before exercising the entity and automation skills.
- Use home-assistant-esphome for device adoption and encryption keys; it is the one skill that spans both YAML and device state.
- Treat home-assistant-custom-integration as a scaffold plus checklist, not a generator; verify generated code against your Home Assistant version.
- Re-check the skills.sh security pages before production use, especially for the listings flagged Warn or Fail.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
