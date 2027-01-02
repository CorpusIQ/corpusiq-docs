---
title: "Game RE Skills - Reverse Engineering Suite Setup"
description: "juzorei/game-re-skills: 1.1K combined installs across 96 listings; game reverse-engineering skills plus a sigtool CLI to verify results."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/juzorei-game-re-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "reverse engineering", "game modding", "memory reading", "signatures"]
---

# Game RE Skills - Setup Guide

**Source:** [juzorei/game-re-skills](https://www.skills.sh/juzorei/game-re-skills) via skills.sh - 1.1K combined installs across 96 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 4 stars, MIT license, main branch, last pushed 2026-12-27, one skill per folder under `skills/` each with its own SKILL.md, references and scripts, 909 files.
**Category:** Game reverse engineering: pointer chains, AOB signatures, Unreal and Unity offsets, memory readers, patch recovery, plus the sigtool verification CLI
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 51 Pass, 8 Warn, 1 Fail.

game-re-skills packages offline game reverse engineering as small, task-scoped skills for coding agents: pointer chains, array-of-bytes signatures, Unreal and Unity offsets, external memory readers and patch-day recovery. Each skill works on local exports you already have, and the companion `sigtool` CLI verifies the offsets and signatures the skills produce.

The suite also ships a browser workbench that compares saves, frame times and translation placeholders with no install, plus 68 standalone Python tools. The skills target offline game data, file formats, software compatibility and measurements, and are explicit about what they do not cover (live capture, proprietary decoders and network debugging).

## Installation

```bash
npx skills add juzorei/game-re-skills
```

Install one skill by name instead:

```bash
npx skills add juzorei/game-re-skills --skill savegame-diff
```

Skills run with Python 3.11+ from a checkout or the extracted skills ZIP. The catalog also ships a standalone HTML page you can open in a browser with no server, and a workbench that runs examples in the page.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unity-il2cpp-offsets | 61 | Get from a Unity build to class field offsets, method RVAs and static pointers; dump with Il2CppDumper or Cpp2IL. |
| external-memory-reader | 56 | Turn offsets, pointer chains and signatures into a read-only external Python reader for a Windows game process. |
| aob-signatures | 55 | Build array-of-bytes signatures that survive patches and resolve addresses or struct offsets. |
| cheat-engine-pointer-chains | 54 | Turn a visible in-game value into a Cheat Engine pointer chain that survives restarts. |
| unreal-sdk-offsets | 50 | Get from an Unreal 4/5 executable to working offsets for an external reader or mod. |
| game-patch-recovery | 49 | Recover a mod, reader, trainer or bot after a game update breaks it. |
| replay-desync | 10 | Locate the earliest state difference at a shared simulation tick in two offline replay CSVs. |
| game-log-triage | 10 | Turn an offline game, mod loader or editor log into a short evidence-backed failure timeline. |
| unreal-runtime-memory | 10 | Sample a known Actor and process memory in a UE5 Debug or Development build you control. |
| unreal-asset-dependencies | 10 | Trace why an Unreal map, material or Data Asset is missing after cooking or migration. |
| unity-yaml-references | 10 | Trace missing scripts, materials, prefabs and sub-assets in Unity text-serialized files. |
| unity-runtime-memory | 10 | Read a known GameObject's live state and Unity allocator counters in your own build. |
| string-table-analysis | 10 | Determine how an offline game's plain string pool stores and references text. |
| savegame-diff | 10 | Compare offline JSON saves before and after one action, optionally with an idle control save. |
| runtime-snapshot-diff | 10 | Compare two local JSON debug snapshots exported by your own game during one session. |
| native-dependency-analysis | 10 | Compare a native library's direct dependency names with your local build package manifest. |
| native-binary-inventory | 10 | Inventory PE, ELF and Mach-O library headers in your own local builds. |
| mod-load-order | 10 | Sort an offline mod list using loader manifests and explain missing dependencies and cycles. |
| mod-file-conflicts | 10 | Compare local mod file manifests for shared logical game paths and predict overrides. |
| localization-audit | 10 | Audit decoded game string catalogs across locales and patches. |
| godot-scene-references | 10 | Trace broken Godot .tscn and .tres references after a move, rename or export. |
| godot-runtime-memory | 10 | Observe a live Node3D, static memory, node count and orphan nodes in your own Godot 4 debug project. |
| frame-time-regression | 10 | Compare two local frame-time CSV exports and report median, p95, p99 and over-budget frames. |
| coordinate-system-calibration | 10 | Calibrate a 2D map against exported world landmarks; produces a checked offline transform. |
| chunked-file-map | 10 | Map the sections of an unprotected game data file from a chunk directory or tag-length stream. |
| binary-record-layout | 10 | Infer a fixed-size record layout from several plain offline game data exports. |

The remaining 70 indexed listings range from 8 to 9 installs.

## Why This Matters for Hermes Agents

Reverse engineering work is full of false confidence: a hardcoded address that breaks on the next patch, a pointer chain that resolves on one machine and not another, or a parser that drifts after the first row. These skills encode the discipline that keeps the result reproducible: pick a stable anchor, wildcard the displacements that move, and verify with `sigtool` before trusting an offset.

The verification loop is the real value for builders. `sigtool scan`, `suggest` and `check` turn "my signature looks right" into "the signature matches exactly once on the new build", and game-patch-recovery uses that same check to rebuild offsets after an update. An agent that works this way survives the next game patch instead of quietly reading garbage.

The skills are also honest about scope. Each one names what it does not cover (live capture, proprietary decoders, network debugging), so an agent routes to the right tool instead of forcing a save-diff skill to decode a proprietary replay format.

## Usage

| You say | What happens |
|---|---|
| "My pointer broke after the game patched" | Loads aob-signatures and game-patch-recovery to rebuild the signature against the new build. |
| "Turn my Cheat Engine pointers into a Python reader" | Loads external-memory-reader and writes a read-only reader with ctypes or pymem. |
| "Which mod replaces the same file?" | Loads mod-file-conflicts and compares manifests for shared logical game paths. |
| "Where did my replays desync?" | Loads replay-desync and finds the first divergent tick in the CSV exports. |
| "What changed after I picked up a coin?" | Loads savegame-diff and compares the save against a no-action control. |
| "The game loads the wrong texture" | Loads game-log-triage, then compares paths with mod-file-conflicts. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/juzorei/game-re-skills/main/skills/savegame-diff/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/juzorei/game-re-skills/main/skills/aob-signatures/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording and scope limits.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unity-il2cpp-offsets | Pass | Pass | Fail |
| external-memory-reader | Pass | Pass | Warn |
| aob-signatures | Warn | Pass | Pass |
| cheat-engine-pointer-chains | Warn | Pass | Pass |
| unreal-sdk-offsets | Pass | Pass | Warn |
| game-patch-recovery | Pass | Pass | Pass |
| replay-desync | Pass | Pass | Pass |
| game-log-triage | Pass | Pass | Warn |
| unreal-runtime-memory | Pass | Pass | Pass |
| unreal-asset-dependencies | Pass | Pass | Pass |
| unity-yaml-references | Pass | Pass | Pass |
| unity-runtime-memory | Pass | Pass | Pass |
| string-table-analysis | Pass | Pass | Pass |
| savegame-diff | Pass | Pass | Pass |
| runtime-snapshot-diff | Pass | Pass | Pass |
| native-dependency-analysis | Pass | Pass | Pass |
| native-binary-inventory | Pass | Pass | Pass |
| mod-load-order | Pass | Pass | Warn |
| mod-file-conflicts | Pass | Pass | Warn |
| localization-audit | Pass | Pass | Warn |

The sample covers 20 of 96 indexed listings, with 51 Pass, 8 Warn and 1 Fail across the three scanners. The single Fail cell is unity-il2cpp-offsets on Snyk; the Warn cells sit on aob-signatures and cheat-engine-pointer-chains (Gen Agent Trust Hub) and several Snyk cells. The other 76 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 1,133 combined installs across 96 indexed listings; 4 GitHub stars; MIT; last pushed 2026-12-27. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Several skills are read-only by design and refuse live capture, proprietary decoders and network debugging; check each skill's stated scope.
- The skills target offline exports you already have; they do not fetch or bypass anything at runtime.
- The catalog counts 110 skills while skills.sh indexes 96 listings, so the exact catalog size differs by source.

## Related

- [Unity AI Skills - Official 29-Skill Game Dev Suite](/hermes/skills/catalog/unity-ai-skills-setup)
- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)
- [Awesome Reverse-Engineered - RE Tool Search Setup](/hermes/skills/catalog/alexgaoth-awesome-reverse-engineered-setup)
- [REA-Web Skills - Reverse Engineer Any Website Setup](/hermes/skills/catalog/atharvsinh-codez-rea-web-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Run `sigtool check` against both the old and new build after any update, before trusting an offset.
- Keep a no-action control save when diffing saves, so background changes do not read as your action.
- Read each skill's "not for" list first; they are explicit about what they refuse to do.
- Use the browser workbench for a quick save or frame-time comparison without installing anything.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
