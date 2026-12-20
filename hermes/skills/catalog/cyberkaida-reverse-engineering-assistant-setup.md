---
title: "ReVa Reverse Engineering Assistant - Ghidra MCP Setup"
description: "cyberkaida/reverse-engineering-assistant: 2.0K combined installs across 13 listings; a Ghidra MCP server plus RE workflow skills for binary analysis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cyberkaida-reverse-engineering-assistant-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "reverse engineering", "ghidra", "mcp", "security"]
---

# ReVa Reverse Engineering Assistant - Setup Guide

**Source:** [cyberkaida/reverse-engineering-assistant](https://www.skills.sh/cyberkaida/reverse-engineering-assistant) via skills.sh - 2.0K combined installs across 13 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 1,016 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-15, skills under `ReVa/skills/<name>/SKILL.md` with per-skill templates and playbooks (379 files).
**Category:** Reverse engineering / binary analysis (Ghidra MCP)
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 30 Pass, 6 Warn, 3 Fail.

ReVa (Reverse Engineering Assistant) is a Ghidra MCP server from cyberkaida that lets language models drive reverse engineering. It uses a tool-driven approach with many small, schema-tolerant tools designed to reduce hallucination and context rot on long-form RE tasks, from single binaries to entire firmware images.

The indexed skills encode the RE workflow around it: a router (reverse-engineering) plus a survey-to-report chain (binary-triage, scoping-analysis, planning-analysis, working-threads, verifying-findings, finishing-analysis), a deep-analysis skill for single questions, a PyGhidra scripting skill, and CTF guides (pwn, rev, crypto). The repo also ships a Claude Code marketplace and hooks.

## Installation

ReVa is a Ghidra extension. Download the release for your exact Ghidra version from the releases page and install it with the Ghidra extension manager, or build from source:

```bash
export GHIDRA_INSTALL_DIR=/path/to/ghidra
gradle install
```

After installing, enable it in two places: check "ReVa Application Plugin" in the Project view configuration, then check "ReVa Plugin" in the Code Browser tool configuration and save the tool.

Claude Code users can add the marketplace and its skills:

```bash
claude plugin marketplace add cyberkaida/reverse-engineering-assistant
```

ReVa supports Ghidra 12.0 and above (Ghidra 12.2+ requires Java 25; earlier versions require Java 21). It runs in assistant mode (attached to the Ghidra UI, listening on port 8080 by default) or headless mode. For headless use, install the CLI with `uv tool install reverse-engineering-assistant` and register it with `claude mcp add` using the `mcp-reva` entry point.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deep-analysis | 572 | Answer one question about a program: what one function does, what is at one address. |
| ctf-pwn | 363 | CTF binary exploitation: buffer overflows, format strings, heap exploits, ROP. |
| ctf-rev | 361 | CTF reverse engineering: crackmes, binary bombs, key validators, algorithm recovery. |
| binary-triage | 270 | Survey a program, firmware image, shellcode, or bytecode before a request is scoped. |
| ctf-crypto | 247 | CTF crypto: identify and exploit weak crypto in binaries to extract keys or decrypt. |
| pyghidra-scripting | 119 | Write and run Python (PyGhidra) inside the Ghidra session via the ReVa scripting tools. |
| reverse-engineering | 13 | Router; read first on any request about a program in Ghidra. |
| working-threads | 12 | Work the threads of a written analysis plan, or resume a ledger. |
| verifying-findings | 12 | Check closed analysis threads against the database before reporting a finding. |
| scoping-analysis | 12 | Decide what the user means and how big the job is after a survey. |
| finishing-analysis | 12 | Send the closing answer once threads are verified and evidence is in hand. |
| planning-analysis | 11 | Turn a written brief into an ordered list of threads before analysis starts. |
| commit | 11 | Write a git commit message in ReVa, commit staged changes, squash or reword. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Reverse engineering is a context-hungry task. A single firmware image can overflow an agent's window, and a generic agent answers RE questions from training instead of from the binary. ReVa is built around that failure mode: small tools return critical fragments with namespaces and cross references, and the skill chain forces a survey-before-analysis discipline that keeps long tasks tractable.

For a builder, ReVa is the difference between an agent that greps strings and one that drives Ghidra's decompiler, dataflow, symbols, and diff tools through a typed MCP interface. The skills layer a workflow on top: triage, scope, plan, work threads, verify, finish, with a ledger and report templates so the agent's state survives across sessions.

The PyGhidra scripting skill is the escape hatch: when a dedicated tool does not exist, the agent drops into Python inside the Ghidra session. That is powerful and worth gating, which the repo's own security note reflects.

## Usage

| You say | What happens |
|---|---|
| "What does the function at address 0x80000 do?" | Uses `deep-analysis` to answer the single question against the current program. |
| "Is this firmware sample malware?" | The `reverse-engineering` router sends it through triage, scoping, planning, and working threads. |
| "Solve this CTF pwn challenge" | Uses `ctf-pwn` to discover and exploit the memory-corruption bug and read the flag. |
| "Write a pwntools script to get the flag" | Uses `ctf-rev` for systematic analysis and script generation. |
| "Run a custom Python pass inside Ghidra" | Uses `pyghidra-scripting` to run, list, read, write, and edit scripts in the session. |
| "Diff these two binaries and explain the changes" | Uses ReVa's diff tools to correlate functions and produce a change summary. |

## Verification

Confirm the router skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cyberkaida/reverse-engineering-assistant/main/ReVa/skills/reverse-engineering/SKILL.md | head -12
```

The skills live under `ReVa/skills/`; the router is `reverse-engineering`, which the README says to read first on any request.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deep-analysis | Pass | Pass | Fail |
| ctf-pwn | Pass | Pass | Pass |
| ctf-rev | Pass | Pass | Pass |
| binary-triage | Pass | Pass | Fail |
| ctf-crypto | Pass | Pass | Pass |
| pyghidra-scripting | Pass | Pass | Warn |
| reverse-engineering | Pass | Pass | Warn |
| working-threads | Pass | Pass | Warn |
| verifying-findings | Pass | Pass | Warn |
| scoping-analysis | Pass | Pass | Warn |
| finishing-analysis | Pass | Pass | Warn |
| planning-analysis | Pass | Pass | Fail |
| commit | Pass | Pass | Pass |

The sample covers all 13 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; Snyk flags 3 Fails (deep-analysis, binary-triage, planning-analysis) and 6 Warns. The README notes that ReVa provides PyGhidra scripting access, so if it listens on a public interface, enable API key authentication or disable the scripting tools.

## Limitations

- Snapshot data, verified 2026-12-20: 2,015 combined installs across 13 indexed listings; 1,016 GitHub stars; Apache-2.0 license; last pushed 2026-12-15. Counts drift over time.
- ReVa requires Ghidra 12.0 and above; Ghidra 12.2+ needs Java 25 and earlier versions need Java 21, so the release must match your exact Ghidra version.
- Snyk flags three skills with Fail and six with Warn; re-check the security pages before production use.
- PyGhidra scripting can run Python inside the Ghidra session; keep the server on localhost or enable API key auth unless you trust the environment.
- Headless-mode projects are ephemeral (session-scoped) and cleaned up automatically, so they do not persist across runs.

## Related

- [Reverse Engineering Skills - 122 RE Agent Skills](/hermes/skills/catalog/dslsdzc-rev-skills-setup)
- [leanrea - Reverse Engineering with Plain CLI Tools](/hermes/skills/catalog/leanrea-setup)
- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read `reverse-engineering` first, alone, on any new request about a program in Ghidra.
- Let the router drive the workflow; `deep-analysis` is used once per thread by `working-threads`.
- Keep ReVa on localhost unless you enable API key auth, since the scripting tools can run Python in the session.
- Pick the release built for your exact Ghidra version; a mismatch is the most common install failure.
- Use headless mode for CI/CD pipelines and ephemeral, session-scoped projects.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
