---
title: "Reverse Engineering Skills - 122 RE Agent Skills"
description: "dslsdzc/rev-skills: 8.6K combined installs across 96 listings; 122 reverse-engineering agent skills for malware, firmware and protocol analysis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dslsdzc-rev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "reverse engineering", "malware analysis", "security"]
---

# Reverse Engineering Skills - Setup Guide

**Source:** [dslsdzc/rev-skills](https://www.skills.sh/dslsdzc/rev-skills) via skills.sh - 8.6K combined installs across 96 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [dslsdzc/rev-skills](https://github.com/dslsdzc/rev-skills), 297 stars, Apache-2.0 license, branch main, last pushed 2026-10-11, not archived. Skills live under `.claude/skills/<name>/SKILL.md`, with a `.claude-plugin/marketplace.json` manifest for self-hosted plugin installation and a dual license split (see Limitations).

**Category:** Reverse Engineering Agent Skills - malware analysis, software reversing, firmware and embedded, protocol reversing, mobile apps, unpacking and deobfuscation, cracking, vulnerability research, managed code, forensics and CTF.

**Quality Tier:** 🟠 Orange. 17 Pass, 6 Warn, 1 Fail across 8 sampled skills; at least one skill fails a scanner.

rev-skills is a 122-skill reverse-engineering library from dslsdzc covering the whole reversing surface: malware analysis, software reversing, firmware and embedded targets, protocol reversing, mobile apps, unpacking and deobfuscation, cracking, vulnerability research, managed code, forensics and CTF. The skills are organized as 12 category gateways dispatching to 109 atomic skills, with `re-analyze` as the entry point that probes, identifies and orchestrates before dispatch. Every skill assumes an empty environment and carries its own cross-OS tool-install guidance, so an agent is not expected to already have x64dbg, Ghidra, Frida or any other tool preinstalled.

The README states an authorized-use boundary: the library is for security research and authorized analysis only, and users are responsible for complying with local law (for example DMCA anti-circumvention in the US). It is a methodology library, not a target-specific toolkit.

## Installation

The README documents five install paths. The self-hosted installer handles Cursor, Copilot and Windsurf rule aggregation that the standard skills CLI does not:

```bash
npx rev-skills install                     # interactive, defaults to Claude Code
npx rev-skills install --target all        # all 8 supported tools
npx rev-skills install --target cursor     # Cursor rules
npx rev-skills install --target gemini     # Gemini CLI native skills
npx rev-skills install --dry-run           # plan only
```

The standard skills.sh CLI also works, since the repo follows the Agent Skills spec:

```bash
npx skills add dslsdzc/rev-skills          # project scope (.claude/skills/)
npx skills add dslsdzc/rev-skills -g       # global (~/.claude/skills/)
npx skills add dslsdzc/rev-skills -l       # list skills, no install
```

For Claude Code plugin-marketplace install:

```text
/plugin marketplace add dslsdzc/rev-skills
/plugin install rev-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| re-x64dbg | 111 | x64dbg debugging on Windows: attach, breakpoints and Scylla import reconstruction. |
| re-game | 109 | Game reverse engineering: Unity/Unreal, Cheat Engine, Lua script engines and GPU shaders. |
| re-anti-cheat | 101 | Anti-cheat defense analysis: EAC/BattlEye drivers, memory integrity checks and detection recovery. |
| re-unpack-advanced | 100 | Unpacking hardened packers such as VMProtect and Themida. |
| re-patching | 100 | Byte-level patching and instruction rewriting to fix or modify binaries. |
| re-ghidra | 98 | Ghidra workflow: import, auto-analysis, decompilation and headless scripting. |
| re-frida | 98 | Frida dynamic instrumentation across desktop and mobile targets. |
| re-deobfuscate | 98 | Deobfuscation: junk instructions, control-flow flattening and string encryption. |
| re-binary-core | 97 | Core binary-analysis gateway: triage, file formats, disassembly, debugging and memory dumps. |
| re-android-native | 97 | Android native JNI reverse engineering: .so extraction, JNI registration and native logic. |
| re-analyze | 97 | Entry skill: probe, preference, identification and orchestration before dispatch. |
| re-cracking | 96 | Cracking gateway covering license checks, patching, keygen and DRM. |
| re-anti-analysis | 96 | Anti-analysis gateway: packer identification, unpacking, deobfuscation and evasion. |
| re-memdump | 95 | Memory dumping and extraction with a gcore-first policy for key and DEX recovery. |
| re-apk | 95 | APK static analysis: jadx/apktool, manifest, smali and packer detection. |

The remaining 81 indexed listings range from 84 to 94 installs.

## Why This Matters for Hermes Agents

Reverse engineering is exactly the kind of task where an agent fails silently without domain knowledge: a packed binary needs the right unpacker, a JNI library needs .so extraction before any analysis starts, and a hardened shell like VMProtect needs a different playbook than a plain UPX packer. This suite turns that knowledge into 122 discrete, citable skills, each with trigger vocabulary and a numbered workflow, so an agent can route a target to the correct gateway and follow the steps instead of guessing. The gcore-first memory-dump policy and default-sandbox rule encode safe defaults that a naive agent would otherwise get wrong. The `re-analyze` entry skill sequences probe, preference, identification and orchestration, which is the discipline that matters most when the target format and protection are unknown up front. The authorized-use boundary in the README is a useful guardrail for any agent that might otherwise drift into cracking or bypass work without a clear mandate.

## Usage

| You say | What happens |
|---|---|
| "Analyze this Windows binary" | re-analyze identifies the target and routes it to re-binary-core plus the right disassembler or debugger skill. |
| "This APK has a native library" | re-apk maps the package, then re-android-native extracts the .so and reconstructs JNI registration. |
| "Unpack this VMProtect binary" | re-unpack-advanced applies the hardened-shell playbook instead of a generic unpacker. |
| "Deobfuscate this function" | re-deobfuscate handles junk instructions, control-flow flattening and string encryption. |
| "Find the license check in this game" | re-game routes to re-cracking and re-patching for license and DRM analysis. |
| "Dump the process memory for keys" | re-memdump uses the gcore-first policy to dump and extract keys or DEX. |

## Verification

```bash
# Confirm skills are present in the skills directory
ls ~/.claude/skills/ | grep -E '^re-'
# Read a skill contract before installing
curl -fsSL https://raw.githubusercontent.com/dslsdzc/rev-skills/main/.claude/skills/re-ghidra/SKILL.md | head -n 12
curl -fsSL https://raw.githubusercontent.com/dslsdzc/rev-skills/main/.claude/skills/re-analyze/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| re-x64dbg | Pass | Warn | Pass |
| re-game | Pass | Warn | Pass |
| re-anti-cheat | Pass | Warn | Pass |
| re-unpack-advanced | Pass | Warn | Pass |
| re-patching | Pass | Warn | Pass |
| re-ghidra | Pass | Pass | Pass |
| re-frida | Pass | Fail | Pass |
| re-deobfuscate | Pass | Warn | Pass |

re-frida carries a Socket Fail verdict. The suite is dual-use offensive tooling; the README's authorized-use boundary applies, and only 8 of 96 listings carry a sampled verdict.

## Limitations

- Snapshot data, verified December 7, 2026: 8,578 combined installs across 96 indexed listings; 297 GitHub stars; Apache-2.0 license; last pushed 2026-10-11. Counts drift over time.
- The GitHub API reports Apache-2.0, but the README dual-licenses skill documentation under CC BY 4.0 and tool code under Apache-2.0; treat the docs as CC BY 4.0 with attribution.
- Only 8 of 96 listings carry a skills.sh security verdict; the other 88 are unscanned.
- The install index lists 96 entries but the tree holds more skill dirs (some listings such as re-ai-attack and re-ctf have no matching install count in the index).
- Most skill documentation is written in Chinese; agents and readers relying on English-only output should expect translation friction.

## Related

- [leanrea - Reverse Engineering with Plain CLI Tools](/hermes/skills/catalog/leanrea-setup)
- [REA Skill - Reverse Engineer Anything Suite Setup](/hermes/skills/catalog/rea-skill-setup)
- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with re-analyze when the target is unidentified; it probes and routes before any heavy tool is invoked.
- Keep the dynamic-analysis sandbox default in place; the skills enforce it for a reason.
- For memory reads, trust the gcore-first policy over live direct reads.
- Prefer the skills.sh CLI (`npx skills add dslsdzc/rev-skills -g`) for a plain Claude Code install; the custom installer only pays off when you need Cursor/Copilot/Windsurf rule aggregation.
- Re-read the authorized-use boundary in the README before using cracking or bypass skills.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
