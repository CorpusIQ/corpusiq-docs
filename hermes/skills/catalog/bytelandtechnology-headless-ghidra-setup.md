---
title: "ByteLand Headless Ghidra - Reverse Engineering Setup"
description: "bytelandtechnology/headless-ghidra: 1.2K combined installs across 15 listings; Headless Ghidra reverse-engineering skills for audit-ready workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bytelandtechnology-headless-ghidra-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "reverse engineering", "ghidra", "frida"]
---

# ByteLand Headless Ghidra - Setup Guide

**Source:** [bytelandtechnology/headless-ghidra](https://www.skills.sh/bytelandtechnology/headless-ghidra) via skills.sh - 1.2K combined installs across 15 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 7 stars, no LICENSE file, `main` branch, last pushed 2026-05-05, skill folders at the repo root with `SKILL.md` plus a `ghidra-agent-cli/` Rust CLI, 174 files.
**Category:** Reverse engineering with Ghidra (phased intake, baseline, evidence, discovery and batch decompile)
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 39 Pass, 6 Warn, 0 Fail.

bytelandtechnology/headless-ghidra is a YAML-first reverse-engineering pipeline for agents. The entry skill (headless-ghidra) reads a pipeline state file and routes through five phase skills: P0 intake, P1 baseline, P2 evidence, P3 discovery and P4 batch decompile, pausing at each gate for human review. A bundled Rust CLI (ghidra-agent-cli) runs the underlying Ghidra and Frida work, and a single-function skill (headless-ghidra-analyze-function) does a self-contained deep dive.

The design goal is reproducible, evidence-backed output: every phase records its artifacts in the workspace under targets and artifacts directories, and the CLI captures command logs and per-function YAML rather than leaving the agent with an un-auditable pile of decompiled text. Frida is optional and only needed for runtime observation.

## Installation

The README's recommended path is the Codex skill installer:

```text
$skill-installer install all skills from https://github.com/ByteLandTechnology/headless-ghidra
```

Or install every skill for every supported agent at once, or one agent at a time:

```bash
npx --yes skills add https://github.com/ByteLandTechnology/headless-ghidra --all
npx --yes skills add https://github.com/ByteLandTechnology/headless-ghidra --agent codex --skill '*' --yes
npx --yes skills add https://github.com/ByteLandTechnology/headless-ghidra --agent claude-code --skill '*' --yes
```

Here `--all` is shorthand for `--skill '*' --agent '*' --yes`. Restart Codex after installation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| headless-ghidra-batch-decompile | 171 | P4 phase: applies metadata to an approved batch of functions and records per-function decompilation YAML. |
| headless-ghidra | 165 | Entry skill that routes P0 through P4 phase skills, runs gate checks and manages review pauses; does no analysis itself. |
| headless-ghidra-intake | 138 | P0 phase: confirms the target, initializes the workspace and sets analysis scope before any Ghidra run. |
| headless-ghidra-evidence | 137 | P2 phase: reviews baseline artifacts, identifies third-party code and captures evidence before metadata recovery. |
| headless-ghidra-discovery | 132 | P3 phase: enriches function names, signatures, types, constants and strings in YAML. |
| headless-ghidra-baseline | 130 | P1 phase: imports the target into Ghidra, exports baseline YAML and records runtime or hotpath observations. |
| ghidra-agent-cli | 126 | Rust CLI reference for the pipeline: command syntax, flags, output contract and artifact paths. |
| headless-ghidra-analyze-function | 106 | Thorough single-function analysis following types, constants, vtables, identity, then decompilation. |
| headless-ghidra-frida-verify | 26 | Frida-based runtime verification; Frida is optional and only needed for runtime observation. |
| headless-ghidra-scope | 12 | Analysis scope setup; indexed but not described in the current README or tree. |
| headless-ghidra-script-review | 6 | Review of custom Ghidra scripts, mirroring the documented script review checklist. |
| headless-ghidra-frida-evidence | 6 | Frida runtime evidence capture; indexed but not described in the current README or tree. |
| headless-ghidra-frida-runtime-injection | 6 | Frida runtime injection; indexed but not described in the current README or tree. |
| headless-ghidra-auto-evolution | 6 | Iterative analysis refinement; indexed but not described in the current README or tree. |
| headless-ghidra-progressive-decompilation | 6 | Progressive decompilation; indexed but not described in the current README or tree. |

No indexed listings fall below the table cutoff; all 15 appear above.

## Why This Matters for Hermes Agents

Reverse engineering produces a lot of plausible-looking output that is hard to verify after the fact. This suite makes the audit trail a first-class artifact: pipeline state, baseline YAML, evidence candidates, command logs and per-function capture YAML all land in the workspace, so a Hermes agent can re-run, diff and reproduce its own findings instead of asserting them.

The phased gate model is the transferable lesson. Work moves through P0 to P4 with a review pause at each gate, and the entry skill does zero analysis itself, only routing and checking. That is a clean pattern for any long, stateful agent job, not just binary analysis.

For builders, the single-function skill is the fast path when you want a deep, self-contained answer about one function, while the phased pipeline is the path when you need a whole-target, auditable analysis.

## Usage

| You say | What happens |
|---|---|
| "Analyze this binary" | Loads headless-ghidra, starts at P0 intake and stops at each phase gate for review. |
| "Deep dive on one function" | Loads headless-ghidra-analyze-function and recovers types, vtables and identity before decompiling. |
| "Resume my analysis" | Loads headless-ghidra and continues from the current pipeline state. |
| "Which third-party code is in this binary?" | Loads headless-ghidra-evidence and records or rules out third-party code. |
| "How do I run the CLI?" | Loads ghidra-agent-cli and resolves command syntax, flags and artifact paths. |
| "Record runtime behavior" | Loads the Frida skills for optional runtime observation and verification. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ByteLandTechnology/headless-ghidra/main/headless-ghidra/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ByteLandTechnology/headless-ghidra/main/headless-ghidra-intake/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| headless-ghidra-batch-decompile | Pass | Pass | Pass |
| headless-ghidra | Pass | Warn | Pass |
| headless-ghidra-intake | Pass | Pass | Pass |
| headless-ghidra-evidence | Pass | Pass | Pass |
| headless-ghidra-discovery | Pass | Pass | Pass |
| headless-ghidra-baseline | Pass | Warn | Pass |
| ghidra-agent-cli | Warn | Warn | Pass |
| headless-ghidra-analyze-function | Pass | Pass | Pass |
| headless-ghidra-frida-verify | Pass | Warn | Pass |
| headless-ghidra-scope | Pass | Pass | Pass |
| headless-ghidra-script-review | Pass | Pass | Pass |
| headless-ghidra-frida-evidence | Pass | Pass | Pass |
| headless-ghidra-frida-runtime-injection | Pass | Warn | Pass |
| headless-ghidra-auto-evolution | Pass | Pass | Pass |
| headless-ghidra-progressive-decompilation | Pass | Pass | Pass |

Across the 15 sampled skills there are 39 Pass, 6 Warn and 0 Fail. The six Warn cells land on Socket (headless-ghidra, headless-ghidra-baseline, headless-ghidra-frida-verify, headless-ghidra-frida-runtime-injection) and on ghidra-agent-cli (Gen Agent Trust Hub and Socket). This is a reverse-engineering and runtime-injection toolset, so review any Frida or injection skill carefully before use.

## Limitations

- Snapshot data, verified 2027-01-01: 1,173 combined installs across 15 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-05-05. Counts drift over time.
- There is no LICENSE file, so treat the suite as unlicensed until the author clarifies reuse terms.
- The install index lists 15 skills, but the current tree ships 8 skill folders; the Frida set, scope, script-review, auto-evolution and progressive-decompilation have no counterpart directory in the current tree, so their behavior is inferred from the family's documented phases.
- Requires a local Ghidra install and a readable target binary; Frida is optional and only for runtime observation.
- The skills.sh source uses lowercase bytelandtechnology while the GitHub repo and install URLs use ByteLandTechnology casing.

## Related

- [ReVa Reverse Engineering Assistant - Ghidra MCP Setup](/hermes/skills/catalog/cyberkaida-reverse-engineering-assistant-setup)
- [CTF Security Skills - Offensive Security Suite Setup](/hermes/skills/catalog/ctf-security-skills-setup)
- [Trail of Bits Skills Curated - Agent Security Suite Setup](/hermes/skills/catalog/trailofbits-skills-curated-setup)
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start a run at P0 intake and stop after each phase gate so you can review the artifacts.
- Let the entry skill route the phases; do not call a phase skill out of order.
- Keep runtime output in the workspace targets and artifacts directories, not the installed skill directory.
- Reach for headless-ghidra-analyze-function when you need one function understood deeply, not the whole target.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
