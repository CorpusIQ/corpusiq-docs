---
title: "Embed AI Tool - Embedded Firmware Skill Suite Setup"
description: "leokemp223/embed-ai-tool: 14.1K combined installs across 27 listings; embedded MCU firmware skills for build, flash, debug and protocol workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/leokemp223-embed-ai-tool-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "embedded", "firmware", "mcu", "debugging"]
---

# Embed AI Tool - Setup Guide

**Source:** [leokemp223/embed-ai-tool](https://www.skills.sh/leokemp223/embed-ai-tool) via skills.sh - 14.1K combined installs across 27 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 1,126 stars, no LICENSE file, `master` branch, last pushed 2026-08-20, 24 skills at `skills/<name>/SKILL.md` plus `shared/`, `templates/` and `scripts/` (121 files).
**Category:** Embedded firmware development and MCU tooling
**Quality Tier:** 🟡 Yellow. 20 of 27 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

Embed AI Tool by LeoKemp223 is a skill suite that gives an AI assistant the full MCU firmware development flow, from multi-toolchain builds through flashing, debugging and protocol work. It covers Keil, IAR, CMake, PlatformIO, ESP-IDF and Makefile builds; OpenOCD, J-Link and Keil flashing; GDB and RTOS thread-aware debugging; serial monitor and shell; Modbus, CAN and VISA protocol debugging; a logic analyzer; memory and static analysis; and pipeline orchestration, across Linux, macOS and Windows.

The 24 skills are grouped into six categories: build, flash, debug, communications, analysis and orchestration. A single project typically uses only 4-7 of them, and the installer is designed around that: it analyzes the project first, recommends a subset, and refuses to bulk-copy everything without explicit confirmation.

## Installation

The repo README (Chinese, with an English mirror) makes the AI-assisted flow the default: paste a request to your assistant to install the skill from https://github.com/LeoKemp223/embed-ai-tool.git. The assistant then analyzes the project build system, debugger and protocol hints and offers recommended, all, categorized or custom selections before installing. The npx path (from INSTALL_EN.md) is:

```bash
npx skills add LeoKemp223/embed-ai-tool -g -y
```

For a selective install, name the skills explicitly:

```bash
npx skills add LeoKemp223/embed-ai-tool --skill build-cmake --skill flash-openocd -g -y
```

`-g` installs globally under `~/.claude/skills/`; omit it to install into the current project. The Python installer defaults to analyze-only and writes nothing until you confirm:

```bash
python3 scripts/install.py /path/to/your-project
python3 scripts/install.py /path/to/your-project --skills build-cmake flash-openocd serial-monitor
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| serial-monitor | 619 | Identify the correct serial port, capture logs and analyze firmware runtime state. |
| modbus-debug | 610 | Debug Modbus RTU/TCP devices: register read/write, slave scan and continuous monitoring. |
| build-platformio | 606 | Compile firmware through the PlatformIO CLI and locate the build artifact. |
| build-keil | 602 | Compile firmware through the Keil MDK CLI, parsing project files to locate the artifact. |
| rtos-debug | 595 | Thread-aware debugging for FreeRTOS/RT-Thread/Zephyr: task lists, stack watermark and deadlock detection. |
| flash-platformio | 595 | Flash firmware to the target board using the platformio.ini upload settings. |
| workflow | 594 | Chain multiple skills into compile + flash + monitor or compile + flash + debug pipelines. |
| flash-keil | 593 | Flash firmware through the Keil MDK built-in debugger using the project's flash algorithm. |
| debug-platformio | 593 | GDB debugging through PlatformIO's built-in debug support, with crash analysis. |
| debug-gdb-openocd | 592 | Start or attach a GDB session via OpenOCD for download, online debug or crash inspection. |
| build-cmake | 592 | Configure and build a CMake-based firmware project and locate the artifact. |
| memory-analysis | 590 | Parse .map files or ELF for memory usage reports, symbol size ranking and version diff. |
| static-analysis | 588 | Run cppcheck, clang-tidy or GCC analyzer and MISRA-C compliance checks on C/C++. |
| flash-idf | 588 | Flash firmware to ESP32 chips through the ESP-IDF toolchain or start a debug session. |
| build-idf | 586 | Configure a target chip and build an ESP-IDF project via idf.py build. |
| flash-openocd | 584 | Flash firmware through OpenOCD using a detected or explicitly specified probe and artifact. |

The remaining 11 indexed listings range from 6 to 582 installs.

## Why This Matters for Hermes Agents

Firmware work is toolchain-heavy and error-prone: a Keil project, an ESP-IDF project and a CMake project each need different build, flash and debug incantations. This suite turns that menu into skill-level units a builder agent can invoke by name, with the shared contracts layered underneath so one skill's output feeds the next.

The strongest design decision is the shared context model. Every skill reads and writes the same Project Profile, Handoff Contract and Command Outcome Schema, and failures map onto a common taxonomy with a recommended next action. That makes pipelines like compile + flash + monitor reproducible instead of ad hoc.

The analyzer-and-confirm installer is also worth copying: it refuses to dump 24 skills into a project, which keeps `.claude/skills/` clean and collaborators happy. For embedded agents, the protocol skills (Modbus, CAN, VISA) are the rarest coverage, since most agent skill catalogs stop at web and data.

## Usage

| You say | What happens |
|---|---|
| "Compile and flash my Keil project" | Detects the Keil project and target chip, runs build-keil and flash-keil, reports the artifact and verifies the reset. |
| "Watch the serial output" | serial-monitor identifies the port (e.g. COM3 at 115200) and captures the log stream. |
| "Debug this UART issue" | debug-gdb-openocd (or the J-Link variant) sets a breakpoint and inspects the mismatch, e.g. baud rate 9600 vs expected 115200. |
| "Build, flash and debug this CMake project" | workflow chains build-cmake + flash-openocd + debug-gdb-openocd as one pipeline. |
| "/build-idf" | Configures the ESP-IDF target and builds via idf.py build. |
| "Scan the Modbus bus" | modbus-debug reads and writes registers, scans slaves and monitors traffic. |
| "Check MISRA compliance on this C code" | static-analysis runs cppcheck/clang-tidy/GCC analyzer with a MISRA-C quick reference. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/LeoKemp223/embed-ai-tool/master/skills/serial-monitor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/LeoKemp223/embed-ai-tool/master/skills/build-cmake/SKILL.md | head -12
```

After installing, run `python3 scripts/install.py /path/to/your-project --status` to list what is installed, or `npx skills ls -g` for a global install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| serial-monitor | Pass | Pass | Pass |
| modbus-debug | Pass | Pass | Pass |
| build-platformio | Pass | Pass | Pass |
| build-keil | Pass | Pass | Pass |
| rtos-debug | Pass | Pass | Pass |
| flash-platformio | Pass | Pass | Pass |
| workflow | Pass | Pass | Pass |
| flash-keil | Pass | Pass | Pass |
| debug-platformio | Pass | Pass | Pass |
| debug-gdb-openocd | Pass | Pass | Pass |
| build-cmake | Pass | Pass | Pass |
| memory-analysis | Pass | Pass | Pass |
| static-analysis | Pass | Pass | Pass |
| flash-idf | Warn | Pass | Pass |
| build-idf | Pass | Pass | Pass |
| flash-openocd | Pass | Pass | Pass |
| build-iar | Pass | Pass | Pass |
| debug-jlink | Pass | Pass | Pass |
| flash-jlink | Pass | Pass | Pass |
| can-debug | Pass | Pass | Pass |

The sample covers 20 of 27 indexed listings. Of the 60 sampled verdicts, 59 Pass and 1 Warn (flash-idf on the Gen Agent Trust Hub); no sampled skill carries a Fail. Seven indexed listings are not sampled, so re-check their pages before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 14,120 combined installs across 27 indexed listings; 1,126 GitHub stars; no LICENSE file; last pushed 2026-08-20. Counts drift over time.
- The install index outruns the tree: three indexed listings (stm32-hal-development, peripheral-driver, your-skill-name) have no matching skill directory in the current tree, and your-skill-name is the template placeholder from templates/skill-template.
- The repo has no LICENSE file, so treat it as source-available until a license grant is added.
- The primary docs are Chinese (README.md) with English mirrors (README_EN.md, INSTALL_EN.md); the sampled skill descriptions are Chinese and were translated for this guide.
- The default installer is analyze-only and requires explicit confirmation or `--skills`/`--yes` to write files, by design.
- The default branch is `master`, not `main`; keep it in raw URLs.

## Related

- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)
- [Embedded Skills - Firmware and Debugger Setup](/hermes/skills/catalog/embeddedskills-setup)
- [Agent Desktop - Computer Use for Agents Setup](/hermes/skills/catalog/agent-desktop-setup)
- [Stageshow - Faux Product UI Skill Setup](/hermes/skills/catalog/benjitaylor-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the installer with no arguments first; it prints project detection and a recommended subset and writes nothing, so you confirm the 4-7 skills your project actually needs.
- Pin tool paths up front with `python3 scripts/em_config.py set <tool> <path>` (e.g. openocd or Keil UV4) so build and flash skills find the toolchain.
- Drive multi-step jobs through /workflow rather than invoking each skill by hand.
- With npx, install selectively (`--skill build-cmake --skill flash-openocd`) to avoid polluting `.claude/skills/`.
- After install, confirm with `python3 scripts/install.py <project> --status`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
