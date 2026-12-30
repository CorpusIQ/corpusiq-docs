---
title: "WUJI CLI Skills - One Command to Operate Wuji Devices"
description: "wuji-technology/wuji-cli: 2.8K combined installs across 12 listings; WUJI CLI skills for data gloves and dexterous hands: control and calibration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wuji-technology-wuji-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "wuji", "robotics", "data gloves", "dexterous hands", "hardware"]
---

# WUJI CLI Skills - Setup Guide

**Source:** [wuji-technology/wuji-cli](https://www.skills.sh/wuji-technology/wuji-cli) via skills.sh - 2.8K combined installs across 12 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill per folder under `skills/<name>/SKILL.md` (three also ship an `agents/openai.yaml`), 18 files.
**Category:** WUJI device operations (robotics peripherals) - device control, calibration, health diagnostics, visualization, firmware and support.
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 26 Pass, 7 Warn, 3 Fail.

wuji-technology publishes the WUJI CLI, a single command-line tool for operating WUJI hardware (data gloves and dexterous hands) from the terminal. The skills suite wraps every CLI surface: device discovery and status, parameter read and write, real-time data subscription (EMF, tactile, IMU), glove calibration, health diagnostics, log export, firmware upgrade, SDK user profiles, and live visualization in the Rerun Web Viewer.

The skills.sh index lists 12 skills; the current `main` tree carries 9 of them, with three listings (wuji-cli-doctor-manual, wuji-cli-calibrate and wuji-cli-record) only present in earlier release tags. The GitHub README describes the full CLI; each skill scopes a single command group.

## Installation

Install the CLI first, then the skills. The GitHub README documents a `npx` path and an install script.

```bash
curl -fsSL https://get.wuji.tech/cli | bash
```

On Windows PowerShell:

```powershell
irm https://get.wuji.tech/cli.ps1 | iex
```

Install every skill with the skills CLI:

```bash
npx skills add wuji-technology/wuji-cli -g
```

Alternatively, use the install script (Linux or macOS):

```bash
curl -fsSL https://get.wuji.tech/skills | bash
```

or on Windows:

```powershell
irm https://get.wuji.tech/skills.ps1 | iex
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wuji-cli-base | 371 | Interact with WUJI devices via the CLI: list devices with status and firmware, read and write parameters, subscribe to real-time EMF, tactile and IMU data, and execute device actions by path. |
| wuji-cli-upgrade | 370 | Check device firmware, preview an update, install a catalog version, roll back to the backup partition, or inspect local update history. |
| wuji-cli-doctor | 370 | Run health checks: EMF disconnect detection, tactile dead pixel and bad row/column detection, a firmware version report, and device self-tests. |
| wuji-cli-user | 350 | Create, switch, list, rename or delete SDK user profiles, and export or import calibration bundles between machines. |
| wuji-cli-logs | 349 | Export, list, dump and locate device logs, including support bundles and device-side diagnostic snapshots. |
| wuji-cli-calib | 330 | Guide safe WUJI Glove calibration (hand model or tactile), interpret progress or errors, and inspect the resulting model. |
| wuji-cli-viz | 303 | Visualize live Hand 2 or Glove data in the Rerun Web Viewer: hand pose, per-taxel forces, per-finger resultant force and force history. |
| wuji-cli-support | 256 | Guided troubleshooting and a copy-paste support report for devices that freeze, disconnect or behave unexpectedly. |
| wuji-cli-doctor-manual | 77 | Run a Hand 2 thumb-opposition check to verify thumb-to-finger motion or investigate a possible hand mechanism issue. |
| wuji-cli-demo | 26 | List and run built-in Hand 2 demos (opposition replay and single- or dual-hand glove teleoperation) with wuji demo. |
| wuji-cli-calibrate | 16 | Guide Wuji Glove IK or tactile calibration and inspect the resulting IK model (older release; superseded by wuji-cli-calib). |
| wuji-cli-record | 4 | Record an already-running Glove to Hand 2 teleoperation session, inspect recording history, or export a recording into a support bundle. |

No indexed listings fall below the table cutoff; all 12 appear above.

## Why This Matters for Hermes Agents

WUJI hardware is physical and stateful, which makes it a poor fit for one-shot agent reasoning: a data glove has firmware versions, calibration models, SDK user profiles, live data streams and health state that all change between runs. These skills give a Hermes agent the exact command group for each task, so it queries real device state instead of assuming it.

The command surface is small but easy to misuse. `wuji user` manages named calibration profiles, not operating-system accounts, and deleting the wrong one is destructive. The wuji-cli-user skill pins that distinction so an agent never edits code or touches OS users when asked to "delete a user".

For hardware work, health checks come before action: wuji-cli-doctor flags EMF disconnects, dead tactile pixels and firmware drift before a calibration or an upgrade makes things worse. The support and logs skills close the loop by assembling the evidence a human support team needs.

## Usage

| You say | What happens |
|---|---|
| "List my WUJI devices and their status" | Loads wuji-cli-base and runs wuji device list to report each device and whether it is reachable. |
| "Calibrate my glove's tactile model" | Loads wuji-cli-calib and walks through wuji calib tactile, interpreting progress and errors. |
| "My glove keeps disconnecting" | Loads wuji-cli-doctor, then wuji-cli-support, and assembles a support report with logs and evidence. |
| "Upgrade the firmware on Hand 2" | Loads wuji-cli-upgrade and runs a dry-run preview before installing a catalog version. |
| "Show me live hand pose data" | Loads wuji-cli-viz and opens the Rerun Web Viewer on live Hand 2 or Glove data. |
| "Move my calibration to another machine" | Loads wuji-cli-user and exports the hand and tactile model bundle for import elsewhere. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wuji-technology/wuji-cli/main/skills/wuji-cli-base/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/wuji-technology/wuji-cli/main/skills/wuji-cli-calib/SKILL.md | head -8
```

After the CLI install, run `wuji device list` to confirm devices are discovered and reachable, then check the skill is present in the agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wuji-cli-base | Pass | Pass | Fail |
| wuji-cli-upgrade | Pass | Pass | Warn |
| wuji-cli-doctor | Pass | Pass | Warn |
| wuji-cli-user | Pass | Pass | Warn |
| wuji-cli-logs | Pass | Pass | Fail |
| wuji-cli-calib | Pass | Pass | Warn |
| wuji-cli-viz | Pass | Pass | Warn |
| wuji-cli-support | Pass | Pass | Fail |
| wuji-cli-doctor-manual | Pass | Pass | Pass |
| wuji-cli-demo | Pass | Pass | Warn |
| wuji-cli-calibrate | Pass | Pass | Warn |
| wuji-cli-record | Pass | Pass | Pass |

The sample covers all 12 indexed listings, with 26 Pass, 7 Warn and 3 Fail across the three scanners. Gen Agent Trust Hub and Socket are clean across the board (all Pass); the three Fail cells and all seven Warn cells are Snyk results, with the Fail cells in wuji-cli-base, wuji-cli-logs and wuji-cli-support.

## Limitations

- Snapshot data, verified 2026-12-30: 2,822 combined installs across 12 indexed listings; 6 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- Three indexed listings (wuji-cli-doctor-manual, wuji-cli-calibrate and wuji-cli-record) have no directory in the current `main` tree; their SKILL.md files live only in earlier release tags.
- The WUJI CLI itself is a prerequisite: skills route to the `wuji` executable, and the GitHub README says to run `wuji update --skills` first so skills match the installed CLI version.
- Hardware is required for most skills to do real work; device control, calibration and visualization need a WUJI Hand 2 or Glove on the same network or USB.
- The sampled verdicts cover all 12 listings, but skills.sh verdicts are point-in-time; re-check before production use.

## Related

- [Robotics Agent Skills - Production-Grade ROS1/ROS2 Skills](/hermes/skills/catalog/robotics-agent-skills-setup)
- [NVIDIA Skills - Physical AI and Robotics Agent Suite](/hermes/skills/catalog/nvidia-skills-setup)
- [Rerun Agent Skills - Robotics Data and Viewer Setup](/hermes/skills/catalog/rerun-io-rerun-setup)
- [KiStack - KiCad Hardware Design Skills Setup](/hermes/skills/catalog/kistack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `wuji device list` after install to confirm discovery before any skill assumes a device is present.
- Keep `wuji update --skills` current so the skills match the installed CLI version; the GitHub README calls this out explicitly.
- Treat `wuji user` as calibration profiles only; never let an agent touch OS users to satisfy a "delete a user" request.
- Pair wuji-cli-doctor with any hardware action so health checks run before calibration or firmware changes.
- Use wuji-cli-support to assemble a copy-paste report instead of sending raw logs to support@wuji.tech.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
